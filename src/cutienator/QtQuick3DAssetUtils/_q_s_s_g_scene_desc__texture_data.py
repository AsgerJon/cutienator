"""
QSSGSceneDesc::TextureData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DAssetUtils/6.12.0/QtQuick3DAssetUtils/private/qssgscenedesc_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGSceneDesc::TextureData to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum, WAIT
from ..occult import Rituals
from . import QSSGSceneDesc

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray, QSize
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QSize = WAIT['QSize']


class TextureData(QSSGSceneDesc.Node):
  """
  The cute side of Qt's QSSGSceneDesc::TextureData: a plain Python object
  standing in front of one C++ QSSGSceneDesc::TextureData.

  It is built on the cute 'QSSGSceneDesc::Node', as Qt's
  QSSGSceneDesc::TextureData is built on Qt's QSSGSceneDesc::Node, and has
  everything that class has.

  C++ hands a QSSGSceneDesc::TextureData around as a copy, so every C++
  QSSGSceneDesc::TextureData behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QSSGSceneDesc::TextureData yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QSSGSceneDesc::TextureData that Python can read are attributes, 4 in all:
  'data', 'sz', 'fmt', 'flgs'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGSceneDesc::TextureData::~TextureData()': the destructor: Python
    removes its C++ QSSGSceneDesc::TextureData by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QSSGSceneDesc::TextureData is created at the first use, not by
    'QSSGSceneDesc::TextureData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGSceneDesc::TextureData back gives a copy the
    ritual made for Python, in a new cute QSSGSceneDesc::TextureData.
  """

  #  The enums Qt writes inside QSSGSceneDesc::TextureData, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class Flags(CuteNum, scoped=True):
    """
    The enum 'QSSGSceneDesc::TextureData::Flags' of Qt, with the 1 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    Compressed = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGSceneDesc::TextureData'

  #  Qt's '~QSSGSceneDesc::TextureData()'. Naming it makes this a value
  #  class: Python owns every C++ QSSGSceneDesc::TextureData behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN13QSSGSceneDesc11TextureDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGSceneDesc::TextureData, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  data = Field()
  sz = Field()
  fmt = Field()
  flgs = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @data.GET
  def _getData(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QSSGSceneDesc::TextureData::data' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGSceneDesc::TextureData. It keeps this object
    alive while it is held.
    """
    #  reads the data member QByteArray QSSGSceneDesc::TextureData::data
    address = self.uglySide.call(
        'ritual_get_13QSSGSceneDesc11TextureData4data',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @sz.GET
  def _getSz(self) -> QSize:
    """
    Reads Qt's data member 'QSize QSSGSceneDesc::TextureData::sz' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSSGSceneDesc::TextureData. It keeps this object alive while
    it is held.
    """
    #  reads the data member QSize QSSGSceneDesc::TextureData::sz
    address = self.uglySide.call(
        'ritual_get_13QSSGSceneDesc11TextureData2sz',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @fmt.GET
  def _getFmt(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QSSGSceneDesc::TextureData::fmt' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGSceneDesc::TextureData. It keeps this object
    alive while it is held.
    """
    #  reads the data member QByteArray QSSGSceneDesc::TextureData::fmt
    address = self.uglySide.call(
        'ritual_get_13QSSGSceneDesc11TextureData3fmt',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @flgs.GET
  def _getFlgs(self) -> int:
    """
    Reads Qt's data member 'quint8 QSSGSceneDesc::TextureData::flgs'.
    """
    #  reads the data member quint8 QSSGSceneDesc::TextureData::flgs
    return self.uglySide.call('ritual_get_13QSSGSceneDesc11TextureData4flgs')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @data.SET
  def _setData(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QSSGSceneDesc::TextureData::data'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('data', value, QByteArray)
    #  writes the data member QByteArray QSSGSceneDesc::TextureData::data
    self.uglySide.call(
        'ritual_set_13QSSGSceneDesc11TextureData4data', self._valueOf(value),
    )

  @sz.SET
  def _setSz(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QSSGSceneDesc::TextureData::sz'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('sz', value, QSize)
    #  writes the data member QSize QSSGSceneDesc::TextureData::sz
    self.uglySide.call(
        'ritual_set_13QSSGSceneDesc11TextureData2sz', self._valueOf(value),
    )

  @fmt.SET
  def _setFmt(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QSSGSceneDesc::TextureData::fmt'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('fmt', value, QByteArray)
    #  writes the data member QByteArray QSSGSceneDesc::TextureData::fmt
    self.uglySide.call(
        'ritual_set_13QSSGSceneDesc11TextureData3fmt', self._valueOf(value),
    )

  @flgs.SET
  def _setFlgs(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QSSGSceneDesc::TextureData::flgs'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('flgs', value, int)
    #  writes the data member quint8 QSSGSceneDesc::TextureData::flgs
    self.uglySide.call('ritual_set_13QSSGSceneDesc11TextureData4flgs', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> TextureData:
    """
    Gives a new QSSGSceneDesc::TextureData made by Qt's copy constructor: a
    C++ QSSGSceneDesc::TextureData of its own, which Python owns, holding
    what this one holds.
    """
    return TextureData(self)

  def __deepcopy__(self, memo: dict) -> TextureData:
    """As '__copy__': C++ copies a QSSGSceneDesc::TextureData whole."""
    return TextureData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QByteArray, QSize, QByteArray)
  @overload(QByteArray, QSize, QByteArray, int)
  @overload(QByteArray, QSize, QByteArray, int, QByteArray)
  def __init__(
      self,
      textureData: QByteArray,
      size: QSize,
      format: QByteArray,
      flags: int = 0,
      name: Optional[QByteArray] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QSSGSceneDesc::TextureData::TextureData(const QByteArray &textureData,
    QSize size, const QByteArray &format, quint8 flags, QByteArray name)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgscenedesc-texturedata.html#TextureData

    Parameters
    ----------

    textureData : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    format : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    flags : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    name : Optional[QByteArray]
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own. May be left out, as in Qt: a new 'QByteArray()' is then passed on.
    """
    #  QSSGSceneDesc::TextureData::TextureData(const QByteArray &textureData,
    #      QSize size, const QByteArray &format, quint8 flags, QByteArray
    #      name)
    if name is None:
      from ..QtCore import QByteArray
      name = QByteArray()
    self._noteCreation(TextureData, lambda: Rituals.callFrom(
        'QtQuick3DAssetUtils',
        'ritual_ZN13QSSGSceneDesc11TextureDataC1ERK10QByteArray5QSizeS3_hS1'
        '_',
        self._valueOf(textureData), self._valueOf(size),
        self._valueOf(format), flags, self._valueOf(name),
    ))

  @overload(THIS)
  def __init__(self, other: TextureData) -> None:
    """
    Notes what was given, for Qt's
    'QSSGSceneDesc::TextureData::TextureData(const QSSGSceneDesc::TextureData
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgscenedesc-texturedata.html#TextureData

    Parameters
    ----------

    other : TextureData
      Passed on as a value: Qt reads the C++ QSSGSceneDesc::TextureData,
      which stays Python's own.
    """
    #  QSSGSceneDesc::TextureData::TextureData(const
    #      QSSGSceneDesc::TextureData &other)
    self._noteCreation(TextureData, lambda: Rituals.callFrom(
        'QtQuick3DAssetUtils',
        'ritual_ZN13QSSGSceneDesc11TextureDataC1ERKS0_',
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
