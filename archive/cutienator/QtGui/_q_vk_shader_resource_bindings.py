"""
QVkShaderResourceBindings binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qrhivulkan_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QVkShaderResourceBindings to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QRhiShaderResourceBindings

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional


class QVkShaderResourceBindings(QRhiShaderResourceBindings):
  """
  The cute side of Qt's QVkShaderResourceBindings: a plain Python object
  standing in front of one C++ QVkShaderResourceBindings.

  It is built on the cute 'QRhiShaderResourceBindings', as Qt's
  QVkShaderResourceBindings is built on Qt's QRhiShaderResourceBindings, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QVkShaderResourceBindings that has a ritual and that
  Python can call so far, 3 names in all: 'destroy', 'create',
  'updateResources'. None can be made from Python: one comes out of a
  function of another class that gives one back. The data members of Qt's
  QVkShaderResourceBindings that Python can read are attributes, 4 in all:
  'poolIndex', 'layout', 'lastActiveFrameSlot', 'generation'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QVkShaderResourceBindings::~QVkShaderResourceBindings()': the
    destructor: Python never removes a C++ QVkShaderResourceBindings.
  - Qt's 'writes the data member VkDescriptorSetLayout
    QVkShaderResourceBindings::layout': a data member of a type Python has no
    way to hand over yet.

  What has no ritual
  ------------------

  1 of the 5 functions Qt declares: 1 leans on 'QVkShaderResourceBindings.

  What to expect
  --------------

  - The C++ QVkShaderResourceBindings is created at the first use, not by
    'QVkShaderResourceBindings(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QVkShaderResourceBindings.
  - Each name of Qt's QVkShaderResourceBindings that has no cute function
    yet, '__init__', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  #  The classes Qt writes inside QVkShaderResourceBindings, each a class in
  #  here as in C++.

  class BoundResourceData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QVkShaderResourceBindings::BoundResourceData: a
    plain Python object standing in front of one C++
    QVkShaderResourceBindings::BoundResourceData.

    C++ hands a QVkShaderResourceBindings::BoundResourceData around as a
    copy, so every C++ QVkShaderResourceBindings::BoundResourceData behind a
    cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QVkShaderResourceBindings::BoundResourceData yet. It
    can be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QVkShaderResourceBindings::BoundResourceData::~BoundResourceData()':
      the destructor: Python removes its C++
      QVkShaderResourceBindings::BoundResourceData by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ QVkShaderResourceBindings::BoundResourceData is created at the
      first use, not by 'QVkShaderResourceBindings::BoundResourceData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QVkShaderResourceBindings::BoundResourceData back
      gives a copy the ritual made for Python, in a new cute
      QVkShaderResourceBindings::BoundResourceData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QVkShaderResourceBindings::BoundResourceData'

    #  Qt's '~QVkShaderResourceBindings::BoundResourceData()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QVkShaderResourceBindings::BoundResourceData behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN25QVkShaderResourceBindings17BoundResourceDataD1Ev')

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

    def __copy__(self) -> BoundResourceData:
      """
      Gives a new QVkShaderResourceBindings::BoundResourceData made by Qt's
      copy constructor: a C++ QVkShaderResourceBindings::BoundResourceData of
      its own, which Python owns, holding what this one holds.
      """
      return QVkShaderResourceBindings.BoundResourceData(self)

    def __deepcopy__(self, memo: dict) -> BoundResourceData:
      """As '__copy__': C++ copies a QVkShaderResourceBindings::BoundResourceData whole."""
      return QVkShaderResourceBindings.BoundResourceData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QVkShaderResourceBindings::BoundResourceData::BoundResourceData()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qvkshaderresourcebindings-boundresourcedata.html
      """
      #  QVkShaderResourceBindings::BoundResourceData::BoundResourceData()
      self._noteCreation(
          QVkShaderResourceBindings.BoundResourceData,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN25QVkShaderResourceBindings17BoundResourceDataC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QVkShaderResourceBindings.BoundResourceData,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QVkShaderResourceBindings::BoundResourceData::BoundResourceData(const
      QVkShaderResourceBindings::BoundResourceData &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qvkshaderresourcebindings-boundresourcedata.html

      Parameters
      ----------

      other : QVkShaderResourceBindings.BoundResourceData
        Passed on as a value: Qt reads the C++
        QVkShaderResourceBindings::BoundResourceData, which stays Python's
        own.
      """
      #  QVkShaderResourceBindings::BoundResourceData::BoundResourceData(
      #      const QVkShaderResourceBindings::BoundResourceData &other)
      self._noteCreation(
          QVkShaderResourceBindings.BoundResourceData,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN25QVkShaderResourceBindings17BoundResourceDataC1ERK'
              'S0_',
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

  class BoundSampledTextureData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QVkShaderResourceBindings::BoundSampledTextureData:
    a plain Python object standing in front of one C++
    QVkShaderResourceBindings::BoundSampledTextureData.

    C++ hands a QVkShaderResourceBindings::BoundSampledTextureData around as
    a copy, so every C++ QVkShaderResourceBindings::BoundSampledTextureData
    behind a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QVkShaderResourceBindings::BoundSampledTextureData
    yet. It can be made from Python, in 2 ways; see '__init__'. The data
    members of Qt's QVkShaderResourceBindings::BoundSampledTextureData that
    Python can read are attributes, 1 in all: 'count'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QVkShaderResourceBindings::BoundSampledTextureData::
      ~BoundSampledTextureData()': the destructor: Python removes its C++
      QVkShaderResourceBindings::BoundSampledTextureData by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QVkShaderResourceBindings::BoundSampledTextureData is created
      at the first use, not by
      'QVkShaderResourceBindings::BoundSampledTextureData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QVkShaderResourceBindings::BoundSampledTextureData
      back gives a copy the ritual made for Python, in a new cute
      QVkShaderResourceBindings::BoundSampledTextureData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QVkShaderResourceBindings::BoundSampledTextureData'

    #  Qt's '~QVkShaderResourceBindings::BoundSampledTextureData()'. Naming
    #  it makes this a value class: Python owns every C++
    #  QVkShaderResourceBindings::BoundSampledTextureData behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN25QVkShaderResourceBindings23BoundSampledTextureDataD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QVkShaderResourceBindings::BoundSampledTextureData, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    count = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @count.GET
    def _getCount(self) -> int:
      """
      Reads Qt's data member 'int
      QVkShaderResourceBindings::BoundSampledTextureData::count'.
      """
      #  reads the data member int
      #      QVkShaderResourceBindings::BoundSampledTextureData::count
      return self.uglySide.call(
          'ritual_get_25QVkShaderResourceBindings23BoundSampledTextureData5'
          'count',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @count.SET
    def _setCount(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QVkShaderResourceBindings::BoundSampledTextureData::count'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('count', value, int)
      #  writes the data member int
      #      QVkShaderResourceBindings::BoundSampledTextureData::count
      self.uglySide.call(
          'ritual_set_25QVkShaderResourceBindings23BoundSampledTextureData5'
          'count',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> BoundSampledTextureData:
      """
      Gives a new QVkShaderResourceBindings::BoundSampledTextureData made by
      Qt's copy constructor: a C++
      QVkShaderResourceBindings::BoundSampledTextureData of its own, which
      Python owns, holding what this one holds.
      """
      return QVkShaderResourceBindings.BoundSampledTextureData(self)

    def __deepcopy__(self, memo: dict) -> BoundSampledTextureData:
      """As '__copy__': C++ copies a QVkShaderResourceBindings::BoundSampledTextureData whole."""
      return QVkShaderResourceBindings.BoundSampledTextureData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QVkShaderResourceBindings::BoundSampledTextureData::
      BoundSampledTextureData()', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qvkshaderresourcebindings-boundsampledtexturedata.html
      """
      #  QVkShaderResourceBindings::BoundSampledTextureData::
      #      BoundSampledTextureData()
      self._noteCreation(
          QVkShaderResourceBindings.BoundSampledTextureData,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN25QVkShaderResourceBindings23BoundSampledTextureDat'
              'aC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QVkShaderResourceBindings.BoundSampledTextureData,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QVkShaderResourceBindings::BoundSampledTextureData::
      BoundSampledTextureData(const
      QVkShaderResourceBindings::BoundSampledTextureData &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qvkshaderresourcebindings-boundsampledtexturedata.html

      Parameters
      ----------

      other : QVkShaderResourceBindings.BoundSampledTextureData
        Passed on as a value: Qt reads the C++
        QVkShaderResourceBindings::BoundSampledTextureData, which stays
        Python's own.
      """
      #  QVkShaderResourceBindings::BoundSampledTextureData::
      #      BoundSampledTextureData(const
      #      QVkShaderResourceBindings::BoundSampledTextureData &other)
      self._noteCreation(
          QVkShaderResourceBindings.BoundSampledTextureData,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN25QVkShaderResourceBindings23BoundSampledTextureDat'
              'aC1ERKS0_',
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

  class BoundStorageBufferData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QVkShaderResourceBindings::BoundStorageBufferData:
    a plain Python object standing in front of one C++
    QVkShaderResourceBindings::BoundStorageBufferData.

    C++ hands a QVkShaderResourceBindings::BoundStorageBufferData around as a
    copy, so every C++ QVkShaderResourceBindings::BoundStorageBufferData
    behind a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QVkShaderResourceBindings::BoundStorageBufferData
    yet. It can be made from Python, in 2 ways; see '__init__'. The data
    members of Qt's QVkShaderResourceBindings::BoundStorageBufferData that
    Python can read are attributes, 2 in all: 'id', 'generation'; see the
    section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QVkShaderResourceBindings::BoundStorageBufferData::
      ~BoundStorageBufferData()': the destructor: Python removes its C++
      QVkShaderResourceBindings::BoundStorageBufferData by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QVkShaderResourceBindings::BoundStorageBufferData is created at
      the first use, not by
      'QVkShaderResourceBindings::BoundStorageBufferData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QVkShaderResourceBindings::BoundStorageBufferData
      back gives a copy the ritual made for Python, in a new cute
      QVkShaderResourceBindings::BoundStorageBufferData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QVkShaderResourceBindings::BoundStorageBufferData'

    #  Qt's '~QVkShaderResourceBindings::BoundStorageBufferData()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QVkShaderResourceBindings::BoundStorageBufferData behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN25QVkShaderResourceBindings22BoundStorageBufferDataD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QVkShaderResourceBindings::BoundStorageBufferData, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    id = Field()
    generation = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @id.GET
    def _getId(self) -> int:
      """
      Reads Qt's data member 'quint64
      QVkShaderResourceBindings::BoundStorageBufferData::id'.
      """
      #  reads the data member quint64
      #      QVkShaderResourceBindings::BoundStorageBufferData::id
      return self.uglySide.call(
          'ritual_get_25QVkShaderResourceBindings22BoundStorageBufferData2i'
          'd',
      )

    @generation.GET
    def _getGeneration(self) -> int:
      """
      Reads Qt's data member 'uint
      QVkShaderResourceBindings::BoundStorageBufferData::generation'.
      """
      #  reads the data member uint
      #      QVkShaderResourceBindings::BoundStorageBufferData::generation
      return self.uglySide.call(
          'ritual_get_25QVkShaderResourceBindings22BoundStorageBufferData10'
          'generation',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @id.SET
    def _setId(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64
      QVkShaderResourceBindings::BoundStorageBufferData::id'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('id', value, int)
      #  writes the data member quint64
      #      QVkShaderResourceBindings::BoundStorageBufferData::id
      self.uglySide.call(
          'ritual_set_25QVkShaderResourceBindings22BoundStorageBufferData2i'
          'd',
          value,
      )

    @generation.SET
    def _setGeneration(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QVkShaderResourceBindings::BoundStorageBufferData::generation'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('generation', value, int)
      #  writes the data member uint
      #      QVkShaderResourceBindings::BoundStorageBufferData::generation
      self.uglySide.call(
          'ritual_set_25QVkShaderResourceBindings22BoundStorageBufferData10'
          'generation',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> BoundStorageBufferData:
      """
      Gives a new QVkShaderResourceBindings::BoundStorageBufferData made by
      Qt's copy constructor: a C++
      QVkShaderResourceBindings::BoundStorageBufferData of its own, which
      Python owns, holding what this one holds.
      """
      return QVkShaderResourceBindings.BoundStorageBufferData(self)

    def __deepcopy__(self, memo: dict) -> BoundStorageBufferData:
      """As '__copy__': C++ copies a QVkShaderResourceBindings::BoundStorageBufferData whole."""
      return QVkShaderResourceBindings.BoundStorageBufferData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QVkShaderResourceBindings::BoundStorageBufferData::
      BoundStorageBufferData()', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qvkshaderresourcebindings-boundstoragebufferdata.html
      """
      #  QVkShaderResourceBindings::BoundStorageBufferData::
      #      BoundStorageBufferData()
      self._noteCreation(
          QVkShaderResourceBindings.BoundStorageBufferData,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN25QVkShaderResourceBindings22BoundStorageBufferData'
              'C1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QVkShaderResourceBindings.BoundStorageBufferData,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QVkShaderResourceBindings::BoundStorageBufferData::
      BoundStorageBufferData(const
      QVkShaderResourceBindings::BoundStorageBufferData &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qvkshaderresourcebindings-boundstoragebufferdata.html

      Parameters
      ----------

      other : QVkShaderResourceBindings.BoundStorageBufferData
        Passed on as a value: Qt reads the C++
        QVkShaderResourceBindings::BoundStorageBufferData, which stays
        Python's own.
      """
      #  QVkShaderResourceBindings::BoundStorageBufferData::
      #      BoundStorageBufferData(const
      #      QVkShaderResourceBindings::BoundStorageBufferData &other)
      self._noteCreation(
          QVkShaderResourceBindings.BoundStorageBufferData,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN25QVkShaderResourceBindings22BoundStorageBufferData'
              'C1ERKS0_',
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

  class BoundStorageImageData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QVkShaderResourceBindings::BoundStorageImageData: a
    plain Python object standing in front of one C++
    QVkShaderResourceBindings::BoundStorageImageData.

    C++ hands a QVkShaderResourceBindings::BoundStorageImageData around as a
    copy, so every C++ QVkShaderResourceBindings::BoundStorageImageData
    behind a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QVkShaderResourceBindings::BoundStorageImageData yet.
    It can be made from Python, in 2 ways; see '__init__'. The data members
    of Qt's QVkShaderResourceBindings::BoundStorageImageData that Python can
    read are attributes, 2 in all: 'id', 'generation'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QVkShaderResourceBindings::BoundStorageImageData::
      ~BoundStorageImageData()': the destructor: Python removes its C++
      QVkShaderResourceBindings::BoundStorageImageData by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QVkShaderResourceBindings::BoundStorageImageData is created at
      the first use, not by
      'QVkShaderResourceBindings::BoundStorageImageData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QVkShaderResourceBindings::BoundStorageImageData
      back gives a copy the ritual made for Python, in a new cute
      QVkShaderResourceBindings::BoundStorageImageData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QVkShaderResourceBindings::BoundStorageImageData'

    #  Qt's '~QVkShaderResourceBindings::BoundStorageImageData()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QVkShaderResourceBindings::BoundStorageImageData behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN25QVkShaderResourceBindings21BoundStorageImageDataD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QVkShaderResourceBindings::BoundStorageImageData, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    id = Field()
    generation = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @id.GET
    def _getId(self) -> int:
      """
      Reads Qt's data member 'quint64
      QVkShaderResourceBindings::BoundStorageImageData::id'.
      """
      #  reads the data member quint64
      #      QVkShaderResourceBindings::BoundStorageImageData::id
      return self.uglySide.call(
          'ritual_get_25QVkShaderResourceBindings21BoundStorageImageData2id',
      )

    @generation.GET
    def _getGeneration(self) -> int:
      """
      Reads Qt's data member 'uint
      QVkShaderResourceBindings::BoundStorageImageData::generation'.
      """
      #  reads the data member uint
      #      QVkShaderResourceBindings::BoundStorageImageData::generation
      return self.uglySide.call(
          'ritual_get_25QVkShaderResourceBindings21BoundStorageImageData10g'
          'eneration',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @id.SET
    def _setId(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64
      QVkShaderResourceBindings::BoundStorageImageData::id'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('id', value, int)
      #  writes the data member quint64
      #      QVkShaderResourceBindings::BoundStorageImageData::id
      self.uglySide.call(
          'ritual_set_25QVkShaderResourceBindings21BoundStorageImageData2id',
          value,
      )

    @generation.SET
    def _setGeneration(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QVkShaderResourceBindings::BoundStorageImageData::generation'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('generation', value, int)
      #  writes the data member uint
      #      QVkShaderResourceBindings::BoundStorageImageData::generation
      self.uglySide.call(
          'ritual_set_25QVkShaderResourceBindings21BoundStorageImageData10g'
          'eneration',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> BoundStorageImageData:
      """
      Gives a new QVkShaderResourceBindings::BoundStorageImageData made by
      Qt's copy constructor: a C++
      QVkShaderResourceBindings::BoundStorageImageData of its own, which
      Python owns, holding what this one holds.
      """
      return QVkShaderResourceBindings.BoundStorageImageData(self)

    def __deepcopy__(self, memo: dict) -> BoundStorageImageData:
      """As '__copy__': C++ copies a QVkShaderResourceBindings::BoundStorageImageData whole."""
      return QVkShaderResourceBindings.BoundStorageImageData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QVkShaderResourceBindings::BoundStorageImageData::
      BoundStorageImageData()', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qvkshaderresourcebindings-boundstorageimagedata.html
      """
      #  QVkShaderResourceBindings::BoundStorageImageData::
      #      BoundStorageImageData()
      self._noteCreation(
          QVkShaderResourceBindings.BoundStorageImageData,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN25QVkShaderResourceBindings21BoundStorageImageDataC'
              '1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QVkShaderResourceBindings.BoundStorageImageData,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QVkShaderResourceBindings::BoundStorageImageData::
      BoundStorageImageData(const
      QVkShaderResourceBindings::BoundStorageImageData &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qvkshaderresourcebindings-boundstorageimagedata.html

      Parameters
      ----------

      other : QVkShaderResourceBindings.BoundStorageImageData
        Passed on as a value: Qt reads the C++
        QVkShaderResourceBindings::BoundStorageImageData, which stays
        Python's own.
      """
      #  QVkShaderResourceBindings::BoundStorageImageData::
      #      BoundStorageImageData(const
      #      QVkShaderResourceBindings::BoundStorageImageData &other)
      self._noteCreation(
          QVkShaderResourceBindings.BoundStorageImageData,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN25QVkShaderResourceBindings21BoundStorageImageDataC'
              '1ERKS0_',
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

  class BoundUniformBufferData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QVkShaderResourceBindings::BoundUniformBufferData:
    a plain Python object standing in front of one C++
    QVkShaderResourceBindings::BoundUniformBufferData.

    C++ hands a QVkShaderResourceBindings::BoundUniformBufferData around as a
    copy, so every C++ QVkShaderResourceBindings::BoundUniformBufferData
    behind a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QVkShaderResourceBindings::BoundUniformBufferData
    yet. It can be made from Python, in 2 ways; see '__init__'. The data
    members of Qt's QVkShaderResourceBindings::BoundUniformBufferData that
    Python can read are attributes, 2 in all: 'id', 'generation'; see the
    section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QVkShaderResourceBindings::BoundUniformBufferData::
      ~BoundUniformBufferData()': the destructor: Python removes its C++
      QVkShaderResourceBindings::BoundUniformBufferData by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QVkShaderResourceBindings::BoundUniformBufferData is created at
      the first use, not by
      'QVkShaderResourceBindings::BoundUniformBufferData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QVkShaderResourceBindings::BoundUniformBufferData
      back gives a copy the ritual made for Python, in a new cute
      QVkShaderResourceBindings::BoundUniformBufferData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QVkShaderResourceBindings::BoundUniformBufferData'

    #  Qt's '~QVkShaderResourceBindings::BoundUniformBufferData()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QVkShaderResourceBindings::BoundUniformBufferData behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN25QVkShaderResourceBindings22BoundUniformBufferDataD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QVkShaderResourceBindings::BoundUniformBufferData, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    id = Field()
    generation = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @id.GET
    def _getId(self) -> int:
      """
      Reads Qt's data member 'quint64
      QVkShaderResourceBindings::BoundUniformBufferData::id'.
      """
      #  reads the data member quint64
      #      QVkShaderResourceBindings::BoundUniformBufferData::id
      return self.uglySide.call(
          'ritual_get_25QVkShaderResourceBindings22BoundUniformBufferData2i'
          'd',
      )

    @generation.GET
    def _getGeneration(self) -> int:
      """
      Reads Qt's data member 'uint
      QVkShaderResourceBindings::BoundUniformBufferData::generation'.
      """
      #  reads the data member uint
      #      QVkShaderResourceBindings::BoundUniformBufferData::generation
      return self.uglySide.call(
          'ritual_get_25QVkShaderResourceBindings22BoundUniformBufferData10'
          'generation',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @id.SET
    def _setId(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64
      QVkShaderResourceBindings::BoundUniformBufferData::id'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('id', value, int)
      #  writes the data member quint64
      #      QVkShaderResourceBindings::BoundUniformBufferData::id
      self.uglySide.call(
          'ritual_set_25QVkShaderResourceBindings22BoundUniformBufferData2i'
          'd',
          value,
      )

    @generation.SET
    def _setGeneration(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QVkShaderResourceBindings::BoundUniformBufferData::generation'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('generation', value, int)
      #  writes the data member uint
      #      QVkShaderResourceBindings::BoundUniformBufferData::generation
      self.uglySide.call(
          'ritual_set_25QVkShaderResourceBindings22BoundUniformBufferData10'
          'generation',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> BoundUniformBufferData:
      """
      Gives a new QVkShaderResourceBindings::BoundUniformBufferData made by
      Qt's copy constructor: a C++
      QVkShaderResourceBindings::BoundUniformBufferData of its own, which
      Python owns, holding what this one holds.
      """
      return QVkShaderResourceBindings.BoundUniformBufferData(self)

    def __deepcopy__(self, memo: dict) -> BoundUniformBufferData:
      """As '__copy__': C++ copies a QVkShaderResourceBindings::BoundUniformBufferData whole."""
      return QVkShaderResourceBindings.BoundUniformBufferData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QVkShaderResourceBindings::BoundUniformBufferData::
      BoundUniformBufferData()', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qvkshaderresourcebindings-bounduniformbufferdata.html
      """
      #  QVkShaderResourceBindings::BoundUniformBufferData::
      #      BoundUniformBufferData()
      self._noteCreation(
          QVkShaderResourceBindings.BoundUniformBufferData,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN25QVkShaderResourceBindings22BoundUniformBufferData'
              'C1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QVkShaderResourceBindings.BoundUniformBufferData,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QVkShaderResourceBindings::BoundUniformBufferData::
      BoundUniformBufferData(const
      QVkShaderResourceBindings::BoundUniformBufferData &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qvkshaderresourcebindings-bounduniformbufferdata.html

      Parameters
      ----------

      other : QVkShaderResourceBindings.BoundUniformBufferData
        Passed on as a value: Qt reads the C++
        QVkShaderResourceBindings::BoundUniformBufferData, which stays
        Python's own.
      """
      #  QVkShaderResourceBindings::BoundUniformBufferData::
      #      BoundUniformBufferData(const
      #      QVkShaderResourceBindings::BoundUniformBufferData &other)
      self._noteCreation(
          QVkShaderResourceBindings.BoundUniformBufferData,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN25QVkShaderResourceBindings22BoundUniformBufferData'
              'C1ERKS0_',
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QVkShaderResourceBindings'

  #  A C++ QVkShaderResourceBindings Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QVkShaderResourceBindings'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QVkShaderResourceBindings, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  poolIndex = Field()
  layout = Field()
  lastActiveFrameSlot = Field()
  generation = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @poolIndex.GET
  def _getPoolIndex(self) -> int:
    """
    Reads Qt's data member 'int QVkShaderResourceBindings::poolIndex'.
    """
    #  reads the data member int QVkShaderResourceBindings::poolIndex
    return self.uglySide.call(
        'ritual_get_25QVkShaderResourceBindings9poolIndex',
    )

  @layout.GET
  def _getLayout(self) -> Optional[int]:
    """
    Reads Qt's data member 'VkDescriptorSetLayout
    QVkShaderResourceBindings::layout'.
    """
    #  reads the data member VkDescriptorSetLayout
    #      QVkShaderResourceBindings::layout
    return self.uglySide.call(
        'ritual_get_25QVkShaderResourceBindings6layout',
    )

  @lastActiveFrameSlot.GET
  def _getLastActiveFrameSlot(self) -> int:
    """
    Reads Qt's data member 'int
    QVkShaderResourceBindings::lastActiveFrameSlot'.
    """
    #  reads the data member int
    #      QVkShaderResourceBindings::lastActiveFrameSlot
    return self.uglySide.call(
        'ritual_get_25QVkShaderResourceBindings19lastActiveFrameSlot',
    )

  @generation.GET
  def _getGeneration(self) -> int:
    """
    Reads Qt's data member 'uint QVkShaderResourceBindings::generation'.
    """
    #  reads the data member uint QVkShaderResourceBindings::generation
    return self.uglySide.call(
        'ritual_get_25QVkShaderResourceBindings10generation',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @poolIndex.SET
  def _setPoolIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QVkShaderResourceBindings::poolIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('poolIndex', value, int)
    #  writes the data member int QVkShaderResourceBindings::poolIndex
    self.uglySide.call(
        'ritual_set_25QVkShaderResourceBindings9poolIndex', value,
    )

  @lastActiveFrameSlot.SET
  def _setLastActiveFrameSlot(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QVkShaderResourceBindings::lastActiveFrameSlot'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lastActiveFrameSlot', value, int)
    #  writes the data member int
    #      QVkShaderResourceBindings::lastActiveFrameSlot
    self.uglySide.call(
        'ritual_set_25QVkShaderResourceBindings19lastActiveFrameSlot', value,
    )

  @generation.SET
  def _setGeneration(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QVkShaderResourceBindings::generation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('generation', value, int)
    #  writes the data member uint QVkShaderResourceBindings::generation
    self.uglySide.call(
        'ritual_set_25QVkShaderResourceBindings10generation', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's
    'QVkShaderResourceBindings::QVkShaderResourceBindings(QRhiImplementation
    *rhi)': leans on 'QVkShaderResourceBindings::create()', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QVkShaderResourceBindings.__init__' has no cute function yet. "
        "Qt's "
        "'QVkShaderResourceBindings::QVkShaderResourceBindings(QRhiImplement"
        "ation *rhi)': leans on 'QVkShaderResourceBindings::create()', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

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

  def destroy(self) -> None:
    """
    Calls Qt's 'void QVkShaderResourceBindings::destroy()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvkshaderresourcebindings.html#destroy
    """
    #  void QVkShaderResourceBindings::destroy()
    ritual = 'ritual_ZN25QVkShaderResourceBindings7destroyEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN25QVkShaderResourceBindings7destroyEv'
    self.uglySide.call(ritual)

  def create(self) -> bool:
    """
    Calls Qt's 'bool QVkShaderResourceBindings::create()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvkshaderresourcebindings.html#create
    """
    #  bool QVkShaderResourceBindings::create()
    return self.uglySide.call(
        'ritual_ZN25QVkShaderResourceBindings6createEv',
    )

  @overload(QRhiShaderResourceBindings.UpdateFlags)
  def updateResources(
      self,
      flags: QRhiShaderResourceBindings.UpdateFlags,
  ) -> None:
    """
    Calls Qt's 'void QVkShaderResourceBindings::updateResources(UpdateFlags
    flags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvkshaderresourcebindings.html#updateResources

    Parameters
    ----------

    flags : QRhiShaderResourceBindings.UpdateFlags
      Passed on as its number.
    """
    #  void QVkShaderResourceBindings::updateResources(UpdateFlags flags)
    ritual = (
        'ritual_ZN25QVkShaderResourceBindings15updateResourcesE6QFlagsIN26Q'
        'RhiShaderResourceBindings10UpdateFlagEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN25QVkShaderResourceBindings15updateResourcesE6QFlag'
          'sIN26QRhiShaderResourceBindings10UpdateFlagEE')
    self.uglySide.call(ritual, flags.value)
