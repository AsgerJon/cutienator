"""
QShaderDescriptionPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qshaderdescription_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QShaderDescriptionPrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QShaderDescription

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QDataStream, QJsonDocument
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDataStream = WAIT['QDataStream']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QShaderDescriptionPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QShaderDescriptionPrivate: a plain Python object
  standing in front of one C++ QShaderDescriptionPrivate.

  C++ hands a QShaderDescriptionPrivate around as a copy, so every C++
  QShaderDescriptionPrivate behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QShaderDescriptionPrivate that has a ritual and that
  Python can call so far, 4 names in all: 'get', 'makeDoc', 'writeToStream',
  'loadFromStream'. It can be made from Python, in 2 ways; see '__init__'.
  The data members of Qt's QShaderDescriptionPrivate that Python can read are
  attributes, 16 in all: 'ref', 'inVars', 'outVars', 'uniformBlocks',
  'pushConstantBlocks', 'storageBlocks', 'combinedImageSamplers',
  'separateImages', 'separateSamplers', 'storageImages', 'inBuiltins',
  'outBuiltins', 'tessOutVertCount', 'tessMode', 'tessWind', 'tessPart'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QShaderDescriptionPrivate
    *QShaderDescriptionPrivate::get(const QShaderDescription *desc)': takes
    in Python what 'QShaderDescriptionPrivate
    *QShaderDescriptionPrivate::get(QShaderDescription *desc)' takes.
  - Qt's 'QShaderDescriptionPrivate::~QShaderDescriptionPrivate()': the
    destructor: Python removes its C++ QShaderDescriptionPrivate by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QShaderDescriptionPrivate is created at the first use, not by
    'QShaderDescriptionPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QShaderDescriptionPrivate back gives a copy the
    ritual made for Python, in a new cute QShaderDescriptionPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QShaderDescription)
  @overload(NoneType)
  def get(
      desc: Optional[QShaderDescription],
  ) -> Optional[QShaderDescriptionPrivate]:
    """
    Calls Qt's 'QShaderDescriptionPrivate
    *QShaderDescriptionPrivate::get(QShaderDescription *desc)'.

    Qt's own words: https://doc.qt.io/qt-6/qshaderdescriptionprivate.html#get

    Parameters
    ----------

    desc : Optional[QShaderDescription]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QShaderDescriptionPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QShaderDescriptionPrivate
    #      *QShaderDescriptionPrivate::get(QShaderDescription *desc)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN25QShaderDescriptionPrivate3getEP18QShaderDescription',
        CuteMixin._addressOf(desc),
    )
    return QShaderDescriptionPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QShaderDescriptionPrivate'

  #  Qt's '~QShaderDescriptionPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QShaderDescriptionPrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN25QShaderDescriptionPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QShaderDescriptionPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  ref = Field()
  inVars = Field()
  outVars = Field()
  uniformBlocks = Field()
  pushConstantBlocks = Field()
  storageBlocks = Field()
  combinedImageSamplers = Field()
  separateImages = Field()
  separateSamplers = Field()
  storageImages = Field()
  inBuiltins = Field()
  outBuiltins = Field()
  tessOutVertCount = Field()
  tessMode = Field()
  tessWind = Field()
  tessPart = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ref.GET
  def _getRef(self) -> QAtomicInt:
    """
    Reads Qt's data member 'QAtomicInt QShaderDescriptionPrivate::ref' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QShaderDescriptionPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QAtomicInt QShaderDescriptionPrivate::ref
    address = self.uglySide.call(
        'ritual_get_25QShaderDescriptionPrivate3ref',
    )
    from ..QtCore import QAtomicInt
    return QAtomicInt._cuteInside(address, self)

  @inVars.GET
  def _getInVars(self) -> QList[QShaderDescription.InOutVariable]:
    """
    Reads Qt's data member 'QList<QShaderDescription::InOutVariable>
    QShaderDescriptionPrivate::inVars' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QShaderDescriptionPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QShaderDescription::InOutVariable>
    #      QShaderDescriptionPrivate::inVars
    address = self.uglySide.call(
        'ritual_get_25QShaderDescriptionPrivate6inVars',
    )
    return QList[QShaderDescription.InOutVariable]._cuteInside(address, self)

  @outVars.GET
  def _getOutVars(self) -> QList[QShaderDescription.InOutVariable]:
    """
    Reads Qt's data member 'QList<QShaderDescription::InOutVariable>
    QShaderDescriptionPrivate::outVars' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QShaderDescriptionPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QShaderDescription::InOutVariable>
    #      QShaderDescriptionPrivate::outVars
    address = self.uglySide.call(
        'ritual_get_25QShaderDescriptionPrivate7outVars',
    )
    return QList[QShaderDescription.InOutVariable]._cuteInside(address, self)

  @uniformBlocks.GET
  def _getUniformBlocks(self) -> QList[QShaderDescription.UniformBlock]:
    """
    Reads Qt's data member 'QList<QShaderDescription::UniformBlock>
    QShaderDescriptionPrivate::uniformBlocks' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QShaderDescriptionPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QShaderDescription::UniformBlock>
    #      QShaderDescriptionPrivate::uniformBlocks
    address = self.uglySide.call(
        'ritual_get_25QShaderDescriptionPrivate13uniformBlocks',
    )
    return QList[QShaderDescription.UniformBlock]._cuteInside(address, self)

  @pushConstantBlocks.GET
  def _getPushConstantBlocks(
      self,
  ) -> QList[QShaderDescription.PushConstantBlock]:
    """
    Reads Qt's data member 'QList<QShaderDescription::PushConstantBlock>
    QShaderDescriptionPrivate::pushConstantBlocks' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QShaderDescriptionPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QShaderDescription::PushConstantBlock>
    #      QShaderDescriptionPrivate::pushConstantBlocks
    address = self.uglySide.call(
        'ritual_get_25QShaderDescriptionPrivate18pushConstantBlocks',
    )
    return QList[QShaderDescription.PushConstantBlock]._cuteInside(address, self)

  @storageBlocks.GET
  def _getStorageBlocks(self) -> QList[QShaderDescription.StorageBlock]:
    """
    Reads Qt's data member 'QList<QShaderDescription::StorageBlock>
    QShaderDescriptionPrivate::storageBlocks' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QShaderDescriptionPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QShaderDescription::StorageBlock>
    #      QShaderDescriptionPrivate::storageBlocks
    address = self.uglySide.call(
        'ritual_get_25QShaderDescriptionPrivate13storageBlocks',
    )
    return QList[QShaderDescription.StorageBlock]._cuteInside(address, self)

  @combinedImageSamplers.GET
  def _getCombinedImageSamplers(
      self,
  ) -> QList[QShaderDescription.InOutVariable]:
    """
    Reads Qt's data member 'QList<QShaderDescription::InOutVariable>
    QShaderDescriptionPrivate::combinedImageSamplers' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QShaderDescriptionPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QShaderDescription::InOutVariable>
    #      QShaderDescriptionPrivate::combinedImageSamplers
    address = self.uglySide.call(
        'ritual_get_25QShaderDescriptionPrivate21combinedImageSamplers',
    )
    return QList[QShaderDescription.InOutVariable]._cuteInside(address, self)

  @separateImages.GET
  def _getSeparateImages(self) -> QList[QShaderDescription.InOutVariable]:
    """
    Reads Qt's data member 'QList<QShaderDescription::InOutVariable>
    QShaderDescriptionPrivate::separateImages' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QShaderDescriptionPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QShaderDescription::InOutVariable>
    #      QShaderDescriptionPrivate::separateImages
    address = self.uglySide.call(
        'ritual_get_25QShaderDescriptionPrivate14separateImages',
    )
    return QList[QShaderDescription.InOutVariable]._cuteInside(address, self)

  @separateSamplers.GET
  def _getSeparateSamplers(self) -> QList[QShaderDescription.InOutVariable]:
    """
    Reads Qt's data member 'QList<QShaderDescription::InOutVariable>
    QShaderDescriptionPrivate::separateSamplers' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QShaderDescriptionPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QShaderDescription::InOutVariable>
    #      QShaderDescriptionPrivate::separateSamplers
    address = self.uglySide.call(
        'ritual_get_25QShaderDescriptionPrivate16separateSamplers',
    )
    return QList[QShaderDescription.InOutVariable]._cuteInside(address, self)

  @storageImages.GET
  def _getStorageImages(self) -> QList[QShaderDescription.InOutVariable]:
    """
    Reads Qt's data member 'QList<QShaderDescription::InOutVariable>
    QShaderDescriptionPrivate::storageImages' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QShaderDescriptionPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QShaderDescription::InOutVariable>
    #      QShaderDescriptionPrivate::storageImages
    address = self.uglySide.call(
        'ritual_get_25QShaderDescriptionPrivate13storageImages',
    )
    return QList[QShaderDescription.InOutVariable]._cuteInside(address, self)

  @inBuiltins.GET
  def _getInBuiltins(self) -> QList[QShaderDescription.BuiltinVariable]:
    """
    Reads Qt's data member 'QList<QShaderDescription::BuiltinVariable>
    QShaderDescriptionPrivate::inBuiltins' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QShaderDescriptionPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QShaderDescription::BuiltinVariable>
    #      QShaderDescriptionPrivate::inBuiltins
    address = self.uglySide.call(
        'ritual_get_25QShaderDescriptionPrivate10inBuiltins',
    )
    return QList[QShaderDescription.BuiltinVariable]._cuteInside(address, self)

  @outBuiltins.GET
  def _getOutBuiltins(self) -> QList[QShaderDescription.BuiltinVariable]:
    """
    Reads Qt's data member 'QList<QShaderDescription::BuiltinVariable>
    QShaderDescriptionPrivate::outBuiltins' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QShaderDescriptionPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QShaderDescription::BuiltinVariable>
    #      QShaderDescriptionPrivate::outBuiltins
    address = self.uglySide.call(
        'ritual_get_25QShaderDescriptionPrivate11outBuiltins',
    )
    return QList[QShaderDescription.BuiltinVariable]._cuteInside(address, self)

  @tessOutVertCount.GET
  def _getTessOutVertCount(self) -> int:
    """
    Reads Qt's data member 'uint
    QShaderDescriptionPrivate::tessOutVertCount'.
    """
    #  reads the data member uint QShaderDescriptionPrivate::tessOutVertCount
    return self.uglySide.call(
        'ritual_get_25QShaderDescriptionPrivate16tessOutVertCount',
    )

  @tessMode.GET
  def _getTessMode(self) -> QShaderDescription.TessellationMode:
    """
    Reads Qt's data member 'QShaderDescription::TessellationMode
    QShaderDescriptionPrivate::tessMode'.
    """
    #  reads the data member QShaderDescription::TessellationMode
    #      QShaderDescriptionPrivate::tessMode
    return QShaderDescription.TessellationMode(self.uglySide.call(
        'ritual_get_25QShaderDescriptionPrivate8tessMode',
    ))

  @tessWind.GET
  def _getTessWind(self) -> QShaderDescription.TessellationWindingOrder:
    """
    Reads Qt's data member 'QShaderDescription::TessellationWindingOrder
    QShaderDescriptionPrivate::tessWind'.
    """
    #  reads the data member QShaderDescription::TessellationWindingOrder
    #      QShaderDescriptionPrivate::tessWind
    return QShaderDescription.TessellationWindingOrder(self.uglySide.call(
        'ritual_get_25QShaderDescriptionPrivate8tessWind',
    ))

  @tessPart.GET
  def _getTessPart(self) -> QShaderDescription.TessellationPartitioning:
    """
    Reads Qt's data member 'QShaderDescription::TessellationPartitioning
    QShaderDescriptionPrivate::tessPart'.
    """
    #  reads the data member QShaderDescription::TessellationPartitioning
    #      QShaderDescriptionPrivate::tessPart
    return QShaderDescription.TessellationPartitioning(self.uglySide.call(
        'ritual_get_25QShaderDescriptionPrivate8tessPart',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ref.SET
  def _setRef(self, value: QAtomicInt) -> None:
    """
    Writes Qt's data member 'QAtomicInt QShaderDescriptionPrivate::ref'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QAtomicInt
    if not isinstance(value, QAtomicInt):
      raise TypeException('ref', value, QAtomicInt)
    #  writes the data member QAtomicInt QShaderDescriptionPrivate::ref
    self.uglySide.call(
        'ritual_set_25QShaderDescriptionPrivate3ref', self._valueOf(value),
    )

  @inVars.SET
  def _setInVars(
      self,
      value: QList[QShaderDescription.InOutVariable],
  ) -> None:
    """
    Writes Qt's data member 'QList<QShaderDescription::InOutVariable>
    QShaderDescriptionPrivate::inVars'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QShaderDescription.InOutVariable](value)
    if not isinstance(value, QList[QShaderDescription.InOutVariable]):
      raise TypeException(
          'inVars', value, QList[QShaderDescription.InOutVariable])
    #  writes the data member QList<QShaderDescription::InOutVariable>
    #      QShaderDescriptionPrivate::inVars
    self.uglySide.call(
        'ritual_set_25QShaderDescriptionPrivate6inVars',
        self._valueOf(value),
    )

  @outVars.SET
  def _setOutVars(
      self,
      value: QList[QShaderDescription.InOutVariable],
  ) -> None:
    """
    Writes Qt's data member 'QList<QShaderDescription::InOutVariable>
    QShaderDescriptionPrivate::outVars'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QShaderDescription.InOutVariable](value)
    if not isinstance(value, QList[QShaderDescription.InOutVariable]):
      raise TypeException(
          'outVars', value, QList[QShaderDescription.InOutVariable])
    #  writes the data member QList<QShaderDescription::InOutVariable>
    #      QShaderDescriptionPrivate::outVars
    self.uglySide.call(
        'ritual_set_25QShaderDescriptionPrivate7outVars',
        self._valueOf(value),
    )

  @uniformBlocks.SET
  def _setUniformBlocks(
      self,
      value: QList[QShaderDescription.UniformBlock],
  ) -> None:
    """
    Writes Qt's data member 'QList<QShaderDescription::UniformBlock>
    QShaderDescriptionPrivate::uniformBlocks'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QShaderDescription.UniformBlock](value)
    if not isinstance(value, QList[QShaderDescription.UniformBlock]):
      raise TypeException(
          'uniformBlocks', value, QList[QShaderDescription.UniformBlock])
    #  writes the data member QList<QShaderDescription::UniformBlock>
    #      QShaderDescriptionPrivate::uniformBlocks
    self.uglySide.call(
        'ritual_set_25QShaderDescriptionPrivate13uniformBlocks',
        self._valueOf(value),
    )

  @pushConstantBlocks.SET
  def _setPushConstantBlocks(
      self,
      value: QList[QShaderDescription.PushConstantBlock],
  ) -> None:
    """
    Writes Qt's data member 'QList<QShaderDescription::PushConstantBlock>
    QShaderDescriptionPrivate::pushConstantBlocks'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QShaderDescription.PushConstantBlock](value)
    if not isinstance(value, QList[QShaderDescription.PushConstantBlock]):
      raise TypeException(
          'pushConstantBlocks', value, QList[QShaderDescription.PushConstantBlock])
    #  writes the data member QList<QShaderDescription::PushConstantBlock>
    #      QShaderDescriptionPrivate::pushConstantBlocks
    self.uglySide.call(
        'ritual_set_25QShaderDescriptionPrivate18pushConstantBlocks',
        self._valueOf(value),
    )

  @storageBlocks.SET
  def _setStorageBlocks(
      self,
      value: QList[QShaderDescription.StorageBlock],
  ) -> None:
    """
    Writes Qt's data member 'QList<QShaderDescription::StorageBlock>
    QShaderDescriptionPrivate::storageBlocks'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QShaderDescription.StorageBlock](value)
    if not isinstance(value, QList[QShaderDescription.StorageBlock]):
      raise TypeException(
          'storageBlocks', value, QList[QShaderDescription.StorageBlock])
    #  writes the data member QList<QShaderDescription::StorageBlock>
    #      QShaderDescriptionPrivate::storageBlocks
    self.uglySide.call(
        'ritual_set_25QShaderDescriptionPrivate13storageBlocks',
        self._valueOf(value),
    )

  @combinedImageSamplers.SET
  def _setCombinedImageSamplers(
      self,
      value: QList[QShaderDescription.InOutVariable],
  ) -> None:
    """
    Writes Qt's data member 'QList<QShaderDescription::InOutVariable>
    QShaderDescriptionPrivate::combinedImageSamplers'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QShaderDescription.InOutVariable](value)
    if not isinstance(value, QList[QShaderDescription.InOutVariable]):
      raise TypeException(
          'combinedImageSamplers', value, QList[QShaderDescription.InOutVariable])
    #  writes the data member QList<QShaderDescription::InOutVariable>
    #      QShaderDescriptionPrivate::combinedImageSamplers
    self.uglySide.call(
        'ritual_set_25QShaderDescriptionPrivate21combinedImageSamplers',
        self._valueOf(value),
    )

  @separateImages.SET
  def _setSeparateImages(
      self,
      value: QList[QShaderDescription.InOutVariable],
  ) -> None:
    """
    Writes Qt's data member 'QList<QShaderDescription::InOutVariable>
    QShaderDescriptionPrivate::separateImages'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QShaderDescription.InOutVariable](value)
    if not isinstance(value, QList[QShaderDescription.InOutVariable]):
      raise TypeException(
          'separateImages', value, QList[QShaderDescription.InOutVariable])
    #  writes the data member QList<QShaderDescription::InOutVariable>
    #      QShaderDescriptionPrivate::separateImages
    self.uglySide.call(
        'ritual_set_25QShaderDescriptionPrivate14separateImages',
        self._valueOf(value),
    )

  @separateSamplers.SET
  def _setSeparateSamplers(
      self,
      value: QList[QShaderDescription.InOutVariable],
  ) -> None:
    """
    Writes Qt's data member 'QList<QShaderDescription::InOutVariable>
    QShaderDescriptionPrivate::separateSamplers'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QShaderDescription.InOutVariable](value)
    if not isinstance(value, QList[QShaderDescription.InOutVariable]):
      raise TypeException(
          'separateSamplers', value, QList[QShaderDescription.InOutVariable])
    #  writes the data member QList<QShaderDescription::InOutVariable>
    #      QShaderDescriptionPrivate::separateSamplers
    self.uglySide.call(
        'ritual_set_25QShaderDescriptionPrivate16separateSamplers',
        self._valueOf(value),
    )

  @storageImages.SET
  def _setStorageImages(
      self,
      value: QList[QShaderDescription.InOutVariable],
  ) -> None:
    """
    Writes Qt's data member 'QList<QShaderDescription::InOutVariable>
    QShaderDescriptionPrivate::storageImages'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QShaderDescription.InOutVariable](value)
    if not isinstance(value, QList[QShaderDescription.InOutVariable]):
      raise TypeException(
          'storageImages', value, QList[QShaderDescription.InOutVariable])
    #  writes the data member QList<QShaderDescription::InOutVariable>
    #      QShaderDescriptionPrivate::storageImages
    self.uglySide.call(
        'ritual_set_25QShaderDescriptionPrivate13storageImages',
        self._valueOf(value),
    )

  @inBuiltins.SET
  def _setInBuiltins(
      self,
      value: QList[QShaderDescription.BuiltinVariable],
  ) -> None:
    """
    Writes Qt's data member 'QList<QShaderDescription::BuiltinVariable>
    QShaderDescriptionPrivate::inBuiltins'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QShaderDescription.BuiltinVariable](value)
    if not isinstance(value, QList[QShaderDescription.BuiltinVariable]):
      raise TypeException(
          'inBuiltins', value, QList[QShaderDescription.BuiltinVariable])
    #  writes the data member QList<QShaderDescription::BuiltinVariable>
    #      QShaderDescriptionPrivate::inBuiltins
    self.uglySide.call(
        'ritual_set_25QShaderDescriptionPrivate10inBuiltins',
        self._valueOf(value),
    )

  @outBuiltins.SET
  def _setOutBuiltins(
      self,
      value: QList[QShaderDescription.BuiltinVariable],
  ) -> None:
    """
    Writes Qt's data member 'QList<QShaderDescription::BuiltinVariable>
    QShaderDescriptionPrivate::outBuiltins'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QShaderDescription.BuiltinVariable](value)
    if not isinstance(value, QList[QShaderDescription.BuiltinVariable]):
      raise TypeException(
          'outBuiltins', value, QList[QShaderDescription.BuiltinVariable])
    #  writes the data member QList<QShaderDescription::BuiltinVariable>
    #      QShaderDescriptionPrivate::outBuiltins
    self.uglySide.call(
        'ritual_set_25QShaderDescriptionPrivate11outBuiltins',
        self._valueOf(value),
    )

  @tessOutVertCount.SET
  def _setTessOutVertCount(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QShaderDescriptionPrivate::tessOutVertCount'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('tessOutVertCount', value, int)
    #  writes the data member uint
    #      QShaderDescriptionPrivate::tessOutVertCount
    self.uglySide.call(
        'ritual_set_25QShaderDescriptionPrivate16tessOutVertCount', value,
    )

  @tessMode.SET
  def _setTessMode(self, value: QShaderDescription.TessellationMode) -> None:
    """
    Writes Qt's data member 'QShaderDescription::TessellationMode
    QShaderDescriptionPrivate::tessMode'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QShaderDescription.TessellationMode):
      raise TypeException(
          'tessMode', value, QShaderDescription.TessellationMode)
    #  writes the data member QShaderDescription::TessellationMode
    #      QShaderDescriptionPrivate::tessMode
    self.uglySide.call(
        'ritual_set_25QShaderDescriptionPrivate8tessMode', value.value,
    )

  @tessWind.SET
  def _setTessWind(
      self,
      value: QShaderDescription.TessellationWindingOrder,
  ) -> None:
    """
    Writes Qt's data member 'QShaderDescription::TessellationWindingOrder
    QShaderDescriptionPrivate::tessWind'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QShaderDescription.TessellationWindingOrder):
      raise TypeException(
          'tessWind', value, QShaderDescription.TessellationWindingOrder)
    #  writes the data member QShaderDescription::TessellationWindingOrder
    #      QShaderDescriptionPrivate::tessWind
    self.uglySide.call(
        'ritual_set_25QShaderDescriptionPrivate8tessWind', value.value,
    )

  @tessPart.SET
  def _setTessPart(
      self,
      value: QShaderDescription.TessellationPartitioning,
  ) -> None:
    """
    Writes Qt's data member 'QShaderDescription::TessellationPartitioning
    QShaderDescriptionPrivate::tessPart'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QShaderDescription.TessellationPartitioning):
      raise TypeException(
          'tessPart', value, QShaderDescription.TessellationPartitioning)
    #  writes the data member QShaderDescription::TessellationPartitioning
    #      QShaderDescriptionPrivate::tessPart
    self.uglySide.call(
        'ritual_set_25QShaderDescriptionPrivate8tessPart', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QShaderDescriptionPrivate:
    """
    Gives a new QShaderDescriptionPrivate made by Qt's copy constructor: a
    C++ QShaderDescriptionPrivate of its own, which Python owns, holding what
    this one holds.
    """
    return QShaderDescriptionPrivate(self)

  def __deepcopy__(self, memo: dict) -> QShaderDescriptionPrivate:
    """As '__copy__': C++ copies a QShaderDescriptionPrivate whole."""
    return QShaderDescriptionPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QShaderDescriptionPrivate::QShaderDescriptionPrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qshaderdescriptionprivate.html
    """
    #  QShaderDescriptionPrivate::QShaderDescriptionPrivate()
    self._noteCreation(QShaderDescriptionPrivate, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN25QShaderDescriptionPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QShaderDescriptionPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QShaderDescriptionPrivate::QShaderDescriptionPrivate(const
    QShaderDescriptionPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qshaderdescriptionprivate.html

    Parameters
    ----------

    other : QShaderDescriptionPrivate
      Passed on as a value: Qt reads the C++ QShaderDescriptionPrivate, which
      stays Python's own.
    """
    #  QShaderDescriptionPrivate::QShaderDescriptionPrivate(const
    #      QShaderDescriptionPrivate &other)
    self._noteCreation(QShaderDescriptionPrivate, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN25QShaderDescriptionPrivateC1ERKS_',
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

  def makeDoc(self) -> QJsonDocument:
    """
    Calls Qt's 'QJsonDocument QShaderDescriptionPrivate::makeDoc()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qshaderdescriptionprivate.html#makeDoc

    Returns
    -------

    QJsonDocument
      A new cute QJsonDocument around the copy Qt gave back. Python owns it.
    """
    #  QJsonDocument QShaderDescriptionPrivate::makeDoc()
    address = self.uglySide.call(
        'ritual_ZN25QShaderDescriptionPrivate7makeDocEv',
    )
    from ..QtCore import QJsonDocument
    return QJsonDocument._cuteOwning(address)

  @overload(QDataStream, int)
  @overload(NoneType, int)
  def writeToStream(
      self,
      stream: Optional[QDataStream],
      version: int,
  ) -> None:
    """
    Calls Qt's 'void QShaderDescriptionPrivate::writeToStream(QDataStream
    *stream, int version)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qshaderdescriptionprivate.html#writeToStream

    Parameters
    ----------

    stream : Optional[QDataStream]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    version : int
      Passed on as it is.
    """
    #  void QShaderDescriptionPrivate::writeToStream(QDataStream *stream, int
    #      version)
    self.uglySide.call(
        'ritual_ZN25QShaderDescriptionPrivate13writeToStreamEP11QDataStream'
        'i',
        self._addressOf(stream), version,
    )

  @overload(QDataStream, int)
  @overload(NoneType, int)
  def loadFromStream(
      self,
      stream: Optional[QDataStream],
      version: int,
  ) -> None:
    """
    Calls Qt's 'void QShaderDescriptionPrivate::loadFromStream(QDataStream
    *stream, int version)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qshaderdescriptionprivate.html#loadFromStream

    Parameters
    ----------

    stream : Optional[QDataStream]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    version : int
      Passed on as it is.
    """
    #  void QShaderDescriptionPrivate::loadFromStream(QDataStream *stream,
    #      int version)
    self.uglySide.call(
        'ritual_ZN25QShaderDescriptionPrivate14loadFromStreamEP11QDataStrea'
        'mi',
        self._addressOf(stream), version,
    )
