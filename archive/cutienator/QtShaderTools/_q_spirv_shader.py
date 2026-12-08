"""
QSpirvShader binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtShaderTools/6.12.0/QtShaderTools/private/qspirvshader_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QSpirvShader to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, MetaCute, WAIT
from ..occult import Rituals
from ..QtGui import QShader

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray, QString
  from ..QtGui import QShaderDescription
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QString = WAIT['QString']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSpirvShader(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSpirvShader: a plain Python object standing in front
  of one C++ QSpirvShader.

  What exists
  -----------

  Every function of Qt's QSpirvShader that has a ritual and that Python can
  call so far, 8 names in all: 'setSpirvBinary', 'shaderDescription',
  'spirvBinary', 'remappedSpirvBinary', 'translateToGLSL', 'translateToHLSL',
  'translateToMSL', 'translationErrorMessage'. It can be made from Python, in
  1 way; see '__init__'. The data members of Qt's QSpirvShader that Python
  can read are attributes, 1 in all: 'd'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSpirvShader::~QSpirvShader()': the destructor: Python never
    removes a C++ QSpirvShader.
  - Qt's 'writes the data member QSpirvShaderPrivate * QSpirvShader::d': a
    data member of a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  2 of the 12 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QSpirvShader is created at the first use, not by
    'QSpirvShader(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSpirvShader.
  """

  #  The enums Qt writes inside QSpirvShader, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class GlslFlag(CuteFlags, scoped=True):
    """
    The flags enum 'QSpirvShader::GlslFlag' of Qt, with the 3 names Qt gives
    in it. Qt names the type of its combinations 'QSpirvShader::GlslFlags'.
    C++ keeps these names inside the enum, so the class that holds the enum
    does not have them.
    """

    GlslEs = 0x1
    FixClipSpace = 0x2
    EsFragDefaultFloatPrecisionMedium = 0x4

  GlslFlags = GlslFlag

  class MslFlag(CuteFlags, scoped=True):
    """
    The flags enum 'QSpirvShader::MslFlag' of Qt, with the 3 names Qt gives
    in it. Qt names the type of its combinations 'QSpirvShader::MslFlags'.
    C++ keeps these names inside the enum, so the class that holds the enum
    does not have them.
    """

    VertexAsCompute = 0x1
    WithUInt16Index = 0x2
    WithUInt32Index = 0x4

  MslFlags = MslFlag

  class RemapFlag(CuteFlags, scoped=True):
    """
    The flags enum 'QSpirvShader::RemapFlag' of Qt, with the 1 names Qt gives
    in it. Qt names the type of its combinations 'QSpirvShader::RemapFlags'.
    C++ keeps these names inside the enum, so the class that holds the enum
    does not have them.
    """

    StripOnly = 0x1

  RemapFlags = RemapFlag

  #  The classes Qt writes inside QSpirvShader, each a class in here as in
  #  C++.

  class MultiViewInfo(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSpirvShader::MultiViewInfo: a plain Python object
    standing in front of one C++ QSpirvShader::MultiViewInfo.

    C++ hands a QSpirvShader::MultiViewInfo around as a copy, so every C++
    QSpirvShader::MultiViewInfo behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QSpirvShader::MultiViewInfo yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QSpirvShader::MultiViewInfo that Python can read are attributes, 1 in
    all: 'viewCount'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSpirvShader::MultiViewInfo::~MultiViewInfo()': the destructor:
      Python removes its C++ QSpirvShader::MultiViewInfo by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QSpirvShader::MultiViewInfo is created at the first use, not by
      'QSpirvShader::MultiViewInfo(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSpirvShader::MultiViewInfo back gives a copy the
      ritual made for Python, in a new cute QSpirvShader::MultiViewInfo.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSpirvShader::MultiViewInfo'

    #  Qt's '~QSpirvShader::MultiViewInfo()'. Naming it makes this a value
    #  class: Python owns every C++ QSpirvShader::MultiViewInfo behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN12QSpirvShader13MultiViewInfoD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSpirvShader::MultiViewInfo, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    viewCount = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @viewCount.GET
    def _getViewCount(self) -> int:
      """
      Reads Qt's data member 'int QSpirvShader::MultiViewInfo::viewCount'.
      """
      #  reads the data member int QSpirvShader::MultiViewInfo::viewCount
      return self.uglySide.call(
          'ritual_get_12QSpirvShader13MultiViewInfo9viewCount',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @viewCount.SET
    def _setViewCount(self, value: int) -> None:
      """
      Writes Qt's data member 'int QSpirvShader::MultiViewInfo::viewCount'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('viewCount', value, int)
      #  writes the data member int QSpirvShader::MultiViewInfo::viewCount
      self.uglySide.call(
          'ritual_set_12QSpirvShader13MultiViewInfo9viewCount', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> MultiViewInfo:
      """
      Gives a new QSpirvShader::MultiViewInfo made by Qt's copy constructor:
      a C++ QSpirvShader::MultiViewInfo of its own, which Python owns,
      holding what this one holds.
      """
      return QSpirvShader.MultiViewInfo(self)

    def __deepcopy__(self, memo: dict) -> MultiViewInfo:
      """As '__copy__': C++ copies a QSpirvShader::MultiViewInfo whole."""
      return QSpirvShader.MultiViewInfo(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSpirvShader::MultiViewInfo::MultiViewInfo()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qspirvshader-multiviewinfo.html#MultiViewInfo
      """
      #  QSpirvShader::MultiViewInfo::MultiViewInfo()
      self._noteCreation(
          QSpirvShader.MultiViewInfo, lambda: Rituals.callFrom(
              'QtShaderTools', 'ritual_ZN12QSpirvShader13MultiViewInfoC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QSpirvShader.MultiViewInfo) -> None:
      """
      Notes what was given, for Qt's
      'QSpirvShader::MultiViewInfo::MultiViewInfo(const
      QSpirvShader::MultiViewInfo &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qspirvshader-multiviewinfo.html#MultiViewInfo

      Parameters
      ----------

      other : QSpirvShader.MultiViewInfo
        Passed on as a value: Qt reads the C++ QSpirvShader::MultiViewInfo,
        which stays Python's own.
      """
      #  QSpirvShader::MultiViewInfo::MultiViewInfo(const
      #      QSpirvShader::MultiViewInfo &other)
      self._noteCreation(
          QSpirvShader.MultiViewInfo, lambda: Rituals.callFrom(
              'QtShaderTools',
              'ritual_ZN12QSpirvShader13MultiViewInfoC1ERKS0_',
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

  class SeparateToCombinedImageSamplerMapping(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's
    QSpirvShader::SeparateToCombinedImageSamplerMapping: a plain Python
    object standing in front of one C++
    QSpirvShader::SeparateToCombinedImageSamplerMapping.

    C++ hands a QSpirvShader::SeparateToCombinedImageSamplerMapping around as
    a copy, so every C++ QSpirvShader::SeparateToCombinedImageSamplerMapping
    behind a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QSpirvShader::SeparateToCombinedImageSamplerMapping
    yet. It can be made from Python, in 2 ways; see '__init__'. The data
    members of Qt's QSpirvShader::SeparateToCombinedImageSamplerMapping that
    Python can read are attributes, 3 in all: 'textureName', 'samplerName',
    'combinedSamplerName'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSpirvShader::SeparateToCombinedImageSamplerMapping::
      ~SeparateToCombinedImageSamplerMapping()': the destructor: Python
      removes its C++ QSpirvShader::SeparateToCombinedImageSamplerMapping by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QSpirvShader::SeparateToCombinedImageSamplerMapping is created
      at the first use, not by
      'QSpirvShader::SeparateToCombinedImageSamplerMapping(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSpirvShader::SeparateToCombinedImageSamplerMapping
      back gives a copy the ritual made for Python, in a new cute
      QSpirvShader::SeparateToCombinedImageSamplerMapping.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSpirvShader::SeparateToCombinedImageSamplerMapping'

    #  Qt's '~QSpirvShader::SeparateToCombinedImageSamplerMapping()'. Naming
    #  it makes this a value class: Python owns every C++
    #  QSpirvShader::SeparateToCombinedImageSamplerMapping behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN12QSpirvShader37SeparateToCombinedImageSamplerMappingD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QSpirvShader::SeparateToCombinedImageSamplerMapping, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    textureName = Field()
    samplerName = Field()
    combinedSamplerName = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @textureName.GET
    def _getTextureName(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      QSpirvShader::SeparateToCombinedImageSamplerMapping::textureName' in
      place: what it gives stands for the member itself, and a change made
      through it changes this
      QSpirvShader::SeparateToCombinedImageSamplerMapping. It keeps this
      object alive while it is held.
      """
      #  reads the data member QByteArray
      #      QSpirvShader::SeparateToCombinedImageSamplerMapping::textureName
      address = self.uglySide.call(
          'ritual_get_12QSpirvShader37SeparateToCombinedImageSamplerMapping'
          '11textureName',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    @samplerName.GET
    def _getSamplerName(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      QSpirvShader::SeparateToCombinedImageSamplerMapping::samplerName' in
      place: what it gives stands for the member itself, and a change made
      through it changes this
      QSpirvShader::SeparateToCombinedImageSamplerMapping. It keeps this
      object alive while it is held.
      """
      #  reads the data member QByteArray
      #      QSpirvShader::SeparateToCombinedImageSamplerMapping::samplerName
      address = self.uglySide.call(
          'ritual_get_12QSpirvShader37SeparateToCombinedImageSamplerMapping'
          '11samplerName',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    @combinedSamplerName.GET
    def _getCombinedSamplerName(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      QSpirvShader::SeparateToCombinedImageSamplerMapping::combinedSamplerName'
      in place: what it gives stands for the member itself, and a change made
      through it changes this
      QSpirvShader::SeparateToCombinedImageSamplerMapping. It keeps this
      object alive while it is held.
      """
      #  reads the data member QByteArray
      #      QSpirvShader::SeparateToCombinedImageSamplerMapping::
      #      combinedSamplerName
      address = self.uglySide.call(
          'ritual_get_12QSpirvShader37SeparateToCombinedImageSamplerMapping'
          '19combinedSamplerName',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @textureName.SET
    def _setTextureName(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      QSpirvShader::SeparateToCombinedImageSamplerMapping::textureName'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('textureName', value, QByteArray)
      #  writes the data member QByteArray
      #      QSpirvShader::SeparateToCombinedImageSamplerMapping::textureName
      self.uglySide.call(
          'ritual_set_12QSpirvShader37SeparateToCombinedImageSamplerMapping'
          '11textureName',
          self._valueOf(value),
      )

    @samplerName.SET
    def _setSamplerName(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      QSpirvShader::SeparateToCombinedImageSamplerMapping::samplerName'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('samplerName', value, QByteArray)
      #  writes the data member QByteArray
      #      QSpirvShader::SeparateToCombinedImageSamplerMapping::samplerName
      self.uglySide.call(
          'ritual_set_12QSpirvShader37SeparateToCombinedImageSamplerMapping'
          '11samplerName',
          self._valueOf(value),
      )

    @combinedSamplerName.SET
    def _setCombinedSamplerName(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      QSpirvShader::SeparateToCombinedImageSamplerMapping::combinedSamplerName'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('combinedSamplerName', value, QByteArray)
      #  writes the data member QByteArray
      #      QSpirvShader::SeparateToCombinedImageSamplerMapping::
      #      combinedSamplerName
      self.uglySide.call(
          'ritual_set_12QSpirvShader37SeparateToCombinedImageSamplerMapping'
          '19combinedSamplerName',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> SeparateToCombinedImageSamplerMapping:
      """
      Gives a new QSpirvShader::SeparateToCombinedImageSamplerMapping made by
      Qt's copy constructor: a C++
      QSpirvShader::SeparateToCombinedImageSamplerMapping of its own, which
      Python owns, holding what this one holds.
      """
      return QSpirvShader.SeparateToCombinedImageSamplerMapping(self)

    def __deepcopy__(self, memo: dict) -> SeparateToCombinedImageSamplerMapping:
      """As '__copy__': C++ copies a QSpirvShader::SeparateToCombinedImageSamplerMapping whole."""
      return QSpirvShader.SeparateToCombinedImageSamplerMapping(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSpirvShader::SeparateToCombinedImageSamplerMapping::
      SeparateToCombinedImageSamplerMapping()', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qspirvshader-separatetocombinedimagesamplermapping.html
      """
      #  QSpirvShader::SeparateToCombinedImageSamplerMapping::
      #      SeparateToCombinedImageSamplerMapping()
      self._noteCreation(
          QSpirvShader.SeparateToCombinedImageSamplerMapping,
          lambda: Rituals.callFrom(
              'QtShaderTools',
              'ritual_ZN12QSpirvShader37SeparateToCombinedImageSamplerMappi'
              'ngC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QSpirvShader.SeparateToCombinedImageSamplerMapping,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QSpirvShader::SeparateToCombinedImageSamplerMapping::
      SeparateToCombinedImageSamplerMapping(const
      QSpirvShader::SeparateToCombinedImageSamplerMapping &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qspirvshader-separatetocombinedimagesamplermapping.html

      Parameters
      ----------

      other : QSpirvShader.SeparateToCombinedImageSamplerMapping
        Passed on as a value: Qt reads the C++
        QSpirvShader::SeparateToCombinedImageSamplerMapping, which stays
        Python's own.
      """
      #  QSpirvShader::SeparateToCombinedImageSamplerMapping::
      #      SeparateToCombinedImageSamplerMapping(const
      #      QSpirvShader::SeparateToCombinedImageSamplerMapping &other)
      self._noteCreation(
          QSpirvShader.SeparateToCombinedImageSamplerMapping,
          lambda: Rituals.callFrom(
              'QtShaderTools',
              'ritual_ZN12QSpirvShader37SeparateToCombinedImageSamplerMappi'
              'ngC1ERKS0_',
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

  class TessellationInfo(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSpirvShader::TessellationInfo: a plain Python
    object standing in front of one C++ QSpirvShader::TessellationInfo.

    C++ hands a QSpirvShader::TessellationInfo around as a copy, so every C++
    QSpirvShader::TessellationInfo behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QSpirvShader::TessellationInfo yet. It can be made
    from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSpirvShader::TessellationInfo::~TessellationInfo()': the
      destructor: Python removes its C++ QSpirvShader::TessellationInfo by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QSpirvShader::TessellationInfo is created at the first use, not
      by 'QSpirvShader::TessellationInfo(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSpirvShader::TessellationInfo back gives a copy
      the ritual made for Python, in a new cute
      QSpirvShader::TessellationInfo.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSpirvShader::TessellationInfo'

    #  Qt's '~QSpirvShader::TessellationInfo()'. Naming it makes this a value
    #  class: Python owns every C++ QSpirvShader::TessellationInfo behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN12QSpirvShader16TessellationInfoD1Ev'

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

    def __copy__(self) -> TessellationInfo:
      """
      Gives a new QSpirvShader::TessellationInfo made by Qt's copy
      constructor: a C++ QSpirvShader::TessellationInfo of its own, which
      Python owns, holding what this one holds.
      """
      return QSpirvShader.TessellationInfo(self)

    def __deepcopy__(self, memo: dict) -> TessellationInfo:
      """As '__copy__': C++ copies a QSpirvShader::TessellationInfo whole."""
      return QSpirvShader.TessellationInfo(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSpirvShader::TessellationInfo::TessellationInfo()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qspirvshader-tessellationinfo.html
      """
      #  QSpirvShader::TessellationInfo::TessellationInfo()
      self._noteCreation(
          QSpirvShader.TessellationInfo, lambda: Rituals.callFrom(
              'QtShaderTools',
              'ritual_ZN12QSpirvShader16TessellationInfoC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QSpirvShader.TessellationInfo) -> None:
      """
      Notes what was given, for Qt's
      'QSpirvShader::TessellationInfo::TessellationInfo(const
      QSpirvShader::TessellationInfo &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qspirvshader-tessellationinfo.html

      Parameters
      ----------

      other : QSpirvShader.TessellationInfo
        Passed on as a value: Qt reads the C++
        QSpirvShader::TessellationInfo, which stays Python's own.
      """
      #  QSpirvShader::TessellationInfo::TessellationInfo(const
      #      QSpirvShader::TessellationInfo &other)
      self._noteCreation(
          QSpirvShader.TessellationInfo, lambda: Rituals.callFrom(
              'QtShaderTools',
              'ritual_ZN12QSpirvShader16TessellationInfoC1ERKS0_',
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
  __qt_class__ = 'QSpirvShader'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSpirvShader, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  d = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.GET
  def _getD(self) -> Optional[int]:
    """
    Reads Qt's data member 'QSpirvShaderPrivate * QSpirvShader::d'.
    """
    #  reads the data member QSpirvShaderPrivate * QSpirvShader::d
    return self.uglySide.call('ritual_get_12QSpirvShader1d')

  def shaderDescription(self) -> QShaderDescription:
    """
    Calls Qt's 'QShaderDescription QSpirvShader::shaderDescription() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qspirvshader.html#shaderDescription

    Returns
    -------

    QShaderDescription
      A new cute QShaderDescription around the copy Qt gave back. Python owns
      it.
    """
    #  QShaderDescription QSpirvShader::shaderDescription() const
    address = self.uglySide.call(
        'ritual_ZNK12QSpirvShader17shaderDescriptionEv',
    )
    from ..QtGui import QShaderDescription
    return QShaderDescription._cuteOwning(address)

  def spirvBinary(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QSpirvShader::spirvBinary() const'.

    Qt's own words: https://doc.qt.io/qt-6/qspirvshader.html#spirvBinary

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QSpirvShader::spirvBinary() const
    address = self.uglySide.call('ritual_ZNK12QSpirvShader11spirvBinaryEv')
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @overload()
  @overload(RemapFlags)
  @overload(RemapFlags, QString)
  @overload(RemapFlags, NoneType)
  def remappedSpirvBinary(
      self,
      flags: RemapFlags = RemapFlags(),
      errorMessage: Optional[QString] = None,
  ) -> QByteArray:
    """
    Calls Qt's 'QByteArray QSpirvShader::remappedSpirvBinary(RemapFlags
    flags, QString *errorMessage) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qspirvshader.html#remappedSpirvBinary

    Parameters
    ----------

    flags : RemapFlags
      Passed on as its number. May be left out, as in Qt: it is then
      RemapFlags().

    errorMessage : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QSpirvShader::remappedSpirvBinary(RemapFlags flags, QString
    #      *errorMessage) const
    address = self.uglySide.call(
        'ritual_ZNK12QSpirvShader19remappedSpirvBinaryE6QFlagsINS_9RemapFla'
        'gEEP7QString',
        flags.value, self._addressOf(errorMessage),
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @overload(int, GlslFlags, QShader.Stage, MultiViewInfo, int)
  @overload(int, GlslFlags, QShader.Stage, MultiViewInfo, NoneType)
  def translateToGLSL(
      self,
      version: int,
      flags: GlslFlags,
      stage: QShader.Stage,
      multiViewInfo: MultiViewInfo,
      separateToCombinedImageSamplerMappings: Optional[int],
  ) -> QByteArray:
    """
    Calls Qt's 'QByteArray QSpirvShader::translateToGLSL(int version,
    GlslFlags flags, QShader::Stage stage, const MultiViewInfo
    &multiViewInfo, QVector<SeparateToCombinedImageSamplerMapping>
    *separateToCombinedImageSamplerMappings) const'.

    Qt's own words: https://doc.qt.io/qt-6/qspirvshader.html#translateToGLSL

    Parameters
    ----------

    version : int
      Passed on as it is.

    flags : GlslFlags
      Passed on as its number.

    stage : QShader.Stage
      Passed on as its number.

    multiViewInfo : MultiViewInfo
      Passed on as a value: Qt reads the C++ QSpirvShader::MultiViewInfo,
      which stays Python's own.

    separateToCombinedImageSamplerMappings : Optional[int]
      The address of a
      'QVector<QSpirvShader::SeparateToCombinedImageSamplerMapping>', which
      no cute class stands for, as a number: an int, passed on as it is. None
      is passed on as no address.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QSpirvShader::translateToGLSL(int version, GlslFlags flags,
    #      QShader::Stage stage, const MultiViewInfo &multiViewInfo,
    #      QVector<SeparateToCombinedImageSamplerMapping>
    #      *separateToCombinedImageSamplerMappings) const
    address = self.uglySide.call(
        'ritual_ZNK12QSpirvShader15translateToGLSLEi6QFlagsINS_8GlslFlagEEN'
        '7QShader5StageERKNS_13MultiViewInfoEP5QListINS_37SeparateToCombine'
        'dImageSamplerMappingEE',
        version, flags.value, stage.value, self._valueOf(multiViewInfo),
        separateToCombinedImageSamplerMappings,
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @overload(int, int)
  @overload(int, NoneType)
  def translateToHLSL(
      self,
      version: int,
      nativeBindings: Optional[int],
  ) -> QByteArray:
    """
    Calls Qt's 'QByteArray QSpirvShader::translateToHLSL(int version,
    QShader::NativeResourceBindingMap *nativeBindings) const'.

    Qt's own words: https://doc.qt.io/qt-6/qspirvshader.html#translateToHLSL

    Parameters
    ----------

    version : int
      Passed on as it is.

    nativeBindings : Optional[int]
      The address of a 'QShader::NativeResourceBindingMap', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QSpirvShader::translateToHLSL(int version,
    #      QShader::NativeResourceBindingMap *nativeBindings) const
    address = self.uglySide.call(
        'ritual_ZNK12QSpirvShader15translateToHLSLEiP4QMapIiSt4pairIiiEE',
        version, nativeBindings,
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @overload(
      int, MslFlags, QShader.Stage, int, QShader.NativeShaderInfo,
      MultiViewInfo, TessellationInfo,
  )
  @overload(
      int, MslFlags, QShader.Stage, int, NoneType, MultiViewInfo,
      TessellationInfo,
  )
  @overload(
      int, MslFlags, QShader.Stage, NoneType, QShader.NativeShaderInfo,
      MultiViewInfo, TessellationInfo,
  )
  @overload(
      int, MslFlags, QShader.Stage, NoneType, NoneType, MultiViewInfo,
      TessellationInfo,
  )
  def translateToMSL(
      self,
      version: int,
      flags: MslFlags,
      stage: QShader.Stage,
      nativeBindings: Optional[int],
      shaderInfo: Optional[QShader.NativeShaderInfo],
      multiViewInfo: MultiViewInfo,
      tessInfo: TessellationInfo,
  ) -> QByteArray:
    """
    Calls Qt's 'QByteArray QSpirvShader::translateToMSL(int version, MslFlags
    flags, QShader::Stage stage, QShader::NativeResourceBindingMap
    *nativeBindings, QShader::NativeShaderInfo *shaderInfo, const
    MultiViewInfo &multiViewInfo, const TessellationInfo &tessInfo) const'.

    Qt's own words: https://doc.qt.io/qt-6/qspirvshader.html#translateToMSL

    Parameters
    ----------

    version : int
      Passed on as it is.

    flags : MslFlags
      Passed on as its number.

    stage : QShader.Stage
      Passed on as its number.

    nativeBindings : Optional[int]
      The address of a 'QShader::NativeResourceBindingMap', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    shaderInfo : Optional[QShader.NativeShaderInfo]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    multiViewInfo : MultiViewInfo
      Passed on as a value: Qt reads the C++ QSpirvShader::MultiViewInfo,
      which stays Python's own.

    tessInfo : TessellationInfo
      Passed on as a value: Qt reads the C++ QSpirvShader::TessellationInfo,
      which stays Python's own.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QSpirvShader::translateToMSL(int version, MslFlags flags,
    #      QShader::Stage stage, QShader::NativeResourceBindingMap
    #      *nativeBindings, QShader::NativeShaderInfo *shaderInfo, const
    #      MultiViewInfo &multiViewInfo, const TessellationInfo &tessInfo)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK12QSpirvShader14translateToMSLEi6QFlagsINS_7MslFlagEEN7Q'
        'Shader5StageEP4QMapIiSt4pairIiiEEPNS3_16NativeShaderInfoERKNS_13Mu'
        'ltiViewInfoERKNS_16TessellationInfoE',
        version, flags.value, stage.value, nativeBindings,
        self._addressOf(shaderInfo), self._valueOf(multiViewInfo),
        self._valueOf(tessInfo),
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  def translationErrorMessage(self) -> str:
    """
    Calls Qt's 'QString QSpirvShader::translationErrorMessage() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qspirvshader.html#translationErrorMessage

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QSpirvShader::translationErrorMessage() const
    return self.uglySide.call(
        'ritual_ZNK12QSpirvShader23translationErrorMessageEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QByteArray, QShader.Stage)
  def setSpirvBinary(self, spirv: QByteArray, stage: QShader.Stage) -> None:
    """
    Calls Qt's 'void QSpirvShader::setSpirvBinary(const QByteArray &spirv,
    QShader::Stage stage)'.

    Qt's own words: https://doc.qt.io/qt-6/qspirvshader.html#setSpirvBinary

    Parameters
    ----------

    spirv : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    stage : QShader.Stage
      Passed on as its number.
    """
    #  void QSpirvShader::setSpirvBinary(const QByteArray &spirv,
    #      QShader::Stage stage)
    self.uglySide.call(
        'ritual_ZN12QSpirvShader14setSpirvBinaryERK10QByteArrayN7QShader5St'
        'ageE',
        self._valueOf(spirv), stage.value,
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSpirvShader::QSpirvShader()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qspirvshader.html#QSpirvShader
    """
    #  QSpirvShader::QSpirvShader()
    self._noteCreation(QSpirvShader, lambda: Rituals.callFrom(
        'QtShaderTools', 'ritual_ZN12QSpirvShaderC1Ev',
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
