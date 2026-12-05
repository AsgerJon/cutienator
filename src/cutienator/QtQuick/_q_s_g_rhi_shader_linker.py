"""
QSGRhiShaderLinker binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgrhishadereffectnode_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QSGRhiShaderLinker to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QHash, QSet
from . import QSGShaderEffectNode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtGui import QShader
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QShader = WAIT['QShader']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSGRhiShaderLinker(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSGRhiShaderLinker: a plain Python object standing in
  front of one C++ QSGRhiShaderLinker.

  C++ hands a QSGRhiShaderLinker around as a copy, so every C++
  QSGRhiShaderLinker behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSGRhiShaderLinker that has a ritual and that Python
  can call so far, 4 names in all: 'reset', 'feedConstants', 'feedSamplers',
  'linkTextureSubRects'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QSGRhiShaderLinker that Python can
  read are attributes, 6 in all: 'm_error', 'm_vs', 'm_fs', 'm_samplers',
  'm_samplerNameMap', 'm_subRectBindings'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSGRhiShaderLinker::~QSGRhiShaderLinker()': the destructor: Python
    removes its C++ QSGRhiShaderLinker by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 8 functions Qt declares: 1 leans on 'operator<<(QDebug,
  QSGRhiShaderLinker.

  What to expect
  --------------

  - The C++ QSGRhiShaderLinker is created at the first use, not by
    'QSGRhiShaderLinker(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSGRhiShaderLinker back gives a copy the ritual made
    for Python, in a new cute QSGRhiShaderLinker.
  - Each name of Qt's QSGRhiShaderLinker that has no cute function yet,
    'dump', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  #  The classes Qt writes inside QSGRhiShaderLinker, each a class in here as
  #  in C++.

  class Constant(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSGRhiShaderLinker::Constant: a plain Python object
    standing in front of one C++ QSGRhiShaderLinker::Constant.

    C++ hands a QSGRhiShaderLinker::Constant around as a copy, so every C++
    QSGRhiShaderLinker::Constant behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QSGRhiShaderLinker::Constant that has a ritual and
    that Python can call so far, 1 name in all: '__eq__'. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QSGRhiShaderLinker::Constant that Python can read are attributes, 3 in
    all: 'size', 'specialType', 'value'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSGRhiShaderLinker::Constant::~Constant()': the destructor:
      Python removes its C++ QSGRhiShaderLinker::Constant by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QSGRhiShaderLinker::Constant is created at the first use, not
      by 'QSGRhiShaderLinker::Constant(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSGRhiShaderLinker::Constant back gives a copy the
      ritual made for Python, in a new cute QSGRhiShaderLinker::Constant.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSGRhiShaderLinker::Constant'

    #  Qt's '~QSGRhiShaderLinker::Constant()'. Naming it makes this a value
    #  class: Python owns every C++ QSGRhiShaderLinker::Constant behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN18QSGRhiShaderLinker8ConstantD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSGRhiShaderLinker::Constant, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    size = Field()
    specialType = Field()
    value = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @size.GET
    def _getSize(self) -> int:
      """
      Reads Qt's data member 'uint QSGRhiShaderLinker::Constant::size'.
      """
      #  reads the data member uint QSGRhiShaderLinker::Constant::size
      return self.uglySide.call(
          'ritual_get_18QSGRhiShaderLinker8Constant4size',
      )

    @specialType.GET
    def _getSpecialType(
        self,
    ) -> QSGShaderEffectNode.VariableData.SpecialType:
      """
      Reads Qt's data member 'QSGShaderEffectNode::VariableData::SpecialType
      QSGRhiShaderLinker::Constant::specialType'.
      """
      #  reads the data member QSGShaderEffectNode::VariableData::SpecialType
      #      QSGRhiShaderLinker::Constant::specialType
      return QSGShaderEffectNode.VariableData.SpecialType(self.uglySide.call(
          'ritual_get_18QSGRhiShaderLinker8Constant11specialType',
      ))

    @value.GET
    def _getValue(self) -> QVariant:
      """
      Reads Qt's data member 'QVariant QSGRhiShaderLinker::Constant::value'
      in place: what it gives stands for the member itself, and a change made
      through it changes this QSGRhiShaderLinker::Constant. It keeps this
      object alive while it is held.
      """
      #  reads the data member QVariant QSGRhiShaderLinker::Constant::value
      address = self.uglySide.call(
          'ritual_get_18QSGRhiShaderLinker8Constant5value',
      )
      from ..QtCore import QVariant
      return QVariant._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @size.SET
    def _setSize(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QSGRhiShaderLinker::Constant::size'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('size', value, int)
      #  writes the data member uint QSGRhiShaderLinker::Constant::size
      self.uglySide.call(
          'ritual_set_18QSGRhiShaderLinker8Constant4size', value,
      )

    @specialType.SET
    def _setSpecialType(
        self,
        value: QSGShaderEffectNode.VariableData.SpecialType,
    ) -> None:
      """
      Writes Qt's data member 'QSGShaderEffectNode::VariableData::SpecialType
      QSGRhiShaderLinker::Constant::specialType'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QSGShaderEffectNode.VariableData.SpecialType):
        raise TypeException(
            'specialType', value, QSGShaderEffectNode.VariableData.SpecialType)
      #  writes the data member
      #      QSGShaderEffectNode::VariableData::SpecialType
      #      QSGRhiShaderLinker::Constant::specialType
      self.uglySide.call(
          'ritual_set_18QSGRhiShaderLinker8Constant11specialType',
          value.value,
      )

    @value.SET
    def _setValue(self, value: QVariant) -> None:
      """
      Writes Qt's data member 'QVariant QSGRhiShaderLinker::Constant::value'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QVariant
      if not isinstance(value, QVariant):
        raise TypeException('value', value, QVariant)
      #  writes the data member QVariant QSGRhiShaderLinker::Constant::value
      self.uglySide.call(
          'ritual_set_18QSGRhiShaderLinker8Constant5value',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Constant:
      """
      Gives a new QSGRhiShaderLinker::Constant made by Qt's copy constructor:
      a C++ QSGRhiShaderLinker::Constant of its own, which Python owns,
      holding what this one holds.
      """
      return QSGRhiShaderLinker.Constant(self)

    def __deepcopy__(self, memo: dict) -> Constant:
      """As '__copy__': C++ copies a QSGRhiShaderLinker::Constant whole."""
      return QSGRhiShaderLinker.Constant(self)

    @overload(THIS)
    def __eq__(self, other: QSGRhiShaderLinker.Constant) -> bool:
      """
      Calls Qt's 'bool QSGRhiShaderLinker::Constant::operator==(const
      Constant &other) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgrhishaderlinker-constant.html#operator==

      Parameters
      ----------

      other : QSGRhiShaderLinker.Constant
        Passed on as a value: Qt reads the C++ QSGRhiShaderLinker::Constant,
        which stays Python's own.
      """
      #  bool QSGRhiShaderLinker::Constant::operator==(const Constant &other)
      #      const
      return self.uglySide.call(
          'ritual_ZNK18QSGRhiShaderLinker8ConstanteqERKS0_',
          self._valueOf(other),
      )

    @overload.fallback
    def __eq__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSGRhiShaderLinker::Constant::Constant()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgrhishaderlinker-constant.html#Constant
      """
      #  QSGRhiShaderLinker::Constant::Constant()
      self._noteCreation(
          QSGRhiShaderLinker.Constant, lambda: Rituals.callFrom(
              'QtQuick', 'ritual_ZN18QSGRhiShaderLinker8ConstantC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QSGRhiShaderLinker.Constant) -> None:
      """
      Notes what was given, for Qt's
      'QSGRhiShaderLinker::Constant::Constant(const
      QSGRhiShaderLinker::Constant &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgrhishaderlinker-constant.html#Constant

      Parameters
      ----------

      other : QSGRhiShaderLinker.Constant
        Passed on as a value: Qt reads the C++ QSGRhiShaderLinker::Constant,
        which stays Python's own.
      """
      #  QSGRhiShaderLinker::Constant::Constant(const
      #      QSGRhiShaderLinker::Constant &other)
      self._noteCreation(
          QSGRhiShaderLinker.Constant, lambda: Rituals.callFrom(
              'QtQuick', 'ritual_ZN18QSGRhiShaderLinker8ConstantC1ERKS0_',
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
  __qt_class__ = 'QSGRhiShaderLinker'

  #  Qt's '~QSGRhiShaderLinker()'. Naming it makes this a value class: Python
  #  owns every C++ QSGRhiShaderLinker behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QSGRhiShaderLinkerD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGRhiShaderLinker, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_error = Field()
  m_vs = Field()
  m_fs = Field()
  m_samplers = Field()
  m_samplerNameMap = Field()
  m_subRectBindings = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_error.GET
  def _getM_error(self) -> bool:
    """
    Reads Qt's data member 'bool QSGRhiShaderLinker::m_error'.
    """
    #  reads the data member bool QSGRhiShaderLinker::m_error
    return self.uglySide.call('ritual_get_18QSGRhiShaderLinker7m_error')

  @m_vs.GET
  def _getM_vs(self) -> QShader:
    """
    Reads Qt's data member 'QShader QSGRhiShaderLinker::m_vs' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QSGRhiShaderLinker. It keeps this object alive while it is
    held.
    """
    #  reads the data member QShader QSGRhiShaderLinker::m_vs
    address = self.uglySide.call('ritual_get_18QSGRhiShaderLinker4m_vs')
    from ..QtGui import QShader
    return QShader._cuteInside(address, self)

  @m_fs.GET
  def _getM_fs(self) -> QShader:
    """
    Reads Qt's data member 'QShader QSGRhiShaderLinker::m_fs' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QSGRhiShaderLinker. It keeps this object alive while it is
    held.
    """
    #  reads the data member QShader QSGRhiShaderLinker::m_fs
    address = self.uglySide.call('ritual_get_18QSGRhiShaderLinker4m_fs')
    from ..QtGui import QShader
    return QShader._cuteInside(address, self)

  @m_samplers.GET
  def _getM_samplers(self) -> QHash[int, QVariant]:
    """
    Reads Qt's data member 'QHash<int, QVariant>
    QSGRhiShaderLinker::m_samplers' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QSGRhiShaderLinker. It keeps this object alive while it is held.
    """
    #  reads the data member QHash<int, QVariant>
    #      QSGRhiShaderLinker::m_samplers
    address = self.uglySide.call(
        'ritual_get_18QSGRhiShaderLinker10m_samplers',
    )
    from ..QtCore import QVariant
    return QHash[int, QVariant]._cuteInside(address, self)

  @m_samplerNameMap.GET
  def _getM_samplerNameMap(self) -> QHash[QByteArray, int]:
    """
    Reads Qt's data member 'QHash<QByteArray, int>
    QSGRhiShaderLinker::m_samplerNameMap' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QSGRhiShaderLinker. It keeps this object alive while it is held.
    """
    #  reads the data member QHash<QByteArray, int>
    #      QSGRhiShaderLinker::m_samplerNameMap
    address = self.uglySide.call(
        'ritual_get_18QSGRhiShaderLinker16m_samplerNameMap',
    )
    from ..QtCore import QByteArray
    return QHash[QByteArray, int]._cuteInside(address, self)

  @m_subRectBindings.GET
  def _getM_subRectBindings(self) -> QSet[int]:
    """
    Reads Qt's data member 'QSet<int> QSGRhiShaderLinker::m_subRectBindings'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QSGRhiShaderLinker. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSet<int> QSGRhiShaderLinker::m_subRectBindings
    address = self.uglySide.call(
        'ritual_get_18QSGRhiShaderLinker17m_subRectBindings',
    )
    return QSet[int]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_error.SET
  def _setM_error(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSGRhiShaderLinker::m_error'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_error', value, bool)
    #  writes the data member bool QSGRhiShaderLinker::m_error
    self.uglySide.call('ritual_set_18QSGRhiShaderLinker7m_error', value)

  @m_vs.SET
  def _setM_vs(self, value: QShader) -> None:
    """
    Writes Qt's data member 'QShader QSGRhiShaderLinker::m_vs'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QShader
    if not isinstance(value, QShader):
      raise TypeException('m_vs', value, QShader)
    #  writes the data member QShader QSGRhiShaderLinker::m_vs
    self.uglySide.call(
        'ritual_set_18QSGRhiShaderLinker4m_vs', self._valueOf(value),
    )

  @m_fs.SET
  def _setM_fs(self, value: QShader) -> None:
    """
    Writes Qt's data member 'QShader QSGRhiShaderLinker::m_fs'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QShader
    if not isinstance(value, QShader):
      raise TypeException('m_fs', value, QShader)
    #  writes the data member QShader QSGRhiShaderLinker::m_fs
    self.uglySide.call(
        'ritual_set_18QSGRhiShaderLinker4m_fs', self._valueOf(value),
    )

  @m_samplers.SET
  def _setM_samplers(self, value: QHash[int, QVariant]) -> None:
    """
    Writes Qt's data member 'QHash<int, QVariant>
    QSGRhiShaderLinker::m_samplers'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if isinstance(value, (list, tuple)):
      value = QHash[int, QVariant](value)
    if not isinstance(value, QHash[int, QVariant]):
      raise TypeException('m_samplers', value, QHash[int, QVariant])
    #  writes the data member QHash<int, QVariant>
    #      QSGRhiShaderLinker::m_samplers
    self.uglySide.call(
        'ritual_set_18QSGRhiShaderLinker10m_samplers', self._valueOf(value),
    )

  @m_samplerNameMap.SET
  def _setM_samplerNameMap(self, value: QHash[QByteArray, int]) -> None:
    """
    Writes Qt's data member 'QHash<QByteArray, int>
    QSGRhiShaderLinker::m_samplerNameMap'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if isinstance(value, (list, tuple)):
      value = QHash[QByteArray, int](value)
    if not isinstance(value, QHash[QByteArray, int]):
      raise TypeException('m_samplerNameMap', value, QHash[QByteArray, int])
    #  writes the data member QHash<QByteArray, int>
    #      QSGRhiShaderLinker::m_samplerNameMap
    self.uglySide.call(
        'ritual_set_18QSGRhiShaderLinker16m_samplerNameMap',
        self._valueOf(value),
    )

  @m_subRectBindings.SET
  def _setM_subRectBindings(self, value: QSet[int]) -> None:
    """
    Writes Qt's data member 'QSet<int>
    QSGRhiShaderLinker::m_subRectBindings'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QSet[int](value)
    if not isinstance(value, QSet[int]):
      raise TypeException('m_subRectBindings', value, QSet[int])
    #  writes the data member QSet<int> QSGRhiShaderLinker::m_subRectBindings
    self.uglySide.call(
        'ritual_set_18QSGRhiShaderLinker17m_subRectBindings',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSGRhiShaderLinker:
    """
    Gives a new QSGRhiShaderLinker made by Qt's copy constructor: a C++
    QSGRhiShaderLinker of its own, which Python owns, holding what this one
    holds.
    """
    return QSGRhiShaderLinker(self)

  def __deepcopy__(self, memo: dict) -> QSGRhiShaderLinker:
    """As '__copy__': C++ copies a QSGRhiShaderLinker whole."""
    return QSGRhiShaderLinker(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSGRhiShaderLinker::QSGRhiShaderLinker()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhishaderlinker.html#QSGRhiShaderLinker
    """
    #  QSGRhiShaderLinker::QSGRhiShaderLinker()
    self._noteCreation(QSGRhiShaderLinker, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN18QSGRhiShaderLinkerC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSGRhiShaderLinker) -> None:
    """
    Notes what was given, for Qt's
    'QSGRhiShaderLinker::QSGRhiShaderLinker(const QSGRhiShaderLinker
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhishaderlinker.html#QSGRhiShaderLinker

    Parameters
    ----------

    other : QSGRhiShaderLinker
      Passed on as a value: Qt reads the C++ QSGRhiShaderLinker, which stays
      Python's own.
    """
    #  QSGRhiShaderLinker::QSGRhiShaderLinker(const QSGRhiShaderLinker
    #      &other)
    self._noteCreation(QSGRhiShaderLinker, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN18QSGRhiShaderLinkerC1ERKS_',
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

  @overload(QShader, QShader)
  def reset(self, vs: QShader, fs: QShader) -> None:
    """
    Calls Qt's 'void QSGRhiShaderLinker::reset(const QShader &vs, const
    QShader &fs)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrhishaderlinker.html#reset

    Parameters
    ----------

    vs : QShader
      Passed on as a value: Qt reads the C++ QShader, which stays Python's
      own.

    fs : QShader
      Passed on as a value: Qt reads the C++ QShader, which stays Python's
      own.
    """
    #  void QSGRhiShaderLinker::reset(const QShader &vs, const QShader &fs)
    self.uglySide.call(
        'ritual_ZN18QSGRhiShaderLinker5resetERK7QShaderS2_',
        self._valueOf(vs), self._valueOf(fs),
    )

  @overload(QSGShaderEffectNode.ShaderData)
  @overload(QSGShaderEffectNode.ShaderData, int)
  @overload(QSGShaderEffectNode.ShaderData, NoneType)
  def feedConstants(
      self,
      shader: QSGShaderEffectNode.ShaderData,
      dirtyIndices: Optional[int] = None,
  ) -> None:
    """
    Calls Qt's 'void QSGRhiShaderLinker::feedConstants(const
    QSGShaderEffectNode::ShaderData &shader, const QSet<int> *dirtyIndices)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhishaderlinker.html#feedConstants

    Parameters
    ----------

    shader : QSGShaderEffectNode.ShaderData
      Passed on as a value: Qt reads the C++ QSGShaderEffectNode::ShaderData,
      which stays Python's own.

    dirtyIndices : Optional[int]
      The address of a 'QSet<int>', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.
      May be left out, as in Qt: it is then None.
    """
    #  void QSGRhiShaderLinker::feedConstants(const
    #      QSGShaderEffectNode::ShaderData &shader, const QSet<int>
    #      *dirtyIndices)
    self.uglySide.call(
        'ritual_ZN18QSGRhiShaderLinker13feedConstantsERKN19QSGShaderEffectN'
        'ode10ShaderDataEPK4QSetIiE',
        self._valueOf(shader), dirtyIndices,
    )

  @overload(QSGShaderEffectNode.ShaderData)
  @overload(QSGShaderEffectNode.ShaderData, int)
  @overload(QSGShaderEffectNode.ShaderData, NoneType)
  def feedSamplers(
      self,
      shader: QSGShaderEffectNode.ShaderData,
      dirtyIndices: Optional[int] = None,
  ) -> None:
    """
    Calls Qt's 'void QSGRhiShaderLinker::feedSamplers(const
    QSGShaderEffectNode::ShaderData &shader, const QSet<int> *dirtyIndices)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhishaderlinker.html#feedSamplers

    Parameters
    ----------

    shader : QSGShaderEffectNode.ShaderData
      Passed on as a value: Qt reads the C++ QSGShaderEffectNode::ShaderData,
      which stays Python's own.

    dirtyIndices : Optional[int]
      The address of a 'QSet<int>', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.
      May be left out, as in Qt: it is then None.
    """
    #  void QSGRhiShaderLinker::feedSamplers(const
    #      QSGShaderEffectNode::ShaderData &shader, const QSet<int>
    #      *dirtyIndices)
    self.uglySide.call(
        'ritual_ZN18QSGRhiShaderLinker12feedSamplersERKN19QSGShaderEffectNo'
        'de10ShaderDataEPK4QSetIiE',
        self._valueOf(shader), dirtyIndices,
    )

  def linkTextureSubRects(self) -> None:
    """
    Calls Qt's 'void QSGRhiShaderLinker::linkTextureSubRects()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhishaderlinker.html#linkTextureSubRects
    """
    #  void QSGRhiShaderLinker::linkTextureSubRects()
    self.uglySide.call(
        'ritual_ZN18QSGRhiShaderLinker19linkTextureSubRectsEv',
    )

  @staticmethod
  def dump(*__, **_) -> Never:
    """
    Qt's 'void QSGRhiShaderLinker::dump()': leans on 'operator<<(QDebug,
    QSGRhiShaderLinker::Constant const&)', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QSGRhiShaderLinker.dump' has no cute function yet. Qt's 'void "
        "QSGRhiShaderLinker::dump()': leans on 'operator<<(QDebug, "
        "QSGRhiShaderLinker::Constant const&)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")
