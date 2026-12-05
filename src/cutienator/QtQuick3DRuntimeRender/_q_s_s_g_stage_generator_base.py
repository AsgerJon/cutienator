"""
QSSGStageGeneratorBase binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendershadercodegenerator_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGStageGeneratorBase to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QMap, QSet
from . import QSSGShaderGeneratorStage, QSSGShaderGeneratorStageFlags

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray
  from . import QSSGShaderResourceMergeContext
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QSSGShaderResourceMergeContext = WAIT['QSSGShaderResourceMergeContext']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGStageGeneratorBase(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGStageGeneratorBase: a plain Python object
  standing in front of one C++ QSSGStageGeneratorBase.

  C++ hands a QSSGStageGeneratorBase around as a copy, so every C++
  QSSGStageGeneratorBase behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSSGStageGeneratorBase that has a ritual and that
  Python can call so far, 25 names in all: 'begin', 'addIncoming',
  'addOutgoing', 'addFlatIncoming', 'addFlatOutgoing', 'addUniform',
  'addUniformArray', 'addConstantBuffer', 'addConstantBufferParam',
  '__lshift__', 'append', 'stage', 'addShaderPass2Marker',
  'addShaderItemMap', 'addShaderIncomingMap', 'addShaderUniformMap',
  'addShaderOutgoingMap', 'appendShaderCode', 'addInclude',
  'buildShaderSourcePass1', 'buildShaderSourcePass2', 'addFunction',
  'addDefinition', 'addTypeDeclaration', 'addPrefix'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QSSGStageGeneratorBase that Python can read are attributes, 16 in all:
  'm_incoming', 'm_outgoing', 'm_flatIncoming', 'm_flatOutgoing',
  'm_includes', 'm_prefixes', 'm_uniforms', 'm_constantBuffers',
  'm_codeBuilder', 'm_finalBuilder', 'm_stage', 'm_enabledStages',
  'm_addedFunctions', 'm_addedTypeDeclarations', 'm_addedDefinitions',
  'm_mergeContext'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGStageGeneratorBase::~QSSGStageGeneratorBase()': the destructor:
    Python removes its C++ QSSGStageGeneratorBase by it, and has no other use
    for it.
  - Qt's 'void QSSGStageGeneratorBase::addShaderConstantBufferItemMap(const
    QByteArray &itemType, const TStrTableStrMap &cbMap,
    TConstantBufferParamArray cbParamsArray)': takes a type Python has no way
    to hand over yet.
  - Qt's 'writes the data member TStrTableStrMap *
    QSSGStageGeneratorBase::m_outgoing': a data member of a type Python has
    no way to hand over yet.
  - Qt's 'writes the data member TStrTableStrMap *
    QSSGStageGeneratorBase::m_flatOutgoing': a data member of a type Python
    has no way to hand over yet.

  What to expect
  --------------

  - The C++ QSSGStageGeneratorBase is created at the first use, not by
    'QSSGStageGeneratorBase(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGStageGeneratorBase back gives a copy the ritual
    made for Python, in a new cute QSSGStageGeneratorBase.
  - Each name of Qt's QSSGStageGeneratorBase that has no cute function yet,
    'addShaderConstantBufferItemMap', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QSSGStageGeneratorBase, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class ShaderItemMapFlag(CuteFlags, scoped=True):
    """
    The flags enum 'QSSGStageGeneratorBase::ShaderItemMapFlag' of Qt, with
    the 1 names Qt gives in it. Qt names the type of its combinations
    'QSSGStageGeneratorBase::ShaderItemMapFlags'. C++ keeps these names
    inside the enum, so the class that holds the enum does not have them.
    """

    Flat = 0x1

  ShaderItemMapFlags = ShaderItemMapFlag

  class ShaderItemType(CuteNum, scoped=True):
    """
    The enum 'QSSGStageGeneratorBase::ShaderItemType' of Qt, with the 5 names
    Qt gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    VertexInput = Kee[int](0)
    Input = Kee[int](1)
    Output = Kee[int](2)
    Uniform = Kee[int](3)
    Image = Kee[int](4)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGStageGeneratorBase'

  #  A C++ QSSGStageGeneratorBase Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSSGStageGeneratorBase'

  #  The functions Qt calls itself that QSSGStageGeneratorBase is the first
  #  to declare and that cannot be handed to Python yet, each as Qt declares
  #  it. A class of a program that writes one of them anew is refused, since
  #  Qt would never call what it wrote; see 'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'addShaderConstantBufferItemMap': (
          'void '
          'QSSGStageGeneratorBase::addShaderConstantBufferItemMap(const '
          'QByteArray &, const TStrTableStrMap &, '
          'TConstantBufferParamArray)',
      ),
  }

  #  The functions Qt calls itself that QSSGStageGeneratorBase is the first
  #  to declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'begin': (
          ('_ZN22QSSGStageGeneratorBase5beginE6QFlagsI24QSSGShaderGenerator'
           'StageE',
           ('nothing', 'nothing', ''),
           (
               ('int', 'flags',
                'QtQuick3DRuntimeRender:QSSGShaderGeneratorStage'),
           )),
      ),
      'addIncoming': (
          ('_ZN22QSSGStageGeneratorBase11addIncomingERK10QByteArrayS2_',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QByteArray'),
               ('address', 'value', 'QtCore:QByteArray'),
           )),
      ),
      'addOutgoing': (
          ('_ZN22QSSGStageGeneratorBase11addOutgoingERK10QByteArrayS2_',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QByteArray'),
               ('address', 'value', 'QtCore:QByteArray'),
           )),
      ),
      'addFlatIncoming': (
          ('_ZN22QSSGStageGeneratorBase15addFlatIncomingERK10QByteArrayS2_',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QByteArray'),
               ('address', 'value', 'QtCore:QByteArray'),
           )),
      ),
      'addFlatOutgoing': (
          ('_ZN22QSSGStageGeneratorBase15addFlatOutgoingERK10QByteArrayS2_',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QByteArray'),
               ('address', 'value', 'QtCore:QByteArray'),
           )),
      ),
      'addUniform': (
          ('_ZN22QSSGStageGeneratorBase10addUniformERK10QByteArrayS2_',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QByteArray'),
               ('address', 'value', 'QtCore:QByteArray'),
           )),
      ),
      'addUniformArray': (
          ('_ZN22QSSGStageGeneratorBase15addUniformArrayERK10QByteArrayS2_j',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QByteArray'),
               ('address', 'value', 'QtCore:QByteArray'),
               ('unsigned int', 'number', ''),
           )),
      ),
      'addConstantBuffer': (
          ('_ZN22QSSGStageGeneratorBase17addConstantBufferERK10QByteArrayS2'
           '_',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QByteArray'),
               ('address', 'value', 'QtCore:QByteArray'),
           )),
      ),
      'addConstantBufferParam': (
          ('_ZN22QSSGStageGeneratorBase22addConstantBufferParamERK10QByteAr'
           'rayS2_S2_',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QByteArray'),
               ('address', 'value', 'QtCore:QByteArray'),
               ('address', 'value', 'QtCore:QByteArray'),
           )),
      ),
      'append': (
          ('_ZN22QSSGStageGeneratorBase6appendERK10QByteArray',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QByteArray'),
           )),
      ),
      'addShaderIncomingMap': (
          ('_ZN22QSSGStageGeneratorBase20addShaderIncomingMapEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'addShaderUniformMap': (
          ('_ZN22QSSGStageGeneratorBase19addShaderUniformMapEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'addShaderOutgoingMap': (
          ('_ZN22QSSGStageGeneratorBase20addShaderOutgoingMapEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
  }

  #  Qt's '~QSSGStageGeneratorBase()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGStageGeneratorBase behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22QSSGStageGeneratorBaseD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGStageGeneratorBase, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_incoming = Field()
  m_outgoing = Field()
  m_flatIncoming = Field()
  m_flatOutgoing = Field()
  m_includes = Field()
  m_prefixes = Field()
  m_uniforms = Field()
  m_constantBuffers = Field()
  m_codeBuilder = Field()
  m_finalBuilder = Field()
  m_stage = Field()
  m_enabledStages = Field()
  m_addedFunctions = Field()
  m_addedTypeDeclarations = Field()
  m_addedDefinitions = Field()
  m_mergeContext = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_incoming.GET
  def _getM_incoming(self) -> QMap[QByteArray, QByteArray]:
    """
    Reads Qt's data member 'QSSGStageGeneratorBase::TStrTableStrMap
    QSSGStageGeneratorBase::m_incoming' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QSSGStageGeneratorBase. It keeps this object alive while it is held.
    """
    #  reads the data member TStrTableStrMap
    #      QSSGStageGeneratorBase::m_incoming
    address = self.uglySide.call(
        'ritual_get_22QSSGStageGeneratorBase10m_incoming',
    )
    from ..QtCore import QByteArray
    return QMap[QByteArray, QByteArray]._cuteInside(address, self)

  @m_outgoing.GET
  def _getM_outgoing(self) -> Optional[int]:
    """
    Reads Qt's data member 'QSSGStageGeneratorBase::TStrTableStrMap *
    QSSGStageGeneratorBase::m_outgoing'.
    """
    #  reads the data member TStrTableStrMap *
    #      QSSGStageGeneratorBase::m_outgoing
    return self.uglySide.call(
        'ritual_get_22QSSGStageGeneratorBase10m_outgoing',
    )

  @m_flatIncoming.GET
  def _getM_flatIncoming(self) -> QMap[QByteArray, QByteArray]:
    """
    Reads Qt's data member 'QSSGStageGeneratorBase::TStrTableStrMap
    QSSGStageGeneratorBase::m_flatIncoming' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSSGStageGeneratorBase. It keeps this object alive while it is held.
    """
    #  reads the data member TStrTableStrMap
    #      QSSGStageGeneratorBase::m_flatIncoming
    address = self.uglySide.call(
        'ritual_get_22QSSGStageGeneratorBase14m_flatIncoming',
    )
    from ..QtCore import QByteArray
    return QMap[QByteArray, QByteArray]._cuteInside(address, self)

  @m_flatOutgoing.GET
  def _getM_flatOutgoing(self) -> Optional[int]:
    """
    Reads Qt's data member 'QSSGStageGeneratorBase::TStrTableStrMap *
    QSSGStageGeneratorBase::m_flatOutgoing'.
    """
    #  reads the data member TStrTableStrMap *
    #      QSSGStageGeneratorBase::m_flatOutgoing
    return self.uglySide.call(
        'ritual_get_22QSSGStageGeneratorBase14m_flatOutgoing',
    )

  @m_includes.GET
  def _getM_includes(self) -> QSet[QByteArray]:
    """
    Reads Qt's data member 'QSet<QByteArray>
    QSSGStageGeneratorBase::m_includes' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QSSGStageGeneratorBase. It keeps this object alive while it is held.
    """
    #  reads the data member QSet<QByteArray>
    #      QSSGStageGeneratorBase::m_includes
    address = self.uglySide.call(
        'ritual_get_22QSSGStageGeneratorBase10m_includes',
    )
    from ..QtCore import QByteArray
    return QSet[QByteArray]._cuteInside(address, self)

  @m_prefixes.GET
  def _getM_prefixes(self) -> QList[QByteArray]:
    """
    Reads Qt's data member 'QList<QByteArray>
    QSSGStageGeneratorBase::m_prefixes' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QSSGStageGeneratorBase. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QByteArray>
    #      QSSGStageGeneratorBase::m_prefixes
    address = self.uglySide.call(
        'ritual_get_22QSSGStageGeneratorBase10m_prefixes',
    )
    from ..QtCore import QByteArray
    return QList[QByteArray]._cuteInside(address, self)

  @m_uniforms.GET
  def _getM_uniforms(self) -> QMap[QByteArray, QByteArray]:
    """
    Reads Qt's data member 'QSSGStageGeneratorBase::TStrTableStrMap
    QSSGStageGeneratorBase::m_uniforms' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QSSGStageGeneratorBase. It keeps this object alive while it is held.
    """
    #  reads the data member TStrTableStrMap
    #      QSSGStageGeneratorBase::m_uniforms
    address = self.uglySide.call(
        'ritual_get_22QSSGStageGeneratorBase10m_uniforms',
    )
    from ..QtCore import QByteArray
    return QMap[QByteArray, QByteArray]._cuteInside(address, self)

  @m_constantBuffers.GET
  def _getM_constantBuffers(self) -> QMap[QByteArray, QByteArray]:
    """
    Reads Qt's data member 'QSSGStageGeneratorBase::TStrTableStrMap
    QSSGStageGeneratorBase::m_constantBuffers' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSSGStageGeneratorBase. It keeps this object alive while it is held.
    """
    #  reads the data member TStrTableStrMap
    #      QSSGStageGeneratorBase::m_constantBuffers
    address = self.uglySide.call(
        'ritual_get_22QSSGStageGeneratorBase17m_constantBuffers',
    )
    from ..QtCore import QByteArray
    return QMap[QByteArray, QByteArray]._cuteInside(address, self)

  @m_codeBuilder.GET
  def _getM_codeBuilder(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QSSGStageGeneratorBase::m_codeBuilder'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QSSGStageGeneratorBase. It keeps this object
    alive while it is held.
    """
    #  reads the data member QByteArray QSSGStageGeneratorBase::m_codeBuilder
    address = self.uglySide.call(
        'ritual_get_22QSSGStageGeneratorBase13m_codeBuilder',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_finalBuilder.GET
  def _getM_finalBuilder(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QSSGStageGeneratorBase::m_finalBuilder' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSSGStageGeneratorBase. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray
    #      QSSGStageGeneratorBase::m_finalBuilder
    address = self.uglySide.call(
        'ritual_get_22QSSGStageGeneratorBase14m_finalBuilder',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_stage.GET
  def _getM_stage(self) -> QSSGShaderGeneratorStage:
    """
    Reads Qt's data member 'QSSGShaderGeneratorStage
    QSSGStageGeneratorBase::m_stage'.
    """
    #  reads the data member QSSGShaderGeneratorStage
    #      QSSGStageGeneratorBase::m_stage
    return QSSGShaderGeneratorStage(self.uglySide.call(
        'ritual_get_22QSSGStageGeneratorBase7m_stage',
    ))

  @m_enabledStages.GET
  def _getM_enabledStages(self) -> QSSGShaderGeneratorStageFlags:
    """
    Reads Qt's data member 'QSSGShaderGeneratorStageFlags
    QSSGStageGeneratorBase::m_enabledStages'.
    """
    #  reads the data member QSSGShaderGeneratorStageFlags
    #      QSSGStageGeneratorBase::m_enabledStages
    return QSSGShaderGeneratorStageFlags(self.uglySide.call(
        'ritual_get_22QSSGStageGeneratorBase15m_enabledStages',
    ))

  @m_addedFunctions.GET
  def _getM_addedFunctions(self) -> QList[QByteArray]:
    """
    Reads Qt's data member 'QList<QByteArray>
    QSSGStageGeneratorBase::m_addedFunctions' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSSGStageGeneratorBase. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QByteArray>
    #      QSSGStageGeneratorBase::m_addedFunctions
    address = self.uglySide.call(
        'ritual_get_22QSSGStageGeneratorBase16m_addedFunctions',
    )
    from ..QtCore import QByteArray
    return QList[QByteArray]._cuteInside(address, self)

  @m_addedTypeDeclarations.GET
  def _getM_addedTypeDeclarations(self) -> QMap[QByteArray, QByteArray]:
    """
    Reads Qt's data member 'QSSGStageGeneratorBase::TStrTableStrMap
    QSSGStageGeneratorBase::m_addedTypeDeclarations' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSSGStageGeneratorBase. It keeps this object alive while it is held.
    """
    #  reads the data member TStrTableStrMap
    #      QSSGStageGeneratorBase::m_addedTypeDeclarations
    address = self.uglySide.call(
        'ritual_get_22QSSGStageGeneratorBase23m_addedTypeDeclarations',
    )
    from ..QtCore import QByteArray
    return QMap[QByteArray, QByteArray]._cuteInside(address, self)

  @m_addedDefinitions.GET
  def _getM_addedDefinitions(self) -> QMap[QByteArray, QByteArray]:
    """
    Reads Qt's data member 'QSSGStageGeneratorBase::TStrTableStrMap
    QSSGStageGeneratorBase::m_addedDefinitions' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSSGStageGeneratorBase. It keeps this object alive while it is held.
    """
    #  reads the data member TStrTableStrMap
    #      QSSGStageGeneratorBase::m_addedDefinitions
    address = self.uglySide.call(
        'ritual_get_22QSSGStageGeneratorBase18m_addedDefinitions',
    )
    from ..QtCore import QByteArray
    return QMap[QByteArray, QByteArray]._cuteInside(address, self)

  @m_mergeContext.GET
  def _getM_mergeContext(self) -> Optional[QSSGShaderResourceMergeContext]:
    """
    Reads Qt's data member 'QSSGShaderResourceMergeContext *
    QSSGStageGeneratorBase::m_mergeContext'.
    """
    #  reads the data member QSSGShaderResourceMergeContext *
    #      QSSGStageGeneratorBase::m_mergeContext
    address = self.uglySide.call(
        'ritual_get_22QSSGStageGeneratorBase14m_mergeContext',
    )
    from . import QSSGShaderResourceMergeContext
    return QSSGShaderResourceMergeContext._cuteAt(address)

  def stage(self) -> QSSGShaderGeneratorStage:
    """
    Calls Qt's 'QSSGShaderGeneratorStage QSSGStageGeneratorBase::stage()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgstagegeneratorbase.html#stage

    Returns
    -------

    QSSGShaderGeneratorStage
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSSGShaderGeneratorStage(number)' gives.
    """
    #  QSSGShaderGeneratorStage QSSGStageGeneratorBase::stage() const
    return QSSGShaderGeneratorStage(self.uglySide.call(
        'ritual_ZNK22QSSGStageGeneratorBase5stageEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_incoming.SET
  def _setM_incoming(self, value: QMap[QByteArray, QByteArray]) -> None:
    """
    Writes Qt's data member 'QSSGStageGeneratorBase::TStrTableStrMap
    QSSGStageGeneratorBase::m_incoming'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if isinstance(value, (list, tuple)):
      value = QMap[QByteArray, QByteArray](value)
    if not isinstance(value, QMap[QByteArray, QByteArray]):
      raise TypeException('m_incoming', value, QMap[QByteArray, QByteArray])
    #  writes the data member TStrTableStrMap
    #      QSSGStageGeneratorBase::m_incoming
    self.uglySide.call(
        'ritual_set_22QSSGStageGeneratorBase10m_incoming',
        self._valueOf(value),
    )

  @m_flatIncoming.SET
  def _setM_flatIncoming(self, value: QMap[QByteArray, QByteArray]) -> None:
    """
    Writes Qt's data member 'QSSGStageGeneratorBase::TStrTableStrMap
    QSSGStageGeneratorBase::m_flatIncoming'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if isinstance(value, (list, tuple)):
      value = QMap[QByteArray, QByteArray](value)
    if not isinstance(value, QMap[QByteArray, QByteArray]):
      raise TypeException(
          'm_flatIncoming', value, QMap[QByteArray, QByteArray])
    #  writes the data member TStrTableStrMap
    #      QSSGStageGeneratorBase::m_flatIncoming
    self.uglySide.call(
        'ritual_set_22QSSGStageGeneratorBase14m_flatIncoming',
        self._valueOf(value),
    )

  @m_includes.SET
  def _setM_includes(self, value: QSet[QByteArray]) -> None:
    """
    Writes Qt's data member 'QSet<QByteArray>
    QSSGStageGeneratorBase::m_includes'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if isinstance(value, (list, tuple)):
      value = QSet[QByteArray](value)
    if not isinstance(value, QSet[QByteArray]):
      raise TypeException('m_includes', value, QSet[QByteArray])
    #  writes the data member QSet<QByteArray>
    #      QSSGStageGeneratorBase::m_includes
    self.uglySide.call(
        'ritual_set_22QSSGStageGeneratorBase10m_includes',
        self._valueOf(value),
    )

  @m_prefixes.SET
  def _setM_prefixes(self, value: QList[QByteArray]) -> None:
    """
    Writes Qt's data member 'QList<QByteArray>
    QSSGStageGeneratorBase::m_prefixes'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if isinstance(value, (list, tuple)):
      value = QList[QByteArray](value)
    if not isinstance(value, QList[QByteArray]):
      raise TypeException('m_prefixes', value, QList[QByteArray])
    #  writes the data member QList<QByteArray>
    #      QSSGStageGeneratorBase::m_prefixes
    self.uglySide.call(
        'ritual_set_22QSSGStageGeneratorBase10m_prefixes',
        self._valueOf(value),
    )

  @m_uniforms.SET
  def _setM_uniforms(self, value: QMap[QByteArray, QByteArray]) -> None:
    """
    Writes Qt's data member 'QSSGStageGeneratorBase::TStrTableStrMap
    QSSGStageGeneratorBase::m_uniforms'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if isinstance(value, (list, tuple)):
      value = QMap[QByteArray, QByteArray](value)
    if not isinstance(value, QMap[QByteArray, QByteArray]):
      raise TypeException('m_uniforms', value, QMap[QByteArray, QByteArray])
    #  writes the data member TStrTableStrMap
    #      QSSGStageGeneratorBase::m_uniforms
    self.uglySide.call(
        'ritual_set_22QSSGStageGeneratorBase10m_uniforms',
        self._valueOf(value),
    )

  @m_constantBuffers.SET
  def _setM_constantBuffers(
      self,
      value: QMap[QByteArray, QByteArray],
  ) -> None:
    """
    Writes Qt's data member 'QSSGStageGeneratorBase::TStrTableStrMap
    QSSGStageGeneratorBase::m_constantBuffers'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if isinstance(value, (list, tuple)):
      value = QMap[QByteArray, QByteArray](value)
    if not isinstance(value, QMap[QByteArray, QByteArray]):
      raise TypeException(
          'm_constantBuffers', value, QMap[QByteArray, QByteArray])
    #  writes the data member TStrTableStrMap
    #      QSSGStageGeneratorBase::m_constantBuffers
    self.uglySide.call(
        'ritual_set_22QSSGStageGeneratorBase17m_constantBuffers',
        self._valueOf(value),
    )

  @m_codeBuilder.SET
  def _setM_codeBuilder(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QSSGStageGeneratorBase::m_codeBuilder'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_codeBuilder', value, QByteArray)
    #  writes the data member QByteArray
    #      QSSGStageGeneratorBase::m_codeBuilder
    self.uglySide.call(
        'ritual_set_22QSSGStageGeneratorBase13m_codeBuilder',
        self._valueOf(value),
    )

  @m_finalBuilder.SET
  def _setM_finalBuilder(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QSSGStageGeneratorBase::m_finalBuilder'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_finalBuilder', value, QByteArray)
    #  writes the data member QByteArray
    #      QSSGStageGeneratorBase::m_finalBuilder
    self.uglySide.call(
        'ritual_set_22QSSGStageGeneratorBase14m_finalBuilder',
        self._valueOf(value),
    )

  @m_stage.SET
  def _setM_stage(self, value: QSSGShaderGeneratorStage) -> None:
    """
    Writes Qt's data member 'QSSGShaderGeneratorStage
    QSSGStageGeneratorBase::m_stage'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QSSGShaderGeneratorStage):
      raise TypeException('m_stage', value, QSSGShaderGeneratorStage)
    #  writes the data member QSSGShaderGeneratorStage
    #      QSSGStageGeneratorBase::m_stage
    self.uglySide.call(
        'ritual_set_22QSSGStageGeneratorBase7m_stage', value.value,
    )

  @m_enabledStages.SET
  def _setM_enabledStages(
      self,
      value: QSSGShaderGeneratorStageFlags,
  ) -> None:
    """
    Writes Qt's data member 'QSSGShaderGeneratorStageFlags
    QSSGStageGeneratorBase::m_enabledStages'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGShaderGeneratorStageFlags):
      raise TypeException(
          'm_enabledStages', value, QSSGShaderGeneratorStageFlags)
    #  writes the data member QSSGShaderGeneratorStageFlags
    #      QSSGStageGeneratorBase::m_enabledStages
    self.uglySide.call(
        'ritual_set_22QSSGStageGeneratorBase15m_enabledStages', value.value,
    )

  @m_addedFunctions.SET
  def _setM_addedFunctions(self, value: QList[QByteArray]) -> None:
    """
    Writes Qt's data member 'QList<QByteArray>
    QSSGStageGeneratorBase::m_addedFunctions'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if isinstance(value, (list, tuple)):
      value = QList[QByteArray](value)
    if not isinstance(value, QList[QByteArray]):
      raise TypeException('m_addedFunctions', value, QList[QByteArray])
    #  writes the data member QList<QByteArray>
    #      QSSGStageGeneratorBase::m_addedFunctions
    self.uglySide.call(
        'ritual_set_22QSSGStageGeneratorBase16m_addedFunctions',
        self._valueOf(value),
    )

  @m_addedTypeDeclarations.SET
  def _setM_addedTypeDeclarations(
      self,
      value: QMap[QByteArray, QByteArray],
  ) -> None:
    """
    Writes Qt's data member 'QSSGStageGeneratorBase::TStrTableStrMap
    QSSGStageGeneratorBase::m_addedTypeDeclarations'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if isinstance(value, (list, tuple)):
      value = QMap[QByteArray, QByteArray](value)
    if not isinstance(value, QMap[QByteArray, QByteArray]):
      raise TypeException(
          'm_addedTypeDeclarations', value, QMap[QByteArray, QByteArray])
    #  writes the data member TStrTableStrMap
    #      QSSGStageGeneratorBase::m_addedTypeDeclarations
    self.uglySide.call(
        'ritual_set_22QSSGStageGeneratorBase23m_addedTypeDeclarations',
        self._valueOf(value),
    )

  @m_addedDefinitions.SET
  def _setM_addedDefinitions(
      self,
      value: QMap[QByteArray, QByteArray],
  ) -> None:
    """
    Writes Qt's data member 'QSSGStageGeneratorBase::TStrTableStrMap
    QSSGStageGeneratorBase::m_addedDefinitions'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if isinstance(value, (list, tuple)):
      value = QMap[QByteArray, QByteArray](value)
    if not isinstance(value, QMap[QByteArray, QByteArray]):
      raise TypeException(
          'm_addedDefinitions', value, QMap[QByteArray, QByteArray])
    #  writes the data member TStrTableStrMap
    #      QSSGStageGeneratorBase::m_addedDefinitions
    self.uglySide.call(
        'ritual_set_22QSSGStageGeneratorBase18m_addedDefinitions',
        self._valueOf(value),
    )

  @m_mergeContext.SET
  def _setM_mergeContext(
      self,
      value: QSSGShaderResourceMergeContext,
  ) -> None:
    """
    Writes Qt's data member 'QSSGShaderResourceMergeContext *
    QSSGStageGeneratorBase::m_mergeContext'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QSSGShaderResourceMergeContext
    if not isinstance(value, (QSSGShaderResourceMergeContext, NoneType)):
      raise TypeException(
          'm_mergeContext', value, QSSGShaderResourceMergeContext, NoneType)
    #  writes the data member QSSGShaderResourceMergeContext *
    #      QSSGStageGeneratorBase::m_mergeContext
    self.uglySide.call(
        'ritual_set_22QSSGStageGeneratorBase14m_mergeContext',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGStageGeneratorBase:
    """
    Gives a new QSSGStageGeneratorBase made by Qt's copy constructor: a C++
    QSSGStageGeneratorBase of its own, which Python owns, holding what this
    one holds.
    """
    return QSSGStageGeneratorBase(self)

  def __deepcopy__(self, memo: dict) -> QSSGStageGeneratorBase:
    """As '__copy__': C++ copies a QSSGStageGeneratorBase whole."""
    return QSSGStageGeneratorBase(self)

  @overload(QByteArray)
  def __lshift__(self, data: QByteArray) -> Optional[QSSGStageGeneratorBase]:
    """
    Calls Qt's 'QSSGStageGeneratorBase
    &QSSGStageGeneratorBase::operator<<(const QByteArray &data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgstagegeneratorbase.html#operator<<

    Parameters
    ----------

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    Optional[QSSGStageGeneratorBase]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QSSGStageGeneratorBase &QSSGStageGeneratorBase::operator<<(const
    #      QByteArray &data)
    address = self.uglySide.call(
        'ritual_ZN22QSSGStageGeneratorBaselsERK10QByteArray',
        self._valueOf(data),
    )
    return QSSGStageGeneratorBase._cuteAt(address)

  @overload.fallback
  def __lshift__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QSSGShaderGeneratorStage)
  def __init__(self, inStage: QSSGShaderGeneratorStage) -> None:
    """
    Notes what was given, for Qt's
    'QSSGStageGeneratorBase::QSSGStageGeneratorBase(QSSGShaderGeneratorStage
    inStage)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgstagegeneratorbase.html#QSSGStageGeneratorBase

    Parameters
    ----------

    inStage : QSSGShaderGeneratorStage
      Passed on as its number.
    """
    #  QSSGStageGeneratorBase::QSSGStageGeneratorBase(
    #      QSSGShaderGeneratorStage inStage)
    self._noteCreation(QSSGStageGeneratorBase, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN22QSSGStageGeneratorBaseC1E24QSSGShaderGeneratorStage',
        inStage.value,
    ))

  @overload(THIS)
  def __init__(self, other: QSSGStageGeneratorBase) -> None:
    """
    Notes what was given, for Qt's
    'QSSGStageGeneratorBase::QSSGStageGeneratorBase(const
    QSSGStageGeneratorBase &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgstagegeneratorbase.html#QSSGStageGeneratorBase

    Parameters
    ----------

    other : QSSGStageGeneratorBase
      Passed on as a value: Qt reads the C++ QSSGStageGeneratorBase, which
      stays Python's own.
    """
    #  QSSGStageGeneratorBase::QSSGStageGeneratorBase(const
    #      QSSGStageGeneratorBase &other)
    self._noteCreation(QSSGStageGeneratorBase, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN22QSSGStageGeneratorBaseC1ERKS_',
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

  @overload(QSSGShaderGeneratorStageFlags)
  def begin(self, inEnabledStages: QSSGShaderGeneratorStageFlags) -> None:
    """
    Calls Qt's 'void
    QSSGStageGeneratorBase::begin(QSSGShaderGeneratorStageFlags
    inEnabledStages)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgstagegeneratorbase.html#begin

    Parameters
    ----------

    inEnabledStages : QSSGShaderGeneratorStageFlags
      Passed on as its number.
    """
    #  void QSSGStageGeneratorBase::begin(QSSGShaderGeneratorStageFlags
    #      inEnabledStages)
    ritual = (
        'ritual_ZN22QSSGStageGeneratorBase5beginE6QFlagsI24QSSGShaderGenera'
        'torStageE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QSSGStageGeneratorBase5beginE6QFlagsI24QSSGShader'
          'GeneratorStageE')
    self.uglySide.call(ritual, inEnabledStages.value)

  @overload(QByteArray, QByteArray)
  def addIncoming(self, name: QByteArray, type: QByteArray) -> None:
    """
    Calls Qt's 'void QSSGStageGeneratorBase::addIncoming(const QByteArray
    &name, const QByteArray &type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgstagegeneratorbase.html#addIncoming

    Parameters
    ----------

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    type : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QSSGStageGeneratorBase::addIncoming(const QByteArray &name, const
    #      QByteArray &type)
    ritual = (
        'ritual_ZN22QSSGStageGeneratorBase11addIncomingERK10QByteArrayS2_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QSSGStageGeneratorBase11addIncomingERK10QByteArra'
          'yS2_')
    self.uglySide.call(ritual, self._valueOf(name), self._valueOf(type))

  @overload(QByteArray, QByteArray)
  def addOutgoing(self, name: QByteArray, type: QByteArray) -> None:
    """
    Calls Qt's 'void QSSGStageGeneratorBase::addOutgoing(const QByteArray
    &name, const QByteArray &type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgstagegeneratorbase.html#addOutgoing

    Parameters
    ----------

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    type : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QSSGStageGeneratorBase::addOutgoing(const QByteArray &name, const
    #      QByteArray &type)
    ritual = (
        'ritual_ZN22QSSGStageGeneratorBase11addOutgoingERK10QByteArrayS2_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QSSGStageGeneratorBase11addOutgoingERK10QByteArra'
          'yS2_')
    self.uglySide.call(ritual, self._valueOf(name), self._valueOf(type))

  @overload(QByteArray, QByteArray)
  def addFlatIncoming(self, name: QByteArray, type: QByteArray) -> None:
    """
    Calls Qt's 'void QSSGStageGeneratorBase::addFlatIncoming(const QByteArray
    &name, const QByteArray &type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgstagegeneratorbase.html#addFlatIncoming

    Parameters
    ----------

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    type : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QSSGStageGeneratorBase::addFlatIncoming(const QByteArray &name,
    #      const QByteArray &type)
    ritual = (
        'ritual_ZN22QSSGStageGeneratorBase15addFlatIncomingERK10QByteArrayS'
        '2_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QSSGStageGeneratorBase15addFlatIncomingERK10QByte'
          'ArrayS2_')
    self.uglySide.call(ritual, self._valueOf(name), self._valueOf(type))

  @overload(QByteArray, QByteArray)
  def addFlatOutgoing(self, name: QByteArray, type: QByteArray) -> None:
    """
    Calls Qt's 'void QSSGStageGeneratorBase::addFlatOutgoing(const QByteArray
    &name, const QByteArray &type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgstagegeneratorbase.html#addFlatOutgoing

    Parameters
    ----------

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    type : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QSSGStageGeneratorBase::addFlatOutgoing(const QByteArray &name,
    #      const QByteArray &type)
    ritual = (
        'ritual_ZN22QSSGStageGeneratorBase15addFlatOutgoingERK10QByteArrayS'
        '2_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QSSGStageGeneratorBase15addFlatOutgoingERK10QByte'
          'ArrayS2_')
    self.uglySide.call(ritual, self._valueOf(name), self._valueOf(type))

  @overload(QByteArray, QByteArray)
  def addUniform(self, name: QByteArray, type: QByteArray) -> None:
    """
    Calls Qt's 'void QSSGStageGeneratorBase::addUniform(const QByteArray
    &name, const QByteArray &type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgstagegeneratorbase.html#addUniform

    Parameters
    ----------

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    type : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QSSGStageGeneratorBase::addUniform(const QByteArray &name, const
    #      QByteArray &type)
    ritual = (
        'ritual_ZN22QSSGStageGeneratorBase10addUniformERK10QByteArrayS2_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QSSGStageGeneratorBase10addUniformERK10QByteArray'
          'S2_')
    self.uglySide.call(ritual, self._valueOf(name), self._valueOf(type))

  @overload(QByteArray, QByteArray, int)
  def addUniformArray(
      self,
      name: QByteArray,
      type: QByteArray,
      size: int,
  ) -> None:
    """
    Calls Qt's 'void QSSGStageGeneratorBase::addUniformArray(const QByteArray
    &name, const QByteArray &type, quint32 size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgstagegeneratorbase.html#addUniformArray

    Parameters
    ----------

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    type : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    size : int
      Passed on as it is.
    """
    #  void QSSGStageGeneratorBase::addUniformArray(const QByteArray &name,
    #      const QByteArray &type, quint32 size)
    ritual = (
        'ritual_ZN22QSSGStageGeneratorBase15addUniformArrayERK10QByteArrayS'
        '2_j')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QSSGStageGeneratorBase15addUniformArrayERK10QByte'
          'ArrayS2_j')
    self.uglySide.call(
        ritual, self._valueOf(name), self._valueOf(type), size,
    )

  @overload(QByteArray, QByteArray)
  def addConstantBuffer(self, name: QByteArray, layout: QByteArray) -> None:
    """
    Calls Qt's 'void QSSGStageGeneratorBase::addConstantBuffer(const
    QByteArray &name, const QByteArray &layout)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgstagegeneratorbase.html#addConstantBuffer

    Parameters
    ----------

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    layout : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QSSGStageGeneratorBase::addConstantBuffer(const QByteArray &name,
    #      const QByteArray &layout)
    ritual = (
        'ritual_ZN22QSSGStageGeneratorBase17addConstantBufferERK10QByteArra'
        'yS2_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QSSGStageGeneratorBase17addConstantBufferERK10QBy'
          'teArrayS2_')
    self.uglySide.call(ritual, self._valueOf(name), self._valueOf(layout))

  @overload(QByteArray, QByteArray, QByteArray)
  def addConstantBufferParam(
      self,
      cbName: QByteArray,
      paramName: QByteArray,
      type: QByteArray,
  ) -> None:
    """
    Calls Qt's 'void QSSGStageGeneratorBase::addConstantBufferParam(const
    QByteArray &cbName, const QByteArray &paramName, const QByteArray
    &type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgstagegeneratorbase.html#addConstantBufferParam

    Parameters
    ----------

    cbName : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    paramName : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    type : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QSSGStageGeneratorBase::addConstantBufferParam(const QByteArray
    #      &cbName, const QByteArray &paramName, const QByteArray &type)
    ritual = (
        'ritual_ZN22QSSGStageGeneratorBase22addConstantBufferParamERK10QByt'
        'eArrayS2_S2_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QSSGStageGeneratorBase22addConstantBufferParamERK'
          '10QByteArrayS2_S2_')
    self.uglySide.call(
        ritual,
        self._valueOf(cbName), self._valueOf(paramName), self._valueOf(type),
    )

  @overload(QByteArray)
  def append(self, data: QByteArray) -> None:
    """
    Calls Qt's 'void QSSGStageGeneratorBase::append(const QByteArray &data)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgstagegeneratorbase.html#append

    Parameters
    ----------

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QSSGStageGeneratorBase::append(const QByteArray &data)
    ritual = 'ritual_ZN22QSSGStageGeneratorBase6appendERK10QByteArray'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN22QSSGStageGeneratorBase6appendERK10QByteArray'
    self.uglySide.call(ritual, self._valueOf(data))

  @overload(ShaderItemType)
  def addShaderPass2Marker(self, itemType: ShaderItemType) -> None:
    """
    Calls Qt's 'void
    QSSGStageGeneratorBase::addShaderPass2Marker(ShaderItemType itemType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgstagegeneratorbase.html#addShaderPass2Marker

    Parameters
    ----------

    itemType : ShaderItemType
      Passed on as its number.
    """
    #  void QSSGStageGeneratorBase::addShaderPass2Marker(ShaderItemType
    #      itemType)
    self.uglySide.call(
        'ritual_ZN22QSSGStageGeneratorBase20addShaderPass2MarkerENS_14Shade'
        'rItemTypeE',
        itemType.value,
    )

  @overload(ShaderItemType, QMap[QByteArray, QByteArray])
  @overload(ShaderItemType, QMap[QByteArray, QByteArray], ShaderItemMapFlags)
  def addShaderItemMap(
      self,
      itemType: ShaderItemType,
      itemMap: QMap[QByteArray, QByteArray],
      flags: ShaderItemMapFlags = ShaderItemMapFlags(),
  ) -> None:
    """
    Calls Qt's 'void QSSGStageGeneratorBase::addShaderItemMap(ShaderItemType
    itemType, const TStrTableStrMap &itemMap, ShaderItemMapFlags flags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgstagegeneratorbase.html#addShaderItemMap

    Parameters
    ----------

    itemType : ShaderItemType
      Passed on as its number.

    itemMap : QMap[QByteArray, QByteArray]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.

    flags : ShaderItemMapFlags
      Passed on as its number. May be left out, as in Qt: it is then
      ShaderItemMapFlags().
    """
    #  void QSSGStageGeneratorBase::addShaderItemMap(ShaderItemType itemType,
    #      const TStrTableStrMap &itemMap, ShaderItemMapFlags flags)
    self.uglySide.call(
        'ritual_ZN22QSSGStageGeneratorBase16addShaderItemMapENS_14ShaderIte'
        'mTypeERK4QMapI10QByteArrayS2_E6QFlagsINS_17ShaderItemMapFlagEE',
        itemType.value, self._valueOf(itemMap), flags.value,
    )

  def addShaderIncomingMap(self) -> None:
    """
    Calls Qt's 'void QSSGStageGeneratorBase::addShaderIncomingMap()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgstagegeneratorbase.html#addShaderIncomingMap
    """
    #  void QSSGStageGeneratorBase::addShaderIncomingMap()
    ritual = 'ritual_ZN22QSSGStageGeneratorBase20addShaderIncomingMapEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QSSGStageGeneratorBase20addShaderIncomingMapEv')
    self.uglySide.call(ritual)

  def addShaderUniformMap(self) -> None:
    """
    Calls Qt's 'void QSSGStageGeneratorBase::addShaderUniformMap()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgstagegeneratorbase.html#addShaderUniformMap
    """
    #  void QSSGStageGeneratorBase::addShaderUniformMap()
    ritual = 'ritual_ZN22QSSGStageGeneratorBase19addShaderUniformMapEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN22QSSGStageGeneratorBase19addShaderUniformMapEv'
    self.uglySide.call(ritual)

  def addShaderOutgoingMap(self) -> None:
    """
    Calls Qt's 'void QSSGStageGeneratorBase::addShaderOutgoingMap()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgstagegeneratorbase.html#addShaderOutgoingMap
    """
    #  void QSSGStageGeneratorBase::addShaderOutgoingMap()
    ritual = 'ritual_ZN22QSSGStageGeneratorBase20addShaderOutgoingMapEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QSSGStageGeneratorBase20addShaderOutgoingMapEv')
    self.uglySide.call(ritual)

  def appendShaderCode(self) -> None:
    """
    Calls Qt's 'void QSSGStageGeneratorBase::appendShaderCode()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgstagegeneratorbase.html#appendShaderCode
    """
    #  void QSSGStageGeneratorBase::appendShaderCode()
    self.uglySide.call(
        'ritual_ZN22QSSGStageGeneratorBase16appendShaderCodeEv',
    )

  @overload(QByteArray)
  def addInclude(self, name: QByteArray) -> None:
    """
    Calls Qt's 'void QSSGStageGeneratorBase::addInclude(const QByteArray
    &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgstagegeneratorbase.html#addInclude

    Parameters
    ----------

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QSSGStageGeneratorBase::addInclude(const QByteArray &name)
    self.uglySide.call(
        'ritual_ZN22QSSGStageGeneratorBase10addIncludeERK10QByteArray',
        self._valueOf(name),
    )

  @overload(QSSGShaderResourceMergeContext)
  @overload(NoneType)
  def buildShaderSourcePass1(
      self,
      mergeContext: Optional[QSSGShaderResourceMergeContext],
  ) -> None:
    """
    Calls Qt's 'void QSSGStageGeneratorBase::buildShaderSourcePass1(
    QSSGShaderResourceMergeContext *mergeContext)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgstagegeneratorbase.html#buildShaderSourcePass1

    Parameters
    ----------

    mergeContext : Optional[QSSGShaderResourceMergeContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSSGStageGeneratorBase::buildShaderSourcePass1(
    #      QSSGShaderResourceMergeContext *mergeContext)
    self.uglySide.call(
        'ritual_ZN22QSSGStageGeneratorBase22buildShaderSourcePass1EP30QSSGS'
        'haderResourceMergeContext',
        self._addressOf(mergeContext),
    )

  @overload(QSSGShaderResourceMergeContext)
  @overload(NoneType)
  def buildShaderSourcePass2(
      self,
      mergeContext: Optional[QSSGShaderResourceMergeContext],
  ) -> QByteArray:
    """
    Calls Qt's 'QByteArray QSSGStageGeneratorBase::buildShaderSourcePass2(
    QSSGShaderResourceMergeContext *mergeContext)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgstagegeneratorbase.html#buildShaderSourcePass2

    Parameters
    ----------

    mergeContext : Optional[QSSGShaderResourceMergeContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QSSGStageGeneratorBase::buildShaderSourcePass2(
    #      QSSGShaderResourceMergeContext *mergeContext)
    address = self.uglySide.call(
        'ritual_ZN22QSSGStageGeneratorBase22buildShaderSourcePass2EP30QSSGS'
        'haderResourceMergeContext',
        self._addressOf(mergeContext),
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @overload(QByteArray)
  def addFunction(self, functionName: QByteArray) -> None:
    """
    Calls Qt's 'void QSSGStageGeneratorBase::addFunction(const QByteArray
    &functionName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgstagegeneratorbase.html#addFunction

    Parameters
    ----------

    functionName : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QSSGStageGeneratorBase::addFunction(const QByteArray
    #      &functionName)
    self.uglySide.call(
        'ritual_ZN22QSSGStageGeneratorBase11addFunctionERK10QByteArray',
        self._valueOf(functionName),
    )

  @overload(QByteArray, QByteArray)
  def addDefinition(self, name: QByteArray, value: QByteArray) -> None:
    """
    Calls Qt's 'void QSSGStageGeneratorBase::addDefinition(const QByteArray
    &name, const QByteArray &value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgstagegeneratorbase.html#addDefinition

    Parameters
    ----------

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    value : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QSSGStageGeneratorBase::addDefinition(const QByteArray &name,
    #      const QByteArray &value)
    self.uglySide.call(
        'ritual_ZN22QSSGStageGeneratorBase13addDefinitionERK10QByteArrayS2_',
        self._valueOf(name), self._valueOf(value),
    )

  @overload(QByteArray, QByteArray)
  def addTypeDeclaration(
      self,
      typeName: QByteArray,
      snippet: QByteArray,
  ) -> None:
    """
    Calls Qt's 'void QSSGStageGeneratorBase::addTypeDeclaration(const
    QByteArray &typeName, const QByteArray &snippet)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgstagegeneratorbase.html#addTypeDeclaration

    Parameters
    ----------

    typeName : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    snippet : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QSSGStageGeneratorBase::addTypeDeclaration(const QByteArray
    #      &typeName, const QByteArray &snippet)
    self.uglySide.call(
        'ritual_ZN22QSSGStageGeneratorBase18addTypeDeclarationERK10QByteArr'
        'ayS2_',
        self._valueOf(typeName), self._valueOf(snippet),
    )

  @overload(QByteArray)
  def addPrefix(self, data: QByteArray) -> None:
    """
    Calls Qt's 'void QSSGStageGeneratorBase::addPrefix(const QByteArray
    &data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgstagegeneratorbase.html#addPrefix

    Parameters
    ----------

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QSSGStageGeneratorBase::addPrefix(const QByteArray &data)
    self.uglySide.call(
        'ritual_ZN22QSSGStageGeneratorBase9addPrefixERK10QByteArray',
        self._valueOf(data),
    )

  @staticmethod
  def addShaderConstantBufferItemMap(*__, **_) -> Never:
    """
    Qt's 'void QSSGStageGeneratorBase::addShaderConstantBufferItemMap(const
    QByteArray &itemType, const TStrTableStrMap &cbMap,
    TConstantBufferParamArray cbParamsArray)': takes a type Python has no way
    to hand over yet.
    """
    raise NotImplementedError(
        "'QSSGStageGeneratorBase.addShaderConstantBufferItemMap' has no "
        "cute function yet. Qt's 'void "
        "QSSGStageGeneratorBase::addShaderConstantBufferItemMap(const "
        "QByteArray &itemType, const TStrTableStrMap &cbMap, "
        "TConstantBufferParamArray cbParamsArray)': takes a type Python has "
        "no way to hand over yet.")
