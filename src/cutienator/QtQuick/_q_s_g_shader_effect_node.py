"""
QSGShaderEffectNode binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgadaptationlayer_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QSGShaderEffectNode to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject
from . import QSGGuiThreadShaderEffectManager, QSGVisitableNode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject, QRectF
  from . import QSGNodeVisitorEx
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSGNodeVisitorEx = WAIT['QSGNodeVisitorEx']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSGShaderEffectNode(QObject, QSGVisitableNode):
  """
  The cute side of Qt's QSGShaderEffectNode: a plain Python object standing
  in front of one C++ QSGShaderEffectNode.

  It is built on the cute 'QObject', as Qt's QSGShaderEffectNode is built on
  Qt's QObject, and has everything that class has. It is built on the cute
  'QSGVisitableNode' as well, as Qt's QSGShaderEffectNode is built on Qt's
  QSGVisitableNode too, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSGShaderEffectNode that has a ritual and that
  Python can call so far, 6 names in all: 'metaObject', 'tr',
  'updateNormalizedTextureSubRect', 'syncMaterial', 'accept',
  'textureChanged'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QSGShaderEffectNode::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QSGShaderEffectNode::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'QSGShaderEffectNode::~QSGShaderEffectNode()': the destructor:
    Python never removes a C++ QSGShaderEffectNode.

  What has no ritual
  ------------------

  2 of the 12 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QSGShaderEffectNode is created at the first use, not by
    'QSGShaderEffectNode(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSGShaderEffectNode.
  - Qt tells when it has removed the C++ QSGShaderEffectNode. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The enums Qt writes inside QSGShaderEffectNode, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class CullMode(CuteNum):
    """
    The enum 'QSGShaderEffectNode::CullMode' of Qt, with the 3 names Qt gives
    in it.
    """

    NoCulling = Kee[int](0)
    BackFaceCulling = Kee[int](1)
    FrontFaceCulling = Kee[int](2)

  class DirtyShaderFlag(CuteFlags):
    """
    The flags enum 'QSGShaderEffectNode::DirtyShaderFlag' of Qt, with the 6
    names Qt gives in it. Qt names the type of its combinations
    'QSGShaderEffectNode::DirtyShaderFlags'.
    """

    DirtyShaders = 0x1
    DirtyShaderConstant = 0x2
    DirtyShaderTexture = 0x4
    DirtyShaderGeometry = 0x8
    DirtyShaderMesh = 0x10
    DirtyShaderAll = 0xff

  DirtyShaderFlags = DirtyShaderFlag

  #  The classes Qt writes inside QSGShaderEffectNode, each a class in here
  #  as in C++.

  class ShaderData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSGShaderEffectNode::ShaderData: a plain Python
    object standing in front of one C++ QSGShaderEffectNode::ShaderData.

    C++ hands a QSGShaderEffectNode::ShaderData around as a copy, so every
    C++ QSGShaderEffectNode::ShaderData behind a cute one is Python's own: it
    is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QSGShaderEffectNode::ShaderData yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QSGShaderEffectNode::ShaderData that Python can read are attributes, 2 in
    all: 'hasShaderCode', 'shaderInfo'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSGShaderEffectNode::ShaderData::~ShaderData()': the destructor:
      Python removes its C++ QSGShaderEffectNode::ShaderData by it, and has
      no other use for it.
    - Qt's 'reads the data member QList<VariableData>
      QSGShaderEffectNode::ShaderData::varData': a list of
      'QSGShaderEffectNode::VariableData': names
      'QSGShaderEffectNode::VariableData', which stands beside this class
      inside 'QSGShaderEffectNode' and cannot be named from here.

    What to expect
    --------------

    - The C++ QSGShaderEffectNode::ShaderData is created at the first use,
      not by 'QSGShaderEffectNode::ShaderData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSGShaderEffectNode::ShaderData back gives a copy
      the ritual made for Python, in a new cute
      QSGShaderEffectNode::ShaderData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSGShaderEffectNode::ShaderData'

    #  Qt's '~QSGShaderEffectNode::ShaderData()'. Naming it makes this a
    #  value class: Python owns every C++ QSGShaderEffectNode::ShaderData
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN19QSGShaderEffectNode10ShaderDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSGShaderEffectNode::ShaderData, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    hasShaderCode = Field()
    shaderInfo = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @hasShaderCode.GET
    def _getHasShaderCode(self) -> bool:
      """
      Reads Qt's data member 'bool
      QSGShaderEffectNode::ShaderData::hasShaderCode'.
      """
      #  reads the data member bool
      #      QSGShaderEffectNode::ShaderData::hasShaderCode
      return self.uglySide.call(
          'ritual_get_19QSGShaderEffectNode10ShaderData13hasShaderCode',
      )

    @shaderInfo.GET
    def _getShaderInfo(self) -> QSGGuiThreadShaderEffectManager.ShaderInfo:
      """
      Reads Qt's data member 'QSGGuiThreadShaderEffectManager::ShaderInfo
      QSGShaderEffectNode::ShaderData::shaderInfo' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QSGShaderEffectNode::ShaderData. It keeps this object alive while it is
      held.
      """
      #  reads the data member QSGGuiThreadShaderEffectManager::ShaderInfo
      #      QSGShaderEffectNode::ShaderData::shaderInfo
      address = self.uglySide.call(
          'ritual_get_19QSGShaderEffectNode10ShaderData10shaderInfo',
      )
      return QSGGuiThreadShaderEffectManager.ShaderInfo._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @hasShaderCode.SET
    def _setHasShaderCode(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QSGShaderEffectNode::ShaderData::hasShaderCode'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('hasShaderCode', value, bool)
      #  writes the data member bool
      #      QSGShaderEffectNode::ShaderData::hasShaderCode
      self.uglySide.call(
          'ritual_set_19QSGShaderEffectNode10ShaderData13hasShaderCode',
          value,
      )

    @shaderInfo.SET
    def _setShaderInfo(
        self,
        value: QSGGuiThreadShaderEffectManager.ShaderInfo,
    ) -> None:
      """
      Writes Qt's data member 'QSGGuiThreadShaderEffectManager::ShaderInfo
      QSGShaderEffectNode::ShaderData::shaderInfo'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QSGGuiThreadShaderEffectManager.ShaderInfo):
        raise TypeException(
            'shaderInfo', value, QSGGuiThreadShaderEffectManager.ShaderInfo)
      #  writes the data member QSGGuiThreadShaderEffectManager::ShaderInfo
      #      QSGShaderEffectNode::ShaderData::shaderInfo
      self.uglySide.call(
          'ritual_set_19QSGShaderEffectNode10ShaderData10shaderInfo',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ShaderData:
      """
      Gives a new QSGShaderEffectNode::ShaderData made by Qt's copy
      constructor: a C++ QSGShaderEffectNode::ShaderData of its own, which
      Python owns, holding what this one holds.
      """
      return QSGShaderEffectNode.ShaderData(self)

    def __deepcopy__(self, memo: dict) -> ShaderData:
      """As '__copy__': C++ copies a QSGShaderEffectNode::ShaderData whole."""
      return QSGShaderEffectNode.ShaderData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSGShaderEffectNode::ShaderData::ShaderData()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgshadereffectnode-shaderdata.html#ShaderData
      """
      #  QSGShaderEffectNode::ShaderData::ShaderData()
      self._noteCreation(
          QSGShaderEffectNode.ShaderData, lambda: Rituals.callFrom(
              'QtQuick', 'ritual_ZN19QSGShaderEffectNode10ShaderDataC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QSGShaderEffectNode.ShaderData) -> None:
      """
      Notes what was given, for Qt's
      'QSGShaderEffectNode::ShaderData::ShaderData(const
      QSGShaderEffectNode::ShaderData &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgshadereffectnode-shaderdata.html#ShaderData

      Parameters
      ----------

      other : QSGShaderEffectNode.ShaderData
        Passed on as a value: Qt reads the C++
        QSGShaderEffectNode::ShaderData, which stays Python's own.
      """
      #  QSGShaderEffectNode::ShaderData::ShaderData(const
      #      QSGShaderEffectNode::ShaderData &other)
      self._noteCreation(
          QSGShaderEffectNode.ShaderData, lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN19QSGShaderEffectNode10ShaderDataC1ERKS0_',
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

  class SyncData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSGShaderEffectNode::SyncData: a plain Python
    object standing in front of one C++ QSGShaderEffectNode::SyncData.

    C++ hands a QSGShaderEffectNode::SyncData around as a copy, so every C++
    QSGShaderEffectNode::SyncData behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QSGShaderEffectNode::SyncData yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QSGShaderEffectNode::SyncData that Python can read are attributes, 5 in
    all: 'blending', 'vertex', 'fragment', 'materialTypeCacheKey',
    'viewCount'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSGShaderEffectNode::SyncData::~SyncData()': the destructor:
      Python removes its C++ QSGShaderEffectNode::SyncData by it, and has no
      other use for it.
    - Qt's 'reads the data member DirtyShaderFlags
      QSGShaderEffectNode::SyncData::dirty': gives the enum
      'QSGShaderEffectNode::DirtyShaderFlag', whose class cannot be named
      here.
    - Qt's 'reads the data member CullMode
      QSGShaderEffectNode::SyncData::cullMode': gives the enum
      'QSGShaderEffectNode::CullMode', whose class cannot be named here.
    - Qt's 'writes the data member void *
      QSGShaderEffectNode::SyncData::materialTypeCacheKey': a data member of
      a type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QSGShaderEffectNode::SyncData is created at the first use, not
      by 'QSGShaderEffectNode::SyncData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSGShaderEffectNode::SyncData back gives a copy the
      ritual made for Python, in a new cute QSGShaderEffectNode::SyncData.
    """

    #  The classes Qt writes inside QSGShaderEffectNode::SyncData, each a
    #  class in here as in C++.

    class ShaderSyncData(CuteMixin, metaclass=MetaCute):
      """
      The cute side of Qt's QSGShaderEffectNode::SyncData::ShaderSyncData: a
      plain Python object standing in front of one C++
      QSGShaderEffectNode::SyncData::ShaderSyncData.

      C++ hands a QSGShaderEffectNode::SyncData::ShaderSyncData around as a
      copy, so every C++ QSGShaderEffectNode::SyncData::ShaderSyncData behind
      a cute one is Python's own: it is removed, by the ritual named in
      '__delete_ritual__', when the cute object goes.

      What exists
      -----------

      No function of Qt's QSGShaderEffectNode::SyncData::ShaderSyncData yet.
      It can be made from Python, in 2 ways; see '__init__'. The data members
      of Qt's QSGShaderEffectNode::SyncData::ShaderSyncData that Python can
      read are attributes, 2 in all: 'dirtyConstants', 'dirtyTextures'; see
      the section 'NAMESPACE'.

      What has a ritual and is left out, and why
      ------------------------------------------

      - Qt's
        'QSGShaderEffectNode::SyncData::ShaderSyncData::~ShaderSyncData()':
        the destructor: Python removes its C++
        QSGShaderEffectNode::SyncData::ShaderSyncData by it, and has no other
        use for it.
      - Qt's 'reads the data member const ShaderData *
        QSGShaderEffectNode::SyncData::ShaderSyncData::shader': gives
        'QSGShaderEffectNode::ShaderData', which stands beside this class
        inside 'QSGShaderEffectNode' and cannot be named from here.
      - Qt's 'writes the data member const QSet<int> *
        QSGShaderEffectNode::SyncData::ShaderSyncData::dirtyConstants': a
        data member of a type Python has no way to hand over yet.
      - Qt's 'writes the data member const QSet<int> *
        QSGShaderEffectNode::SyncData::ShaderSyncData::dirtyTextures': a data
        member of a type Python has no way to hand over yet.

      What to expect
      --------------

      - The C++ QSGShaderEffectNode::SyncData::ShaderSyncData is created at
        the first use, not by
        'QSGShaderEffectNode::SyncData::ShaderSyncData(...)'.
      - A wrong argument is refused in Python, with 'DispatchException', and
        never reaches C++.
      - None is taken wherever Qt takes an object by its address, or text as
        C has it, and is passed on as nothing. Whether Qt can do with nothing
        there is as in C++.
      - A function giving a QSGShaderEffectNode::SyncData::ShaderSyncData
        back gives a copy the ritual made for Python, in a new cute
        QSGShaderEffectNode::SyncData::ShaderSyncData.
      """

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      #  Class Variables
      #  The class of Qt this class stands for.
      __qt_class__ = 'QSGShaderEffectNode::SyncData::ShaderSyncData'

      #  Qt's '~QSGShaderEffectNode::SyncData::ShaderSyncData()'. Naming it
      #  makes this a value class: Python owns every C++
      #  QSGShaderEffectNode::SyncData::ShaderSyncData behind a cute one, and
      #  removes it by this ritual.
      __delete_ritual__ = (
          'ritual_ZN19QSGShaderEffectNode8SyncData14ShaderSyncDataD1Ev')

      #  Fallback Variables

      #  Private Variables

      #  Public Variables
      #  The data members of Qt's
      #  QSGShaderEffectNode::SyncData::ShaderSyncData, each read and written
      #  by rituals of its own. A member that is a value of a class is read
      #  in place: what reading it gives stands for the member itself, so a
      #  change made through it changes this object, as in C++. One that
      #  cannot be changed has no function writing it, and writing it is
      #  refused.
      dirtyConstants = Field()
      dirtyTextures = Field()

      #  Virtual Variables

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @dirtyConstants.GET
      def _getDirtyConstants(self) -> Optional[int]:
        """
        Reads Qt's data member 'const QSet<int> *
        QSGShaderEffectNode::SyncData::ShaderSyncData::dirtyConstants'.
        """
        #  reads the data member const QSet<int> *
        #      QSGShaderEffectNode::SyncData::ShaderSyncData::dirtyConstants
        return self.uglySide.call(
            'ritual_get_19QSGShaderEffectNode8SyncData14ShaderSyncData14dir'
            'tyConstants',
        )

      @dirtyTextures.GET
      def _getDirtyTextures(self) -> Optional[int]:
        """
        Reads Qt's data member 'const QSet<int> *
        QSGShaderEffectNode::SyncData::ShaderSyncData::dirtyTextures'.
        """
        #  reads the data member const QSet<int> *
        #      QSGShaderEffectNode::SyncData::ShaderSyncData::dirtyTextures
        return self.uglySide.call(
            'ritual_get_19QSGShaderEffectNode8SyncData14ShaderSyncData13dir'
            'tyTextures',
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      def __copy__(self) -> ShaderSyncData:
        """
        Gives a new QSGShaderEffectNode::SyncData::ShaderSyncData made by
        Qt's copy constructor: a C++
        QSGShaderEffectNode::SyncData::ShaderSyncData of its own, which
        Python owns, holding what this one holds.
        """
        return QSGShaderEffectNode.SyncData.ShaderSyncData(self)

      def __deepcopy__(self, memo: dict) -> ShaderSyncData:
        """As '__copy__': C++ copies a QSGShaderEffectNode::SyncData::ShaderSyncData whole."""
        return QSGShaderEffectNode.SyncData.ShaderSyncData(self)

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @overload()
      def __init__(self) -> None:
        """
        Notes what was given, for Qt's
        'QSGShaderEffectNode::SyncData::ShaderSyncData::ShaderSyncData()',
        which is called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qsgshadereffectnode-syncdata-shadersyncdata.html
        """
        #  QSGShaderEffectNode::SyncData::ShaderSyncData::ShaderSyncData()
        self._noteCreation(
            QSGShaderEffectNode.SyncData.ShaderSyncData,
            lambda: Rituals.callFrom(
                'QtQuick',
                'ritual_ZN19QSGShaderEffectNode8SyncData14ShaderSyncDataC1E'
                'v',
            ))

      @overload(THIS)
      def __init__(
          self,
          other: QSGShaderEffectNode.SyncData.ShaderSyncData,
      ) -> None:
        """
        Notes what was given, for Qt's
        'QSGShaderEffectNode::SyncData::ShaderSyncData::ShaderSyncData(const
        QSGShaderEffectNode::SyncData::ShaderSyncData &other)', which is
        called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qsgshadereffectnode-syncdata-shadersyncdata.html

        Parameters
        ----------

        other : QSGShaderEffectNode.SyncData.ShaderSyncData
          Passed on as a value: Qt reads the C++
          QSGShaderEffectNode::SyncData::ShaderSyncData, which stays Python's
          own.
        """
        #  QSGShaderEffectNode::SyncData::ShaderSyncData::ShaderSyncData(
        #      const QSGShaderEffectNode::SyncData::ShaderSyncData &other)
        self._noteCreation(
            QSGShaderEffectNode.SyncData.ShaderSyncData,
            lambda: Rituals.callFrom(
                'QtQuick',
                'ritual_ZN19QSGShaderEffectNode8SyncData14ShaderSyncDataC1E'
                'RKS1_',
                self._valueOf(other),
            ))

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSGShaderEffectNode::SyncData'

    #  Qt's '~QSGShaderEffectNode::SyncData()'. Naming it makes this a value
    #  class: Python owns every C++ QSGShaderEffectNode::SyncData behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN19QSGShaderEffectNode8SyncDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSGShaderEffectNode::SyncData, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    blending = Field()
    vertex = Field()
    fragment = Field()
    materialTypeCacheKey = Field()
    viewCount = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @blending.GET
    def _getBlending(self) -> bool:
      """
      Reads Qt's data member 'bool QSGShaderEffectNode::SyncData::blending'.
      """
      #  reads the data member bool QSGShaderEffectNode::SyncData::blending
      return self.uglySide.call(
          'ritual_get_19QSGShaderEffectNode8SyncData8blending',
      )

    @vertex.GET
    def _getVertex(self) -> ShaderSyncData:
      """
      Reads Qt's data member 'QSGShaderEffectNode::SyncData::ShaderSyncData
      QSGShaderEffectNode::SyncData::vertex' in place: what it gives stands
      for the member itself, and a change made through it changes this
      QSGShaderEffectNode::SyncData. It keeps this object alive while it is
      held.
      """
      #  reads the data member ShaderSyncData
      #      QSGShaderEffectNode::SyncData::vertex
      address = self.uglySide.call(
          'ritual_get_19QSGShaderEffectNode8SyncData6vertex',
      )
      return QSGShaderEffectNode.SyncData.ShaderSyncData._cuteInside(address, self)

    @fragment.GET
    def _getFragment(self) -> ShaderSyncData:
      """
      Reads Qt's data member 'QSGShaderEffectNode::SyncData::ShaderSyncData
      QSGShaderEffectNode::SyncData::fragment' in place: what it gives stands
      for the member itself, and a change made through it changes this
      QSGShaderEffectNode::SyncData. It keeps this object alive while it is
      held.
      """
      #  reads the data member ShaderSyncData
      #      QSGShaderEffectNode::SyncData::fragment
      address = self.uglySide.call(
          'ritual_get_19QSGShaderEffectNode8SyncData8fragment',
      )
      return QSGShaderEffectNode.SyncData.ShaderSyncData._cuteInside(address, self)

    @materialTypeCacheKey.GET
    def _getMaterialTypeCacheKey(self) -> Optional[int]:
      """
      Reads Qt's data member 'void *
      QSGShaderEffectNode::SyncData::materialTypeCacheKey'.
      """
      #  reads the data member void *
      #      QSGShaderEffectNode::SyncData::materialTypeCacheKey
      return self.uglySide.call(
          'ritual_get_19QSGShaderEffectNode8SyncData20materialTypeCacheKey',
      )

    @viewCount.GET
    def _getViewCount(self) -> int:
      """
      Reads Qt's data member 'qint8
      QSGShaderEffectNode::SyncData::viewCount'.
      """
      #  reads the data member qint8 QSGShaderEffectNode::SyncData::viewCount
      return self.uglySide.call(
          'ritual_get_19QSGShaderEffectNode8SyncData9viewCount',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @blending.SET
    def _setBlending(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool QSGShaderEffectNode::SyncData::blending'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('blending', value, bool)
      #  writes the data member bool QSGShaderEffectNode::SyncData::blending
      self.uglySide.call(
          'ritual_set_19QSGShaderEffectNode8SyncData8blending', value,
      )

    @vertex.SET
    def _setVertex(self, value: ShaderSyncData) -> None:
      """
      Writes Qt's data member 'QSGShaderEffectNode::SyncData::ShaderSyncData
      QSGShaderEffectNode::SyncData::vertex'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, QSGShaderEffectNode.SyncData.ShaderSyncData):
        raise TypeException(
            'vertex', value, QSGShaderEffectNode.SyncData.ShaderSyncData)
      #  writes the data member ShaderSyncData
      #      QSGShaderEffectNode::SyncData::vertex
      self.uglySide.call(
          'ritual_set_19QSGShaderEffectNode8SyncData6vertex',
          self._valueOf(value),
      )

    @fragment.SET
    def _setFragment(self, value: ShaderSyncData) -> None:
      """
      Writes Qt's data member 'QSGShaderEffectNode::SyncData::ShaderSyncData
      QSGShaderEffectNode::SyncData::fragment'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, QSGShaderEffectNode.SyncData.ShaderSyncData):
        raise TypeException(
            'fragment', value, QSGShaderEffectNode.SyncData.ShaderSyncData)
      #  writes the data member ShaderSyncData
      #      QSGShaderEffectNode::SyncData::fragment
      self.uglySide.call(
          'ritual_set_19QSGShaderEffectNode8SyncData8fragment',
          self._valueOf(value),
      )

    @viewCount.SET
    def _setViewCount(self, value: int) -> None:
      """
      Writes Qt's data member 'qint8
      QSGShaderEffectNode::SyncData::viewCount'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('viewCount', value, int)
      #  writes the data member qint8
      #      QSGShaderEffectNode::SyncData::viewCount
      self.uglySide.call(
          'ritual_set_19QSGShaderEffectNode8SyncData9viewCount', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> SyncData:
      """
      Gives a new QSGShaderEffectNode::SyncData made by Qt's copy
      constructor: a C++ QSGShaderEffectNode::SyncData of its own, which
      Python owns, holding what this one holds.
      """
      return QSGShaderEffectNode.SyncData(self)

    def __deepcopy__(self, memo: dict) -> SyncData:
      """As '__copy__': C++ copies a QSGShaderEffectNode::SyncData whole."""
      return QSGShaderEffectNode.SyncData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSGShaderEffectNode::SyncData::SyncData()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgshadereffectnode-syncdata.html#SyncData
      """
      #  QSGShaderEffectNode::SyncData::SyncData()
      self._noteCreation(
          QSGShaderEffectNode.SyncData, lambda: Rituals.callFrom(
              'QtQuick', 'ritual_ZN19QSGShaderEffectNode8SyncDataC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QSGShaderEffectNode.SyncData) -> None:
      """
      Notes what was given, for Qt's
      'QSGShaderEffectNode::SyncData::SyncData(const
      QSGShaderEffectNode::SyncData &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgshadereffectnode-syncdata.html#SyncData

      Parameters
      ----------

      other : QSGShaderEffectNode.SyncData
        Passed on as a value: Qt reads the C++ QSGShaderEffectNode::SyncData,
        which stays Python's own.
      """
      #  QSGShaderEffectNode::SyncData::SyncData(const
      #      QSGShaderEffectNode::SyncData &other)
      self._noteCreation(
          QSGShaderEffectNode.SyncData, lambda: Rituals.callFrom(
              'QtQuick', 'ritual_ZN19QSGShaderEffectNode8SyncDataC1ERKS0_',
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

  class VariableData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSGShaderEffectNode::VariableData: a plain Python
    object standing in front of one C++ QSGShaderEffectNode::VariableData.

    C++ hands a QSGShaderEffectNode::VariableData around as a copy, so every
    C++ QSGShaderEffectNode::VariableData behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QSGShaderEffectNode::VariableData yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QSGShaderEffectNode::VariableData that Python can read are attributes, 3
    in all: 'value', 'specialType', 'propertyIndex'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSGShaderEffectNode::VariableData::~VariableData()': the
      destructor: Python removes its C++ QSGShaderEffectNode::VariableData by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QSGShaderEffectNode::VariableData is created at the first use,
      not by 'QSGShaderEffectNode::VariableData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSGShaderEffectNode::VariableData back gives a copy
      the ritual made for Python, in a new cute
      QSGShaderEffectNode::VariableData.
    """

    #  The enums Qt writes inside QSGShaderEffectNode::VariableData, each a
    #  class in here as in C++, and the names Qt has for the combinations of
    #  its flags enums.

    class SpecialType(CuteNum):
      """
      The enum 'QSGShaderEffectNode::VariableData::SpecialType' of Qt, with
      the 6 names Qt gives in it.
      """

      NULL = Kee[int](0)
      Unused = Kee[int](1)
      Source = Kee[int](2)
      SubRect = Kee[int](3)
      Opacity = Kee[int](4)
      Matrix = Kee[int](5)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSGShaderEffectNode::VariableData'

    #  Qt's '~QSGShaderEffectNode::VariableData()'. Naming it makes this a
    #  value class: Python owns every C++ QSGShaderEffectNode::VariableData
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN19QSGShaderEffectNode12VariableDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSGShaderEffectNode::VariableData, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    value = Field()
    specialType = Field()
    propertyIndex = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @value.GET
    def _getValue(self) -> QVariant:
      """
      Reads Qt's data member 'QVariant
      QSGShaderEffectNode::VariableData::value' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QSGShaderEffectNode::VariableData. It keeps this object alive while it
      is held.
      """
      #  reads the data member QVariant
      #      QSGShaderEffectNode::VariableData::value
      address = self.uglySide.call(
          'ritual_get_19QSGShaderEffectNode12VariableData5value',
      )
      from ..QtCore import QVariant
      return QVariant._cuteInside(address, self)

    @specialType.GET
    def _getSpecialType(self) -> SpecialType:
      """
      Reads Qt's data member 'QSGShaderEffectNode::VariableData::SpecialType
      QSGShaderEffectNode::VariableData::specialType'.
      """
      #  reads the data member SpecialType
      #      QSGShaderEffectNode::VariableData::specialType
      return QSGShaderEffectNode.VariableData.SpecialType(self.uglySide.call(
          'ritual_get_19QSGShaderEffectNode12VariableData11specialType',
      ))

    @propertyIndex.GET
    def _getPropertyIndex(self) -> int:
      """
      Reads Qt's data member 'int
      QSGShaderEffectNode::VariableData::propertyIndex'.
      """
      #  reads the data member int
      #      QSGShaderEffectNode::VariableData::propertyIndex
      return self.uglySide.call(
          'ritual_get_19QSGShaderEffectNode12VariableData13propertyIndex',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @value.SET
    def _setValue(self, value: QVariant) -> None:
      """
      Writes Qt's data member 'QVariant
      QSGShaderEffectNode::VariableData::value'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtCore import QVariant
      if not isinstance(value, QVariant):
        raise TypeException('value', value, QVariant)
      #  writes the data member QVariant
      #      QSGShaderEffectNode::VariableData::value
      self.uglySide.call(
          'ritual_set_19QSGShaderEffectNode12VariableData5value',
          self._valueOf(value),
      )

    @specialType.SET
    def _setSpecialType(self, value: SpecialType) -> None:
      """
      Writes Qt's data member 'QSGShaderEffectNode::VariableData::SpecialType
      QSGShaderEffectNode::VariableData::specialType'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QSGShaderEffectNode.VariableData.SpecialType):
        raise TypeException(
            'specialType', value, QSGShaderEffectNode.VariableData.SpecialType)
      #  writes the data member SpecialType
      #      QSGShaderEffectNode::VariableData::specialType
      self.uglySide.call(
          'ritual_set_19QSGShaderEffectNode12VariableData11specialType',
          value.value,
      )

    @propertyIndex.SET
    def _setPropertyIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSGShaderEffectNode::VariableData::propertyIndex'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('propertyIndex', value, int)
      #  writes the data member int
      #      QSGShaderEffectNode::VariableData::propertyIndex
      self.uglySide.call(
          'ritual_set_19QSGShaderEffectNode12VariableData13propertyIndex',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> VariableData:
      """
      Gives a new QSGShaderEffectNode::VariableData made by Qt's copy
      constructor: a C++ QSGShaderEffectNode::VariableData of its own, which
      Python owns, holding what this one holds.
      """
      return QSGShaderEffectNode.VariableData(self)

    def __deepcopy__(self, memo: dict) -> VariableData:
      """As '__copy__': C++ copies a QSGShaderEffectNode::VariableData whole."""
      return QSGShaderEffectNode.VariableData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSGShaderEffectNode::VariableData::VariableData()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgshadereffectnode-variabledata.html
      """
      #  QSGShaderEffectNode::VariableData::VariableData()
      self._noteCreation(
          QSGShaderEffectNode.VariableData, lambda: Rituals.callFrom(
              'QtQuick', 'ritual_ZN19QSGShaderEffectNode12VariableDataC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QSGShaderEffectNode.VariableData) -> None:
      """
      Notes what was given, for Qt's
      'QSGShaderEffectNode::VariableData::VariableData(const
      QSGShaderEffectNode::VariableData &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgshadereffectnode-variabledata.html

      Parameters
      ----------

      other : QSGShaderEffectNode.VariableData
        Passed on as a value: Qt reads the C++
        QSGShaderEffectNode::VariableData, which stays Python's own.
      """
      #  QSGShaderEffectNode::VariableData::VariableData(const
      #      QSGShaderEffectNode::VariableData &other)
      self._noteCreation(
          QSGShaderEffectNode.VariableData, lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN19QSGShaderEffectNode12VariableDataC1ERKS0_',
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

  #  Qt's 'QList<QSGShaderEffectNode::VariableData>': the list of
  #  QSGShaderEffectNode::VariableData, which 'QList[VariableData]' gives. It
  #  is made here, so that there is one as soon as there can be a
  #  QSGShaderEffectNode::VariableData.
  QList.createSpecialization(
      VariableData, 'value',
      make='ritual_list_make_QSGShaderEffectNode__VariableData',
      add='ritual_list_add_QSGShaderEffectNode__VariableData',
      size='ritual_list_size_QSGShaderEffectNode__VariableData',
      at='ritual_list_at_QSGShaderEffectNode__VariableData',
      drop='ritual_list_drop_QSGShaderEffectNode__VariableData',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QSGShaderEffectNode::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgshadereffectnode.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QSGShaderEffectNode::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuick', 'ritual_ZN19QSGShaderEffectNode2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGShaderEffectNode'
  #  The signals Qt declares in QSGShaderEffectNode, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('textureChanged',)

  #  Qt's QSGShaderEffectNode is built on more than one class. The part of a
  #  C++ QSGShaderEffectNode that belongs to a class after the first begins
  #  somewhere inside the object, and the ritual named for that class gives
  #  where; see 'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'QSGVisitableNode': 'ritual_cast_QSGShaderEffectNode_QSGVisitableNode',
  }

  #  A C++ QSGShaderEffectNode Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSGShaderEffectNode'

  #  The functions Qt calls itself that QSGShaderEffectNode is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'updateNormalizedTextureSubRect': (
          ('_ZN19QSGShaderEffectNode30updateNormalizedTextureSubRectEb',
           ('address', 'value', 'QtCore:QRectF'),
           (
               ('bool', 'number', ''),
           )),
      ),
      'syncMaterial': (
          ('_ZN19QSGShaderEffectNode12syncMaterialEPNS_8SyncDataE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'QtQuick:QSGShaderEffectNode.SyncData'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QSGShaderEffectNode::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgshadereffectnode.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QSGShaderEffectNode::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK19QSGShaderEffectNode10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
    Notes what was given, for Qt's
    'QSGShaderEffectNode::QSGShaderEffectNode()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgshadereffectnode.html#QSGShaderEffectNode
    """
    #  QSGShaderEffectNode::QSGShaderEffectNode()
    self._noteCreation(QSGShaderEffectNode, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN19QSGShaderEffectNodeC1Ev',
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

  @overload(bool)
  @abstract
  def updateNormalizedTextureSubRect(
      self,
      supportsAtlasTextures: bool,
  ) -> QRectF:
    """
    Qt's 'QRectF QSGShaderEffectNode::updateNormalizedTextureSubRect(bool
    supportsAtlasTextures)', an abstract method: a class built on
    QSGShaderEffectNode writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgshadereffectnode.html

    Parameters
    ----------

    supportsAtlasTextures : bool
      Passed on as it is.

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """

  @overload(SyncData)
  @overload(NoneType)
  @abstract
  def syncMaterial(self, syncData: Optional[SyncData]) -> None:
    """
    Qt's 'void QSGShaderEffectNode::syncMaterial(SyncData *syncData)', an
    abstract method: a class built on QSGShaderEffectNode writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgshadereffectnode.html#syncMaterial

    Parameters
    ----------

    syncData : Optional[SyncData]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(QSGNodeVisitorEx)
  @overload(NoneType)
  def accept(self, visitor: Optional[QSGNodeVisitorEx]) -> None:
    """
    Calls Qt's 'void QSGShaderEffectNode::accept(QSGNodeVisitorEx *visitor)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgshadereffectnode.html#accept

    Parameters
    ----------

    visitor : Optional[QSGNodeVisitorEx]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGShaderEffectNode::accept(QSGNodeVisitorEx *visitor)
    ritual = 'ritual_ZN19QSGShaderEffectNode6acceptEP16QSGNodeVisitorEx'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QSGShaderEffectNode6acceptEP16QSGNodeVisitorEx')
    self.uglySide.call(ritual, self._addressOf(visitor))

  def textureChanged(self) -> None:
    """
    Calls Qt's 'void QSGShaderEffectNode::textureChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgshadereffectnode.html#textureChanged
    """
    #  void QSGShaderEffectNode::textureChanged()
    self.uglySide.call('ritual_ZN19QSGShaderEffectNode14textureChangedEv')
