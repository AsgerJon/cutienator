"""
QSSGBaseTypeHelpers binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qssgrenderbasetypes_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QSSGBaseTypeHelpers to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QSSGCullFaceMode, QSSGDepthDrawMode, QSSGRenderComponentType
from . import QSSGRenderSamplerType, QSSGRenderTextureCoordOp
from . import QSSGRenderTextureCubeFace, QSSGRenderTextureFilterOp
from . import QSSGRenderTextureTypeValue, QSSGRenderWinding
from . import QSSGRenderTextureFormat

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray


class QSSGBaseTypeHelpers(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGBaseTypeHelpers: a plain Python object standing
  in front of one C++ QSSGBaseTypeHelpers.

  C++ hands a QSSGBaseTypeHelpers around as a copy, so every C++
  QSSGBaseTypeHelpers behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSSGBaseTypeHelpers that has a ritual and that
  Python can call so far, 6 names in all: 'toString', 'displayName',
  'getSizeOfType', 'next', 'prev', 'indexOfCubeFace'. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGBaseTypeHelpers::~QSSGBaseTypeHelpers()': the destructor:
    Python removes its C++ QSSGBaseTypeHelpers by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QSSGBaseTypeHelpers is created at the first use, not by
    'QSSGBaseTypeHelpers(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGBaseTypeHelpers back gives a copy the ritual made
    for Python, in a new cute QSSGBaseTypeHelpers.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QSSGRenderTextureCubeFace)
  def toString(value: QSSGRenderTextureCubeFace) -> Optional[str]:
    """
    Calls Qt's 'const char
    *QSSGBaseTypeHelpers::toString(QSSGRenderTextureCubeFace value)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgbasetypehelpers.html#toString

    Parameters
    ----------

    value : QSSGRenderTextureCubeFace
      Passed on as its number.

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QSSGBaseTypeHelpers::toString(QSSGRenderTextureCubeFace
    #      value)
    chars = Rituals.callFrom(
        'QtQuick3DUtils',
        'ritual_ZN19QSSGBaseTypeHelpers8toStringE25QSSGRenderTextureCubeFac'
        'e',
        value.value,
    )
    return None if not chars else ctypes.string_at(chars).decode()

  @staticmethod
  @overload(QSSGRenderTextureTypeValue)
  def toString(value: QSSGRenderTextureTypeValue) -> Optional[str]:
    """
    Calls Qt's 'const char
    *QSSGBaseTypeHelpers::toString(QSSGRenderTextureTypeValue value)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgbasetypehelpers.html#toString

    Parameters
    ----------

    value : QSSGRenderTextureTypeValue
      Passed on as its number.

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QSSGBaseTypeHelpers::toString(QSSGRenderTextureTypeValue
    #      value)
    chars = Rituals.callFrom(
        'QtQuick3DUtils',
        'ritual_ZN19QSSGBaseTypeHelpers8toStringE26QSSGRenderTextureTypeVal'
        'ue',
        value.value,
    )
    return None if not chars else ctypes.string_at(chars).decode()

  @staticmethod
  @overload(QSSGDepthDrawMode)
  def toString(value: QSSGDepthDrawMode) -> Optional[str]:
    """
    Calls Qt's 'const char *QSSGBaseTypeHelpers::toString(QSSGDepthDrawMode
    value)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgbasetypehelpers.html#toString

    Parameters
    ----------

    value : QSSGDepthDrawMode
      Passed on as its number.

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QSSGBaseTypeHelpers::toString(QSSGDepthDrawMode value)
    chars = Rituals.callFrom(
        'QtQuick3DUtils',
        'ritual_ZN19QSSGBaseTypeHelpers8toStringE17QSSGDepthDrawMode',
        value.value,
    )
    return None if not chars else ctypes.string_at(chars).decode()

  @staticmethod
  @overload(QSSGRenderWinding)
  def toString(value: QSSGRenderWinding) -> Optional[str]:
    """
    Calls Qt's 'const char *QSSGBaseTypeHelpers::toString(QSSGRenderWinding
    value)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgbasetypehelpers.html#toString

    Parameters
    ----------

    value : QSSGRenderWinding
      Passed on as its number.

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QSSGBaseTypeHelpers::toString(QSSGRenderWinding value)
    chars = Rituals.callFrom(
        'QtQuick3DUtils',
        'ritual_ZN19QSSGBaseTypeHelpers8toStringE17QSSGRenderWinding',
        value.value,
    )
    return None if not chars else ctypes.string_at(chars).decode()

  @staticmethod
  @overload(QSSGCullFaceMode)
  def toString(value: QSSGCullFaceMode) -> Optional[str]:
    """
    Calls Qt's 'const char *QSSGBaseTypeHelpers::toString(QSSGCullFaceMode
    value)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgbasetypehelpers.html#toString

    Parameters
    ----------

    value : QSSGCullFaceMode
      Passed on as its number.

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QSSGBaseTypeHelpers::toString(QSSGCullFaceMode value)
    chars = Rituals.callFrom(
        'QtQuick3DUtils',
        'ritual_ZN19QSSGBaseTypeHelpers8toStringE16QSSGCullFaceMode',
        value.value,
    )
    return None if not chars else ctypes.string_at(chars).decode()

  @staticmethod
  @overload(QSSGRenderComponentType)
  def toString(value: QSSGRenderComponentType) -> Optional[str]:
    """
    Calls Qt's 'const char
    *QSSGBaseTypeHelpers::toString(QSSGRenderComponentType value)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgbasetypehelpers.html#toString

    Parameters
    ----------

    value : QSSGRenderComponentType
      Passed on as its number.

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QSSGBaseTypeHelpers::toString(QSSGRenderComponentType
    #      value)
    chars = Rituals.callFrom(
        'QtQuick3DUtils',
        'ritual_ZN19QSSGBaseTypeHelpers8toStringE23QSSGRenderComponentType',
        value.value,
    )
    return None if not chars else ctypes.string_at(chars).decode()

  @staticmethod
  @overload(QSSGRenderTextureFormat.Format)
  def toString(value: QSSGRenderTextureFormat.Format) -> Optional[str]:
    """
    Calls Qt's 'const char
    *QSSGBaseTypeHelpers::toString(QSSGRenderTextureFormat::Format value)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgbasetypehelpers.html#toString

    Parameters
    ----------

    value : QSSGRenderTextureFormat.Format
      Passed on as its number.

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char
    #      *QSSGBaseTypeHelpers::toString(QSSGRenderTextureFormat::Format
    #      value)
    chars = Rituals.callFrom(
        'QtQuick3DUtils',
        'ritual_ZN19QSSGBaseTypeHelpers8toStringEN23QSSGRenderTextureFormat'
        '6FormatE',
        value.value,
    )
    return None if not chars else ctypes.string_at(chars).decode()

  @staticmethod
  @overload(QSSGRenderTextureCoordOp)
  def toString(value: QSSGRenderTextureCoordOp) -> Optional[str]:
    """
    Calls Qt's 'const char
    *QSSGBaseTypeHelpers::toString(QSSGRenderTextureCoordOp value)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgbasetypehelpers.html#toString

    Parameters
    ----------

    value : QSSGRenderTextureCoordOp
      Passed on as its number.

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QSSGBaseTypeHelpers::toString(QSSGRenderTextureCoordOp
    #      value)
    chars = Rituals.callFrom(
        'QtQuick3DUtils',
        'ritual_ZN19QSSGBaseTypeHelpers8toStringE24QSSGRenderTextureCoordOp',
        value.value,
    )
    return None if not chars else ctypes.string_at(chars).decode()

  @staticmethod
  @overload(QSSGRenderTextureFilterOp)
  def toString(value: QSSGRenderTextureFilterOp) -> Optional[str]:
    """
    Calls Qt's 'const char
    *QSSGBaseTypeHelpers::toString(QSSGRenderTextureFilterOp value)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgbasetypehelpers.html#toString

    Parameters
    ----------

    value : QSSGRenderTextureFilterOp
      Passed on as its number.

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QSSGBaseTypeHelpers::toString(QSSGRenderTextureFilterOp
    #      value)
    chars = Rituals.callFrom(
        'QtQuick3DUtils',
        'ritual_ZN19QSSGBaseTypeHelpers8toStringE25QSSGRenderTextureFilterO'
        'p',
        value.value,
    )
    return None if not chars else ctypes.string_at(chars).decode()

  @staticmethod
  @overload(QSSGRenderSamplerType)
  def toString(value: QSSGRenderSamplerType) -> QByteArray:
    """
    Calls Qt's 'QByteArray
    QSSGBaseTypeHelpers::toString(QSSGRenderSamplerType value)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgbasetypehelpers.html#toString

    Parameters
    ----------

    value : QSSGRenderSamplerType
      Passed on as its number.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QSSGBaseTypeHelpers::toString(QSSGRenderSamplerType value)
    address = Rituals.callFrom(
        'QtQuick3DUtils',
        'ritual_ZN19QSSGBaseTypeHelpers8toStringE21QSSGRenderSamplerType',
        value.value,
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @staticmethod
  @overload(QSSGRenderTextureCubeFace)
  def displayName(face: QSSGRenderTextureCubeFace) -> Optional[str]:
    """
    Calls Qt's 'const char
    *QSSGBaseTypeHelpers::displayName(QSSGRenderTextureCubeFace face)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbasetypehelpers.html#displayName

    Parameters
    ----------

    face : QSSGRenderTextureCubeFace
      Passed on as its number.

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QSSGBaseTypeHelpers::displayName(QSSGRenderTextureCubeFace
    #      face)
    chars = Rituals.callFrom(
        'QtQuick3DUtils',
        'ritual_ZN19QSSGBaseTypeHelpers11displayNameE25QSSGRenderTextureCub'
        'eFace',
        face.value,
    )
    return None if not chars else ctypes.string_at(chars).decode()

  @staticmethod
  @overload(QSSGRenderComponentType)
  def getSizeOfType(type: QSSGRenderComponentType) -> int:
    """
    Calls Qt's 'size_t
    QSSGBaseTypeHelpers::getSizeOfType(QSSGRenderComponentType type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbasetypehelpers.html#getSizeOfType

    Parameters
    ----------

    type : QSSGRenderComponentType
      Passed on as its number.
    """
    #  size_t QSSGBaseTypeHelpers::getSizeOfType(QSSGRenderComponentType
    #      type)
    return Rituals.callFrom(
        'QtQuick3DUtils',
        'ritual_ZN19QSSGBaseTypeHelpers13getSizeOfTypeE23QSSGRenderComponen'
        'tType',
        type.value,
    )

  @staticmethod
  @overload(QSSGRenderTextureCubeFace)
  def next(face: QSSGRenderTextureCubeFace) -> QSSGRenderTextureCubeFace:
    """
    Calls Qt's 'QSSGRenderTextureCubeFace
    QSSGBaseTypeHelpers::next(QSSGRenderTextureCubeFace face)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgbasetypehelpers.html#next

    Parameters
    ----------

    face : QSSGRenderTextureCubeFace
      Passed on as its number.

    Returns
    -------

    QSSGRenderTextureCubeFace
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSSGRenderTextureCubeFace(number)' gives.
    """
    #  QSSGRenderTextureCubeFace
    #      QSSGBaseTypeHelpers::next(QSSGRenderTextureCubeFace face)
    return QSSGRenderTextureCubeFace(Rituals.callFrom(
        'QtQuick3DUtils',
        'ritual_ZN19QSSGBaseTypeHelpers4nextE25QSSGRenderTextureCubeFace',
        face.value,
    ))

  @staticmethod
  @overload(QSSGRenderTextureCubeFace)
  def prev(face: QSSGRenderTextureCubeFace) -> QSSGRenderTextureCubeFace:
    """
    Calls Qt's 'QSSGRenderTextureCubeFace
    QSSGBaseTypeHelpers::prev(QSSGRenderTextureCubeFace face)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgbasetypehelpers.html#prev

    Parameters
    ----------

    face : QSSGRenderTextureCubeFace
      Passed on as its number.

    Returns
    -------

    QSSGRenderTextureCubeFace
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSSGRenderTextureCubeFace(number)' gives.
    """
    #  QSSGRenderTextureCubeFace
    #      QSSGBaseTypeHelpers::prev(QSSGRenderTextureCubeFace face)
    return QSSGRenderTextureCubeFace(Rituals.callFrom(
        'QtQuick3DUtils',
        'ritual_ZN19QSSGBaseTypeHelpers4prevE25QSSGRenderTextureCubeFace',
        face.value,
    ))

  @staticmethod
  @overload(QSSGRenderTextureCubeFace)
  def indexOfCubeFace(face: QSSGRenderTextureCubeFace) -> int:
    """
    Calls Qt's 'QSSGRenderTextureCubeFaceT
    QSSGBaseTypeHelpers::indexOfCubeFace(QSSGRenderTextureCubeFace face)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbasetypehelpers.html#indexOfCubeFace

    Parameters
    ----------

    face : QSSGRenderTextureCubeFace
      Passed on as its number.
    """
    #  QSSGRenderTextureCubeFaceT
    #      QSSGBaseTypeHelpers::indexOfCubeFace(QSSGRenderTextureCubeFace
    #      face)
    return Rituals.callFrom(
        'QtQuick3DUtils',
        'ritual_ZN19QSSGBaseTypeHelpers15indexOfCubeFaceE25QSSGRenderTextur'
        'eCubeFace',
        face.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGBaseTypeHelpers'

  #  Qt's '~QSSGBaseTypeHelpers()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGBaseTypeHelpers behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QSSGBaseTypeHelpersD1Ev'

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

  def __copy__(self) -> QSSGBaseTypeHelpers:
    """
    Gives a new QSSGBaseTypeHelpers made by Qt's copy constructor: a C++
    QSSGBaseTypeHelpers of its own, which Python owns, holding what this one
    holds.
    """
    return QSSGBaseTypeHelpers(self)

  def __deepcopy__(self, memo: dict) -> QSSGBaseTypeHelpers:
    """As '__copy__': C++ copies a QSSGBaseTypeHelpers whole."""
    return QSSGBaseTypeHelpers(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGBaseTypeHelpers::QSSGBaseTypeHelpers()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbasetypehelpers.html#QSSGBaseTypeHelpers
    """
    #  QSSGBaseTypeHelpers::QSSGBaseTypeHelpers()
    self._noteCreation(QSSGBaseTypeHelpers, lambda: Rituals.callFrom(
        'QtQuick3DUtils', 'ritual_ZN19QSSGBaseTypeHelpersC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSSGBaseTypeHelpers) -> None:
    """
    Notes what was given, for Qt's
    'QSSGBaseTypeHelpers::QSSGBaseTypeHelpers(const QSSGBaseTypeHelpers
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgbasetypehelpers.html#QSSGBaseTypeHelpers

    Parameters
    ----------

    other : QSSGBaseTypeHelpers
      Passed on as a value: Qt reads the C++ QSSGBaseTypeHelpers, which stays
      Python's own.
    """
    #  QSSGBaseTypeHelpers::QSSGBaseTypeHelpers(const QSSGBaseTypeHelpers
    #      &other)
    self._noteCreation(QSSGBaseTypeHelpers, lambda: Rituals.callFrom(
        'QtQuick3DUtils', 'ritual_ZN19QSSGBaseTypeHelpersC1ERKS_',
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
