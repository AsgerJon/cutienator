"""
QMetalShaderResourceBindings binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qrhimetal_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QMetalShaderResourceBindings to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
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

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QMetalShaderResourceBindings(QRhiShaderResourceBindings):
  """
  The cute side of Qt's QMetalShaderResourceBindings: a plain Python object
  standing in front of one C++ QMetalShaderResourceBindings.

  It is built on the cute 'QRhiShaderResourceBindings', as Qt's
  QMetalShaderResourceBindings is built on Qt's QRhiShaderResourceBindings,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's QMetalShaderResourceBindings that has a ritual and
  that Python can call so far, 3 names in all: 'destroy', 'create',
  'updateResources'. None can be made from Python: one comes out of a
  function of another class that gives one back. The data members of Qt's
  QMetalShaderResourceBindings that Python can read are attributes, 4 in all:
  'maxBinding', 'lastUsedGraphicsPipeline', 'lastUsedComputePipeline',
  'generation'; see the section 'NAMESPACE'.

  What has no ritual
  ------------------

  2 of the 5 functions Qt declares: 2 cannot be called and cannot be called
  through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ QMetalShaderResourceBindings is created at the first use, not by
    'QMetalShaderResourceBindings(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QMetalShaderResourceBindings.
  - Each name of Qt's QMetalShaderResourceBindings that has no cute function
    yet, '__init__', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  #  The classes Qt writes inside QMetalShaderResourceBindings, each a class
  #  in here as in C++.

  class BoundResourceData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QMetalShaderResourceBindings::BoundResourceData: a
    plain Python object standing in front of one C++
    QMetalShaderResourceBindings::BoundResourceData.

    C++ hands a QMetalShaderResourceBindings::BoundResourceData around as a
    copy, so every C++ QMetalShaderResourceBindings::BoundResourceData behind
    a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QMetalShaderResourceBindings::BoundResourceData yet.
    It can be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QMetalShaderResourceBindings::BoundResourceData::~BoundResourceData(
      )': the destructor: Python removes its C++
      QMetalShaderResourceBindings::BoundResourceData by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ QMetalShaderResourceBindings::BoundResourceData is created at
      the first use, not by
      'QMetalShaderResourceBindings::BoundResourceData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QMetalShaderResourceBindings::BoundResourceData
      back gives a copy the ritual made for Python, in a new cute
      QMetalShaderResourceBindings::BoundResourceData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QMetalShaderResourceBindings::BoundResourceData'

    #  Qt's '~QMetalShaderResourceBindings::BoundResourceData()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QMetalShaderResourceBindings::BoundResourceData behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN28QMetalShaderResourceBindings17BoundResourceDataD1Ev')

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
      Gives a new QMetalShaderResourceBindings::BoundResourceData made by
      Qt's copy constructor: a C++
      QMetalShaderResourceBindings::BoundResourceData of its own, which
      Python owns, holding what this one holds.
      """
      return QMetalShaderResourceBindings.BoundResourceData(self)

    def __deepcopy__(self, memo: dict) -> BoundResourceData:
      """As '__copy__': C++ copies a QMetalShaderResourceBindings::BoundResourceData whole."""
      return QMetalShaderResourceBindings.BoundResourceData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QMetalShaderResourceBindings::BoundResourceData::BoundResourceData()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qmetalshaderresourcebindings-boundresourcedata.html
      """
      #  QMetalShaderResourceBindings::BoundResourceData::BoundResourceData()
      self._noteCreation(
          QMetalShaderResourceBindings.BoundResourceData,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN28QMetalShaderResourceBindings17BoundResourceDataC1'
              'Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QMetalShaderResourceBindings.BoundResourceData,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QMetalShaderResourceBindings::BoundResourceData::BoundResourceData(
      const QMetalShaderResourceBindings::BoundResourceData &other)', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qmetalshaderresourcebindings-boundresourcedata.html

      Parameters
      ----------

      other : QMetalShaderResourceBindings.BoundResourceData
        Passed on as a value: Qt reads the C++
        QMetalShaderResourceBindings::BoundResourceData, which stays Python's
        own.
      """
      #  QMetalShaderResourceBindings::BoundResourceData::
      #      BoundResourceData(const
      #      QMetalShaderResourceBindings::BoundResourceData &other)
      self._noteCreation(
          QMetalShaderResourceBindings.BoundResourceData,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN28QMetalShaderResourceBindings17BoundResourceDataC1'
              'ERKS0_',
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
    The cute side of Qt's
    QMetalShaderResourceBindings::BoundSampledTextureData: a plain Python
    object standing in front of one C++
    QMetalShaderResourceBindings::BoundSampledTextureData.

    C++ hands a QMetalShaderResourceBindings::BoundSampledTextureData around
    as a copy, so every C++
    QMetalShaderResourceBindings::BoundSampledTextureData behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QMetalShaderResourceBindings::BoundSampledTextureData
    yet. It can be made from Python, in 2 ways; see '__init__'. The data
    members of Qt's QMetalShaderResourceBindings::BoundSampledTextureData
    that Python can read are attributes, 1 in all: 'count'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QMetalShaderResourceBindings::BoundSampledTextureData::
      ~BoundSampledTextureData()': the destructor: Python removes its C++
      QMetalShaderResourceBindings::BoundSampledTextureData by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QMetalShaderResourceBindings::BoundSampledTextureData is
      created at the first use, not by
      'QMetalShaderResourceBindings::BoundSampledTextureData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a
      QMetalShaderResourceBindings::BoundSampledTextureData back gives a copy
      the ritual made for Python, in a new cute
      QMetalShaderResourceBindings::BoundSampledTextureData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QMetalShaderResourceBindings::BoundSampledTextureData'

    #  Qt's '~QMetalShaderResourceBindings::BoundSampledTextureData()'.
    #  Naming it makes this a value class: Python owns every C++
    #  QMetalShaderResourceBindings::BoundSampledTextureData behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN28QMetalShaderResourceBindings23BoundSampledTextureDataD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QMetalShaderResourceBindings::BoundSampledTextureData, each read and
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
      QMetalShaderResourceBindings::BoundSampledTextureData::count'.
      """
      #  reads the data member int
      #      QMetalShaderResourceBindings::BoundSampledTextureData::count
      return self.uglySide.call(
          'ritual_get_28QMetalShaderResourceBindings23BoundSampledTextureDa'
          'ta5count',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @count.SET
    def _setCount(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QMetalShaderResourceBindings::BoundSampledTextureData::count'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('count', value, int)
      #  writes the data member int
      #      QMetalShaderResourceBindings::BoundSampledTextureData::count
      self.uglySide.call(
          'ritual_set_28QMetalShaderResourceBindings23BoundSampledTextureDa'
          'ta5count',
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
      Gives a new QMetalShaderResourceBindings::BoundSampledTextureData made
      by Qt's copy constructor: a C++
      QMetalShaderResourceBindings::BoundSampledTextureData of its own, which
      Python owns, holding what this one holds.
      """
      return QMetalShaderResourceBindings.BoundSampledTextureData(self)

    def __deepcopy__(self, memo: dict) -> BoundSampledTextureData:
      """As '__copy__': C++ copies a QMetalShaderResourceBindings::BoundSampledTextureData whole."""
      return QMetalShaderResourceBindings.BoundSampledTextureData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QMetalShaderResourceBindings::BoundSampledTextureData::
      BoundSampledTextureData()', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qmetalshaderresourcebindings-boundsampledtexturedata.html
      """
      #  QMetalShaderResourceBindings::BoundSampledTextureData::
      #      BoundSampledTextureData()
      self._noteCreation(
          QMetalShaderResourceBindings.BoundSampledTextureData,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN28QMetalShaderResourceBindings23BoundSampledTexture'
              'DataC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QMetalShaderResourceBindings.BoundSampledTextureData,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QMetalShaderResourceBindings::BoundSampledTextureData::
      BoundSampledTextureData(const
      QMetalShaderResourceBindings::BoundSampledTextureData &other)', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qmetalshaderresourcebindings-boundsampledtexturedata.html

      Parameters
      ----------

      other : QMetalShaderResourceBindings.BoundSampledTextureData
        Passed on as a value: Qt reads the C++
        QMetalShaderResourceBindings::BoundSampledTextureData, which stays
        Python's own.
      """
      #  QMetalShaderResourceBindings::BoundSampledTextureData::
      #      BoundSampledTextureData(const
      #      QMetalShaderResourceBindings::BoundSampledTextureData &other)
      self._noteCreation(
          QMetalShaderResourceBindings.BoundSampledTextureData,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN28QMetalShaderResourceBindings23BoundSampledTexture'
              'DataC1ERKS0_',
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
    The cute side of Qt's
    QMetalShaderResourceBindings::BoundStorageBufferData: a plain Python
    object standing in front of one C++
    QMetalShaderResourceBindings::BoundStorageBufferData.

    C++ hands a QMetalShaderResourceBindings::BoundStorageBufferData around
    as a copy, so every C++
    QMetalShaderResourceBindings::BoundStorageBufferData behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QMetalShaderResourceBindings::BoundStorageBufferData
    yet. It can be made from Python, in 2 ways; see '__init__'. The data
    members of Qt's QMetalShaderResourceBindings::BoundStorageBufferData that
    Python can read are attributes, 2 in all: 'id', 'generation'; see the
    section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QMetalShaderResourceBindings::BoundStorageBufferData::
      ~BoundStorageBufferData()': the destructor: Python removes its C++
      QMetalShaderResourceBindings::BoundStorageBufferData by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QMetalShaderResourceBindings::BoundStorageBufferData is created
      at the first use, not by
      'QMetalShaderResourceBindings::BoundStorageBufferData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a
      QMetalShaderResourceBindings::BoundStorageBufferData back gives a copy
      the ritual made for Python, in a new cute
      QMetalShaderResourceBindings::BoundStorageBufferData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QMetalShaderResourceBindings::BoundStorageBufferData'

    #  Qt's '~QMetalShaderResourceBindings::BoundStorageBufferData()'. Naming
    #  it makes this a value class: Python owns every C++
    #  QMetalShaderResourceBindings::BoundStorageBufferData behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN28QMetalShaderResourceBindings22BoundStorageBufferDataD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QMetalShaderResourceBindings::BoundStorageBufferData, each read and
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
      QMetalShaderResourceBindings::BoundStorageBufferData::id'.
      """
      #  reads the data member quint64
      #      QMetalShaderResourceBindings::BoundStorageBufferData::id
      return self.uglySide.call(
          'ritual_get_28QMetalShaderResourceBindings22BoundStorageBufferDat'
          'a2id',
      )

    @generation.GET
    def _getGeneration(self) -> int:
      """
      Reads Qt's data member 'uint
      QMetalShaderResourceBindings::BoundStorageBufferData::generation'.
      """
      #  reads the data member uint
      #      QMetalShaderResourceBindings::BoundStorageBufferData::generation
      return self.uglySide.call(
          'ritual_get_28QMetalShaderResourceBindings22BoundStorageBufferDat'
          'a10generation',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @id.SET
    def _setId(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64
      QMetalShaderResourceBindings::BoundStorageBufferData::id'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('id', value, int)
      #  writes the data member quint64
      #      QMetalShaderResourceBindings::BoundStorageBufferData::id
      self.uglySide.call(
          'ritual_set_28QMetalShaderResourceBindings22BoundStorageBufferDat'
          'a2id',
          value,
      )

    @generation.SET
    def _setGeneration(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QMetalShaderResourceBindings::BoundStorageBufferData::generation'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('generation', value, int)
      #  writes the data member uint
      #      QMetalShaderResourceBindings::BoundStorageBufferData::generation
      self.uglySide.call(
          'ritual_set_28QMetalShaderResourceBindings22BoundStorageBufferDat'
          'a10generation',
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
      Gives a new QMetalShaderResourceBindings::BoundStorageBufferData made
      by Qt's copy constructor: a C++
      QMetalShaderResourceBindings::BoundStorageBufferData of its own, which
      Python owns, holding what this one holds.
      """
      return QMetalShaderResourceBindings.BoundStorageBufferData(self)

    def __deepcopy__(self, memo: dict) -> BoundStorageBufferData:
      """As '__copy__': C++ copies a QMetalShaderResourceBindings::BoundStorageBufferData whole."""
      return QMetalShaderResourceBindings.BoundStorageBufferData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QMetalShaderResourceBindings::BoundStorageBufferData::
      BoundStorageBufferData()', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qmetalshaderresourcebindings-boundstoragebufferdata.html
      """
      #  QMetalShaderResourceBindings::BoundStorageBufferData::
      #      BoundStorageBufferData()
      self._noteCreation(
          QMetalShaderResourceBindings.BoundStorageBufferData,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN28QMetalShaderResourceBindings22BoundStorageBufferD'
              'ataC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QMetalShaderResourceBindings.BoundStorageBufferData,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QMetalShaderResourceBindings::BoundStorageBufferData::
      BoundStorageBufferData(const
      QMetalShaderResourceBindings::BoundStorageBufferData &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qmetalshaderresourcebindings-boundstoragebufferdata.html

      Parameters
      ----------

      other : QMetalShaderResourceBindings.BoundStorageBufferData
        Passed on as a value: Qt reads the C++
        QMetalShaderResourceBindings::BoundStorageBufferData, which stays
        Python's own.
      """
      #  QMetalShaderResourceBindings::BoundStorageBufferData::
      #      BoundStorageBufferData(const
      #      QMetalShaderResourceBindings::BoundStorageBufferData &other)
      self._noteCreation(
          QMetalShaderResourceBindings.BoundStorageBufferData,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN28QMetalShaderResourceBindings22BoundStorageBufferD'
              'ataC1ERKS0_',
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
    The cute side of Qt's
    QMetalShaderResourceBindings::BoundStorageImageData: a plain Python
    object standing in front of one C++
    QMetalShaderResourceBindings::BoundStorageImageData.

    C++ hands a QMetalShaderResourceBindings::BoundStorageImageData around as
    a copy, so every C++ QMetalShaderResourceBindings::BoundStorageImageData
    behind a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QMetalShaderResourceBindings::BoundStorageImageData
    yet. It can be made from Python, in 2 ways; see '__init__'. The data
    members of Qt's QMetalShaderResourceBindings::BoundStorageImageData that
    Python can read are attributes, 2 in all: 'id', 'generation'; see the
    section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QMetalShaderResourceBindings::BoundStorageImageData::
      ~BoundStorageImageData()': the destructor: Python removes its C++
      QMetalShaderResourceBindings::BoundStorageImageData by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QMetalShaderResourceBindings::BoundStorageImageData is created
      at the first use, not by
      'QMetalShaderResourceBindings::BoundStorageImageData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QMetalShaderResourceBindings::BoundStorageImageData
      back gives a copy the ritual made for Python, in a new cute
      QMetalShaderResourceBindings::BoundStorageImageData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QMetalShaderResourceBindings::BoundStorageImageData'

    #  Qt's '~QMetalShaderResourceBindings::BoundStorageImageData()'. Naming
    #  it makes this a value class: Python owns every C++
    #  QMetalShaderResourceBindings::BoundStorageImageData behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN28QMetalShaderResourceBindings21BoundStorageImageDataD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QMetalShaderResourceBindings::BoundStorageImageData, each read and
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
      QMetalShaderResourceBindings::BoundStorageImageData::id'.
      """
      #  reads the data member quint64
      #      QMetalShaderResourceBindings::BoundStorageImageData::id
      return self.uglySide.call(
          'ritual_get_28QMetalShaderResourceBindings21BoundStorageImageData'
          '2id',
      )

    @generation.GET
    def _getGeneration(self) -> int:
      """
      Reads Qt's data member 'uint
      QMetalShaderResourceBindings::BoundStorageImageData::generation'.
      """
      #  reads the data member uint
      #      QMetalShaderResourceBindings::BoundStorageImageData::generation
      return self.uglySide.call(
          'ritual_get_28QMetalShaderResourceBindings21BoundStorageImageData'
          '10generation',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @id.SET
    def _setId(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64
      QMetalShaderResourceBindings::BoundStorageImageData::id'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('id', value, int)
      #  writes the data member quint64
      #      QMetalShaderResourceBindings::BoundStorageImageData::id
      self.uglySide.call(
          'ritual_set_28QMetalShaderResourceBindings21BoundStorageImageData'
          '2id',
          value,
      )

    @generation.SET
    def _setGeneration(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QMetalShaderResourceBindings::BoundStorageImageData::generation'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('generation', value, int)
      #  writes the data member uint
      #      QMetalShaderResourceBindings::BoundStorageImageData::generation
      self.uglySide.call(
          'ritual_set_28QMetalShaderResourceBindings21BoundStorageImageData'
          '10generation',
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
      Gives a new QMetalShaderResourceBindings::BoundStorageImageData made by
      Qt's copy constructor: a C++
      QMetalShaderResourceBindings::BoundStorageImageData of its own, which
      Python owns, holding what this one holds.
      """
      return QMetalShaderResourceBindings.BoundStorageImageData(self)

    def __deepcopy__(self, memo: dict) -> BoundStorageImageData:
      """As '__copy__': C++ copies a QMetalShaderResourceBindings::BoundStorageImageData whole."""
      return QMetalShaderResourceBindings.BoundStorageImageData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QMetalShaderResourceBindings::BoundStorageImageData::
      BoundStorageImageData()', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qmetalshaderresourcebindings-boundstorageimagedata.html
      """
      #  QMetalShaderResourceBindings::BoundStorageImageData::
      #      BoundStorageImageData()
      self._noteCreation(
          QMetalShaderResourceBindings.BoundStorageImageData,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN28QMetalShaderResourceBindings21BoundStorageImageDa'
              'taC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QMetalShaderResourceBindings.BoundStorageImageData,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QMetalShaderResourceBindings::BoundStorageImageData::
      BoundStorageImageData(const
      QMetalShaderResourceBindings::BoundStorageImageData &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qmetalshaderresourcebindings-boundstorageimagedata.html

      Parameters
      ----------

      other : QMetalShaderResourceBindings.BoundStorageImageData
        Passed on as a value: Qt reads the C++
        QMetalShaderResourceBindings::BoundStorageImageData, which stays
        Python's own.
      """
      #  QMetalShaderResourceBindings::BoundStorageImageData::
      #      BoundStorageImageData(const
      #      QMetalShaderResourceBindings::BoundStorageImageData &other)
      self._noteCreation(
          QMetalShaderResourceBindings.BoundStorageImageData,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN28QMetalShaderResourceBindings21BoundStorageImageDa'
              'taC1ERKS0_',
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
    The cute side of Qt's
    QMetalShaderResourceBindings::BoundUniformBufferData: a plain Python
    object standing in front of one C++
    QMetalShaderResourceBindings::BoundUniformBufferData.

    C++ hands a QMetalShaderResourceBindings::BoundUniformBufferData around
    as a copy, so every C++
    QMetalShaderResourceBindings::BoundUniformBufferData behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QMetalShaderResourceBindings::BoundUniformBufferData
    yet. It can be made from Python, in 2 ways; see '__init__'. The data
    members of Qt's QMetalShaderResourceBindings::BoundUniformBufferData that
    Python can read are attributes, 2 in all: 'id', 'generation'; see the
    section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QMetalShaderResourceBindings::BoundUniformBufferData::
      ~BoundUniformBufferData()': the destructor: Python removes its C++
      QMetalShaderResourceBindings::BoundUniformBufferData by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QMetalShaderResourceBindings::BoundUniformBufferData is created
      at the first use, not by
      'QMetalShaderResourceBindings::BoundUniformBufferData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a
      QMetalShaderResourceBindings::BoundUniformBufferData back gives a copy
      the ritual made for Python, in a new cute
      QMetalShaderResourceBindings::BoundUniformBufferData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QMetalShaderResourceBindings::BoundUniformBufferData'

    #  Qt's '~QMetalShaderResourceBindings::BoundUniformBufferData()'. Naming
    #  it makes this a value class: Python owns every C++
    #  QMetalShaderResourceBindings::BoundUniformBufferData behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN28QMetalShaderResourceBindings22BoundUniformBufferDataD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QMetalShaderResourceBindings::BoundUniformBufferData, each read and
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
      QMetalShaderResourceBindings::BoundUniformBufferData::id'.
      """
      #  reads the data member quint64
      #      QMetalShaderResourceBindings::BoundUniformBufferData::id
      return self.uglySide.call(
          'ritual_get_28QMetalShaderResourceBindings22BoundUniformBufferDat'
          'a2id',
      )

    @generation.GET
    def _getGeneration(self) -> int:
      """
      Reads Qt's data member 'uint
      QMetalShaderResourceBindings::BoundUniformBufferData::generation'.
      """
      #  reads the data member uint
      #      QMetalShaderResourceBindings::BoundUniformBufferData::generation
      return self.uglySide.call(
          'ritual_get_28QMetalShaderResourceBindings22BoundUniformBufferDat'
          'a10generation',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @id.SET
    def _setId(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64
      QMetalShaderResourceBindings::BoundUniformBufferData::id'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('id', value, int)
      #  writes the data member quint64
      #      QMetalShaderResourceBindings::BoundUniformBufferData::id
      self.uglySide.call(
          'ritual_set_28QMetalShaderResourceBindings22BoundUniformBufferDat'
          'a2id',
          value,
      )

    @generation.SET
    def _setGeneration(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QMetalShaderResourceBindings::BoundUniformBufferData::generation'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('generation', value, int)
      #  writes the data member uint
      #      QMetalShaderResourceBindings::BoundUniformBufferData::generation
      self.uglySide.call(
          'ritual_set_28QMetalShaderResourceBindings22BoundUniformBufferDat'
          'a10generation',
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
      Gives a new QMetalShaderResourceBindings::BoundUniformBufferData made
      by Qt's copy constructor: a C++
      QMetalShaderResourceBindings::BoundUniformBufferData of its own, which
      Python owns, holding what this one holds.
      """
      return QMetalShaderResourceBindings.BoundUniformBufferData(self)

    def __deepcopy__(self, memo: dict) -> BoundUniformBufferData:
      """As '__copy__': C++ copies a QMetalShaderResourceBindings::BoundUniformBufferData whole."""
      return QMetalShaderResourceBindings.BoundUniformBufferData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QMetalShaderResourceBindings::BoundUniformBufferData::
      BoundUniformBufferData()', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qmetalshaderresourcebindings-bounduniformbufferdata.html
      """
      #  QMetalShaderResourceBindings::BoundUniformBufferData::
      #      BoundUniformBufferData()
      self._noteCreation(
          QMetalShaderResourceBindings.BoundUniformBufferData,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN28QMetalShaderResourceBindings22BoundUniformBufferD'
              'ataC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QMetalShaderResourceBindings.BoundUniformBufferData,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QMetalShaderResourceBindings::BoundUniformBufferData::
      BoundUniformBufferData(const
      QMetalShaderResourceBindings::BoundUniformBufferData &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qmetalshaderresourcebindings-bounduniformbufferdata.html

      Parameters
      ----------

      other : QMetalShaderResourceBindings.BoundUniformBufferData
        Passed on as a value: Qt reads the C++
        QMetalShaderResourceBindings::BoundUniformBufferData, which stays
        Python's own.
      """
      #  QMetalShaderResourceBindings::BoundUniformBufferData::
      #      BoundUniformBufferData(const
      #      QMetalShaderResourceBindings::BoundUniformBufferData &other)
      self._noteCreation(
          QMetalShaderResourceBindings.BoundUniformBufferData,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN28QMetalShaderResourceBindings22BoundUniformBufferD'
              'ataC1ERKS0_',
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
  __qt_class__ = 'QMetalShaderResourceBindings'

  #  A C++ QMetalShaderResourceBindings Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QMetalShaderResourceBindings'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QMetalShaderResourceBindings, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  maxBinding = Field()
  lastUsedGraphicsPipeline = Field()
  lastUsedComputePipeline = Field()
  generation = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @maxBinding.GET
  def _getMaxBinding(self) -> int:
    """
    Reads Qt's data member 'int QMetalShaderResourceBindings::maxBinding'.
    """
    #  reads the data member int QMetalShaderResourceBindings::maxBinding
    return self.uglySide.call(
        'ritual_get_28QMetalShaderResourceBindings10maxBinding',
    )

  @lastUsedGraphicsPipeline.GET
  def _getLastUsedGraphicsPipeline(self) -> Optional[QMetalGraphicsPipeline]:
    """
    Reads Qt's data member 'QMetalGraphicsPipeline *
    QMetalShaderResourceBindings::lastUsedGraphicsPipeline'.
    """
    #  reads the data member QMetalGraphicsPipeline *
    #      QMetalShaderResourceBindings::lastUsedGraphicsPipeline
    address = self.uglySide.call(
        'ritual_get_28QMetalShaderResourceBindings24lastUsedGraphicsPipelin'
        'e',
    )
    from . import QMetalGraphicsPipeline
    return QMetalGraphicsPipeline._cuteAt(address)

  @lastUsedComputePipeline.GET
  def _getLastUsedComputePipeline(self) -> Optional[QMetalComputePipeline]:
    """
    Reads Qt's data member 'QMetalComputePipeline *
    QMetalShaderResourceBindings::lastUsedComputePipeline'.
    """
    #  reads the data member QMetalComputePipeline *
    #      QMetalShaderResourceBindings::lastUsedComputePipeline
    address = self.uglySide.call(
        'ritual_get_28QMetalShaderResourceBindings23lastUsedComputePipeline',
    )
    from . import QMetalComputePipeline
    return QMetalComputePipeline._cuteAt(address)

  @generation.GET
  def _getGeneration(self) -> int:
    """
    Reads Qt's data member 'uint QMetalShaderResourceBindings::generation'.
    """
    #  reads the data member uint QMetalShaderResourceBindings::generation
    return self.uglySide.call(
        'ritual_get_28QMetalShaderResourceBindings10generation',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @maxBinding.SET
  def _setMaxBinding(self, value: int) -> None:
    """
    Writes Qt's data member 'int QMetalShaderResourceBindings::maxBinding'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('maxBinding', value, int)
    #  writes the data member int QMetalShaderResourceBindings::maxBinding
    self.uglySide.call(
        'ritual_set_28QMetalShaderResourceBindings10maxBinding', value,
    )

  @lastUsedGraphicsPipeline.SET
  def _setLastUsedGraphicsPipeline(
      self,
      value: QMetalGraphicsPipeline,
  ) -> None:
    """
    Writes Qt's data member 'QMetalGraphicsPipeline *
    QMetalShaderResourceBindings::lastUsedGraphicsPipeline'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QMetalGraphicsPipeline
    if not isinstance(value, (QMetalGraphicsPipeline, NoneType)):
      raise TypeException(
          'lastUsedGraphicsPipeline', value, QMetalGraphicsPipeline, NoneType)
    #  writes the data member QMetalGraphicsPipeline *
    #      QMetalShaderResourceBindings::lastUsedGraphicsPipeline
    self.uglySide.call(
        'ritual_set_28QMetalShaderResourceBindings24lastUsedGraphicsPipelin'
        'e',
        self._addressOf(value),
    )

  @lastUsedComputePipeline.SET
  def _setLastUsedComputePipeline(
      self,
      value: QMetalComputePipeline,
  ) -> None:
    """
    Writes Qt's data member 'QMetalComputePipeline *
    QMetalShaderResourceBindings::lastUsedComputePipeline'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QMetalComputePipeline
    if not isinstance(value, (QMetalComputePipeline, NoneType)):
      raise TypeException(
          'lastUsedComputePipeline', value, QMetalComputePipeline, NoneType)
    #  writes the data member QMetalComputePipeline *
    #      QMetalShaderResourceBindings::lastUsedComputePipeline
    self.uglySide.call(
        'ritual_set_28QMetalShaderResourceBindings23lastUsedComputePipeline',
        self._addressOf(value),
    )

  @generation.SET
  def _setGeneration(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QMetalShaderResourceBindings::generation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('generation', value, int)
    #  writes the data member uint QMetalShaderResourceBindings::generation
    self.uglySide.call(
        'ritual_set_28QMetalShaderResourceBindings10generation', value,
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
    Qt's 'QMetalShaderResourceBindings::QMetalShaderResourceBindings(
    QRhiImplementation *rhi)': cannot be called and cannot be called through
    the meta-object and cannot be copied: no header file has its code, Qt's
    source does not mark it or its class for use from outside Qt or writes it
    'inline' or nowhere, and it is no signal, slot or invokable function
    giving back nothing, of a class built on QObject, and Qt's source has no
    code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QMetalShaderResourceBindings.__init__' has no cute function yet. "
        "Qt's "
        "'QMetalShaderResourceBindings::QMetalShaderResourceBindings(QRhiImp"
        "lementation *rhi)': cannot be called and cannot be called through "
        "the meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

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
    Calls Qt's 'void QMetalShaderResourceBindings::destroy()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetalshaderresourcebindings.html#destroy
    """
    #  void QMetalShaderResourceBindings::destroy()
    self.uglySide.call('ritual_ZN28QMetalShaderResourceBindings7destroyEv')

  def create(self) -> bool:
    """
    Calls Qt's 'bool QMetalShaderResourceBindings::create()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetalshaderresourcebindings.html#create
    """
    #  bool QMetalShaderResourceBindings::create()
    return self.uglySide.call(
        'ritual_ZN28QMetalShaderResourceBindings6createEv',
    )

  @overload(QRhiShaderResourceBindings.UpdateFlags)
  def updateResources(
      self,
      flags: QRhiShaderResourceBindings.UpdateFlags,
  ) -> None:
    """
    Calls Qt's 'void
    QMetalShaderResourceBindings::updateResources(UpdateFlags flags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetalshaderresourcebindings.html#updateResources

    Parameters
    ----------

    flags : QRhiShaderResourceBindings.UpdateFlags
      Passed on as its number.
    """
    #  void QMetalShaderResourceBindings::updateResources(UpdateFlags flags)
    self.uglySide.call(
        'ritual_ZN28QMetalShaderResourceBindings15updateResourcesE6QFlagsIN'
        '26QRhiShaderResourceBindings10UpdateFlagEE',
        flags.value,
    )
