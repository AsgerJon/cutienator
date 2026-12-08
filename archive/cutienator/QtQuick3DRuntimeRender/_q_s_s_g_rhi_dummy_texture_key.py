"""
QSSGRhiDummyTextureKey binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRhiDummyTextureKey to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QHash
from ..QtGui import QRhiTexture


class QSSGRhiDummyTextureKey(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGRhiDummyTextureKey: a plain Python object
  standing in front of one C++ QSSGRhiDummyTextureKey.

  C++ hands a QSSGRhiDummyTextureKey around as a copy, so every C++
  QSSGRhiDummyTextureKey behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSSGRhiDummyTextureKey yet. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QSSGRhiDummyTextureKey
  that Python can read are attributes, 4 in all: 'flags', 'size', 'color',
  'arraySize'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRhiDummyTextureKey::~QSSGRhiDummyTextureKey()': the destructor:
    Python removes its C++ QSSGRhiDummyTextureKey by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QSSGRhiDummyTextureKey is created at the first use, not by
    'QSSGRhiDummyTextureKey(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGRhiDummyTextureKey back gives a copy the ritual
    made for Python, in a new cute QSSGRhiDummyTextureKey.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRhiDummyTextureKey'

  #  Qt's '~QSSGRhiDummyTextureKey()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGRhiDummyTextureKey behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22QSSGRhiDummyTextureKeyD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRhiDummyTextureKey, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  flags = Field()
  size = Field()
  color = Field()
  arraySize = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @flags.GET
  def _getFlags(self) -> QRhiTexture.Flags:
    """
    Reads Qt's data member 'QRhiTexture::Flags
    QSSGRhiDummyTextureKey::flags'.
    """
    #  reads the data member QRhiTexture::Flags QSSGRhiDummyTextureKey::flags
    return QRhiTexture.Flags(self.uglySide.call(
        'ritual_get_22QSSGRhiDummyTextureKey5flags',
    ))

  @size.GET
  def _getSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QSSGRhiDummyTextureKey::size' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSSGRhiDummyTextureKey. It keeps this object alive while it
    is held.
    """
    #  reads the data member QSize QSSGRhiDummyTextureKey::size
    address = self.uglySide.call('ritual_get_22QSSGRhiDummyTextureKey4size')
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @color.GET
  def _getColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QSSGRhiDummyTextureKey::color' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSSGRhiDummyTextureKey. It keeps this object alive while it
    is held.
    """
    #  reads the data member QColor QSSGRhiDummyTextureKey::color
    address = self.uglySide.call('ritual_get_22QSSGRhiDummyTextureKey5color')
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @arraySize.GET
  def _getArraySize(self) -> int:
    """
    Reads Qt's data member 'int QSSGRhiDummyTextureKey::arraySize'.
    """
    #  reads the data member int QSSGRhiDummyTextureKey::arraySize
    return self.uglySide.call(
        'ritual_get_22QSSGRhiDummyTextureKey9arraySize',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @flags.SET
  def _setFlags(self, value: QRhiTexture.Flags) -> None:
    """
    Writes Qt's data member 'QRhiTexture::Flags
    QSSGRhiDummyTextureKey::flags'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QRhiTexture.Flags):
      raise TypeException('flags', value, QRhiTexture.Flags)
    #  writes the data member QRhiTexture::Flags
    #      QSSGRhiDummyTextureKey::flags
    self.uglySide.call(
        'ritual_set_22QSSGRhiDummyTextureKey5flags', value.value,
    )

  @size.SET
  def _setSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QSSGRhiDummyTextureKey::size'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('size', value, QSize)
    #  writes the data member QSize QSSGRhiDummyTextureKey::size
    self.uglySide.call(
        'ritual_set_22QSSGRhiDummyTextureKey4size', self._valueOf(value),
    )

  @color.SET
  def _setColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QSSGRhiDummyTextureKey::color'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('color', value, QColor)
    #  writes the data member QColor QSSGRhiDummyTextureKey::color
    self.uglySide.call(
        'ritual_set_22QSSGRhiDummyTextureKey5color', self._valueOf(value),
    )

  @arraySize.SET
  def _setArraySize(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSSGRhiDummyTextureKey::arraySize'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('arraySize', value, int)
    #  writes the data member int QSSGRhiDummyTextureKey::arraySize
    self.uglySide.call(
        'ritual_set_22QSSGRhiDummyTextureKey9arraySize', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGRhiDummyTextureKey:
    """
    Gives a new QSSGRhiDummyTextureKey made by Qt's copy constructor: a C++
    QSSGRhiDummyTextureKey of its own, which Python owns, holding what this
    one holds.
    """
    return QSSGRhiDummyTextureKey(self)

  def __deepcopy__(self, memo: dict) -> QSSGRhiDummyTextureKey:
    """As '__copy__': C++ copies a QSSGRhiDummyTextureKey whole."""
    return QSSGRhiDummyTextureKey(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRhiDummyTextureKey::QSSGRhiDummyTextureKey()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhidummytexturekey.html#QSSGRhiDummyTextureKey
    """
    #  QSSGRhiDummyTextureKey::QSSGRhiDummyTextureKey()
    self._noteCreation(QSSGRhiDummyTextureKey, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN22QSSGRhiDummyTextureKeyC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSSGRhiDummyTextureKey) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRhiDummyTextureKey::QSSGRhiDummyTextureKey(const
    QSSGRhiDummyTextureKey &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhidummytexturekey.html#QSSGRhiDummyTextureKey

    Parameters
    ----------

    other : QSSGRhiDummyTextureKey
      Passed on as a value: Qt reads the C++ QSSGRhiDummyTextureKey, which
      stays Python's own.
    """
    #  QSSGRhiDummyTextureKey::QSSGRhiDummyTextureKey(const
    #      QSSGRhiDummyTextureKey &other)
    self._noteCreation(QSSGRhiDummyTextureKey, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN22QSSGRhiDummyTextureKeyC1ERKS_',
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


#  Qt's 'QHash<QSSGRhiDummyTextureKey, QRhiTexture *>', which
#  'QHash[QSSGRhiDummyTextureKey, QRhiTexture]' gives. It is completed here,
#  in the file of the class whose rituals it has.
from ..QtGui import QRhiTexture
QHash.createSpecialization(
    QSSGRhiDummyTextureKey, QRhiTexture, 'address',
    keyCrossing='value',
    make='ritual_map_make_QHash_QSSGRhiDummyTextureKey_QRhiTexture_ptr',
    put='ritual_map_put_QHash_QSSGRhiDummyTextureKey_QRhiTexture_ptr',
    size='ritual_map_size_QHash_QSSGRhiDummyTextureKey_QRhiTexture_ptr',
    key='ritual_map_key_QHash_QSSGRhiDummyTextureKey_QRhiTexture_ptr',
    value='ritual_map_value_QHash_QSSGRhiDummyTextureKey_QRhiTexture_ptr',
    has='ritual_map_has_QHash_QSSGRhiDummyTextureKey_QRhiTexture_ptr',
    get='ritual_map_get_QHash_QSSGRhiDummyTextureKey_QRhiTexture_ptr',
    drop='ritual_map_drop_QHash_QSSGRhiDummyTextureKey_QRhiTexture_ptr',
)
