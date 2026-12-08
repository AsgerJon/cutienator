"""
QSSGRhiTexture binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRhiTexture to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QHash

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGRhiTexture(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGRhiTexture: a plain Python object standing in
  front of one C++ QSSGRhiTexture.

  C++ hands a QSSGRhiTexture around as a copy, so every C++ QSSGRhiTexture
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSSGRhiTexture yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QSSGRhiTexture that Python
  can read are attributes, 3 in all: 'name', 'texture', 'samplerDesc'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRhiTexture::~QSSGRhiTexture()': the destructor: Python removes
    its C++ QSSGRhiTexture by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSSGRhiTexture is created at the first use, not by
    'QSSGRhiTexture(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGRhiTexture back gives a copy the ritual made for
    Python, in a new cute QSSGRhiTexture.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRhiTexture'

  #  Qt's '~QSSGRhiTexture()'. Naming it makes this a value class: Python
  #  owns every C++ QSSGRhiTexture behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN14QSSGRhiTextureD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRhiTexture, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  name = Field()
  texture = Field()
  samplerDesc = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.GET
  def _getName(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QSSGRhiTexture::name' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QSSGRhiTexture. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray QSSGRhiTexture::name
    address = self.uglySide.call('ritual_get_14QSSGRhiTexture4name')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @texture.GET
  def _getTexture(self) -> Optional[QRhiTexture]:
    """
    Reads Qt's data member 'QRhiTexture * QSSGRhiTexture::texture'.
    """
    #  reads the data member QRhiTexture * QSSGRhiTexture::texture
    address = self.uglySide.call('ritual_get_14QSSGRhiTexture7texture')
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  @samplerDesc.GET
  def _getSamplerDesc(self) -> QSSGRhiSamplerDescription:
    """
    Reads Qt's data member 'QSSGRhiSamplerDescription
    QSSGRhiTexture::samplerDesc' in place: what it gives stands for the
    member itself, and a change made through it changes this QSSGRhiTexture.
    It keeps this object alive while it is held.
    """
    #  reads the data member QSSGRhiSamplerDescription
    #      QSSGRhiTexture::samplerDesc
    address = self.uglySide.call('ritual_get_14QSSGRhiTexture11samplerDesc')
    from . import QSSGRhiSamplerDescription
    return QSSGRhiSamplerDescription._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.SET
  def _setName(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QSSGRhiTexture::name'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('name', value, QByteArray)
    #  writes the data member QByteArray QSSGRhiTexture::name
    self.uglySide.call(
        'ritual_set_14QSSGRhiTexture4name', self._valueOf(value),
    )

  @texture.SET
  def _setTexture(self, value: QRhiTexture) -> None:
    """
    Writes Qt's data member 'QRhiTexture * QSSGRhiTexture::texture'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiTexture
    if not isinstance(value, (QRhiTexture, NoneType)):
      raise TypeException('texture', value, QRhiTexture, NoneType)
    #  writes the data member QRhiTexture * QSSGRhiTexture::texture
    self.uglySide.call(
        'ritual_set_14QSSGRhiTexture7texture', self._addressOf(value),
    )

  @samplerDesc.SET
  def _setSamplerDesc(self, value: QSSGRhiSamplerDescription) -> None:
    """
    Writes Qt's data member 'QSSGRhiSamplerDescription
    QSSGRhiTexture::samplerDesc'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSSGRhiSamplerDescription
    if not isinstance(value, QSSGRhiSamplerDescription):
      raise TypeException('samplerDesc', value, QSSGRhiSamplerDescription)
    #  writes the data member QSSGRhiSamplerDescription
    #      QSSGRhiTexture::samplerDesc
    self.uglySide.call(
        'ritual_set_14QSSGRhiTexture11samplerDesc', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGRhiTexture:
    """
    Gives a new QSSGRhiTexture made by Qt's copy constructor: a C++
    QSSGRhiTexture of its own, which Python owns, holding what this one
    holds.
    """
    return QSSGRhiTexture(self)

  def __deepcopy__(self, memo: dict) -> QSSGRhiTexture:
    """As '__copy__': C++ copies a QSSGRhiTexture whole."""
    return QSSGRhiTexture(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSSGRhiTexture::QSSGRhiTexture()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qssgrhitexture.html#QSSGRhiTexture
    """
    #  QSSGRhiTexture::QSSGRhiTexture()
    self._noteCreation(QSSGRhiTexture, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN14QSSGRhiTextureC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSSGRhiTexture) -> None:
    """
    Notes what was given, for Qt's 'QSSGRhiTexture::QSSGRhiTexture(const
    QSSGRhiTexture &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qssgrhitexture.html#QSSGRhiTexture

    Parameters
    ----------

    other : QSSGRhiTexture
      Passed on as a value: Qt reads the C++ QSSGRhiTexture, which stays
      Python's own.
    """
    #  QSSGRhiTexture::QSSGRhiTexture(const QSSGRhiTexture &other)
    self._noteCreation(QSSGRhiTexture, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN14QSSGRhiTextureC1ERKS_',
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


#  Qt's 'QHash<QByteArray, QSSGRhiTexture>', which 'QHash[QByteArray,
#  QSSGRhiTexture]' gives. It is completed here, in the file of the class
#  whose rituals it has.
from ..QtCore import QByteArray
QHash.createSpecialization(
    QByteArray, QSSGRhiTexture, 'value',
    keyCrossing='value',
    make='ritual_map_make_QHash_QByteArray_QSSGRhiTexture',
    put='ritual_map_put_QHash_QByteArray_QSSGRhiTexture',
    size='ritual_map_size_QHash_QByteArray_QSSGRhiTexture',
    key='ritual_map_key_QHash_QByteArray_QSSGRhiTexture',
    value='ritual_map_value_QHash_QByteArray_QSSGRhiTexture',
    has='ritual_map_has_QHash_QByteArray_QSSGRhiTexture',
    get='ritual_map_get_QHash_QByteArray_QSSGRhiTexture',
    drop='ritual_map_drop_QHash_QByteArray_QSSGRhiTexture',
)
