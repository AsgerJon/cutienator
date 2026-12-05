"""
QSSGGlobalRenderNodeData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderdata_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGGlobalRenderNodeData to be private: it declares the class in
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

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QThreadPool
  from ..QtGui import QMatrix4x4
  from . import QSSGRenderNode, QSSGRenderRoot
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSSGRenderNode = WAIT['QSSGRenderNode']
  QSSGRenderRoot = WAIT['QSSGRenderRoot']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGGlobalRenderNodeData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGGlobalRenderNodeData: a plain Python object
  standing in front of one C++ QSSGGlobalRenderNodeData.

  What exists
  -----------

  Every function of Qt's QSSGGlobalRenderNodeData that has a ritual and that
  Python can call so far, 13 names in all: 'reindex', 'invalidate',
  'version', 'stateGeneration', 'bumpStateGeneration', 'nodeCount',
  'storageSize', 'getGlobalTransform', 'getGlobalOpacity',
  'getInstanceTransforms', 'threadPool', 'collectNodes', 'updateGlobalState'.
  It can be made from Python, in 1 way; see '__init__'. The data members of
  Qt's QSSGGlobalRenderNodeData that Python can read are attributes, 5 in
  all: 'm_rootNode', 'm_size', 'm_nodeCount', 'm_version',
  'm_stateGeneration'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGGlobalRenderNodeData::~QSSGGlobalRenderNodeData()': the
    destructor: Python never removes a C++ QSSGGlobalRenderNodeData.
  - Qt's 'QMatrix4x4
    QSSGGlobalRenderNodeData::getGlobalTransform(QSSGRenderNodeHandle h,
    const QMatrix4x4 &defaultValue) const': takes a type Python has no way to
    hand over yet.
  - Qt's 'QMatrix4x4
    QSSGGlobalRenderNodeData::getGlobalTransform(QSSGRenderNodeHandle h)
    const': takes a type Python has no way to hand over yet.
  - Qt's 'float
    QSSGGlobalRenderNodeData::getGlobalOpacity(QSSGRenderNodeHandle h, float
    defaultValue) const': takes a type Python has no way to hand over yet.
  - Qt's 'InstanceTransforms
    QSSGGlobalRenderNodeData::getInstanceTransforms(QSSGRenderNodeHandle h)
    const': takes a type Python has no way to hand over yet.
  - Qt's 'LayerNodeView
    QSSGGlobalRenderNodeData::getLayerNodeView(QSSGRenderLayerHandle h)
    const': takes a type Python has no way to hand over yet.
  - Qt's 'LayerNodeView QSSGGlobalRenderNodeData::getLayerNodeView(const
    QSSGRenderLayer &layer) const': gives a type Python has no way to take
    yet.

  What has no ritual
  ------------------

  4 of the 25 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QSSGGlobalRenderNodeData is created at the first use, not by
    'QSSGGlobalRenderNodeData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSSGGlobalRenderNodeData.
  - Each name of Qt's QSSGGlobalRenderNodeData that has no cute function yet,
    'getLayerNodeView', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  #  The classes Qt writes inside QSSGGlobalRenderNodeData, each a class in
  #  here as in C++.

  class InstanceTransforms(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGGlobalRenderNodeData::InstanceTransforms: a
    plain Python object standing in front of one C++
    QSSGGlobalRenderNodeData::InstanceTransforms.

    C++ hands a QSSGGlobalRenderNodeData::InstanceTransforms around as a
    copy, so every C++ QSSGGlobalRenderNodeData::InstanceTransforms behind a
    cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QSSGGlobalRenderNodeData::InstanceTransforms yet. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QSSGGlobalRenderNodeData::InstanceTransforms that Python can read
    are attributes, 2 in all: 'local', 'global_'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QSSGGlobalRenderNodeData::InstanceTransforms::~InstanceTransforms()':
      the destructor: Python removes its C++
      QSSGGlobalRenderNodeData::InstanceTransforms by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ QSSGGlobalRenderNodeData::InstanceTransforms is created at the
      first use, not by 'QSSGGlobalRenderNodeData::InstanceTransforms(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGGlobalRenderNodeData::InstanceTransforms back
      gives a copy the ritual made for Python, in a new cute
      QSSGGlobalRenderNodeData::InstanceTransforms.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGGlobalRenderNodeData::InstanceTransforms'

    #  Qt's '~QSSGGlobalRenderNodeData::InstanceTransforms()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QSSGGlobalRenderNodeData::InstanceTransforms behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN24QSSGGlobalRenderNodeData18InstanceTransformsD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGGlobalRenderNodeData::InstanceTransforms,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    local = Field()
    global_ = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @local.GET
    def _getLocal(self) -> QMatrix4x4:
      """
      Reads Qt's data member 'QMatrix4x4
      QSSGGlobalRenderNodeData::InstanceTransforms::local' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QSSGGlobalRenderNodeData::InstanceTransforms. It keeps
      this object alive while it is held.
      """
      #  reads the data member QMatrix4x4
      #      QSSGGlobalRenderNodeData::InstanceTransforms::local
      address = self.uglySide.call(
          'ritual_get_24QSSGGlobalRenderNodeData18InstanceTransforms5local',
      )
      from ..QtGui import QMatrix4x4
      return QMatrix4x4._cuteInside(address, self)

    @global_.GET
    def _getGlobal_(self) -> QMatrix4x4:
      """
      Reads Qt's data member 'QMatrix4x4
      QSSGGlobalRenderNodeData::InstanceTransforms::global' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QSSGGlobalRenderNodeData::InstanceTransforms. It keeps
      this object alive while it is held.
      """
      #  reads the data member QMatrix4x4
      #      QSSGGlobalRenderNodeData::InstanceTransforms::global
      address = self.uglySide.call(
          'ritual_get_24QSSGGlobalRenderNodeData18InstanceTransforms6global',
      )
      from ..QtGui import QMatrix4x4
      return QMatrix4x4._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @local.SET
    def _setLocal(self, value: QMatrix4x4) -> None:
      """
      Writes Qt's data member 'QMatrix4x4
      QSSGGlobalRenderNodeData::InstanceTransforms::local'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QMatrix4x4
      if not isinstance(value, QMatrix4x4):
        raise TypeException('local', value, QMatrix4x4)
      #  writes the data member QMatrix4x4
      #      QSSGGlobalRenderNodeData::InstanceTransforms::local
      self.uglySide.call(
          'ritual_set_24QSSGGlobalRenderNodeData18InstanceTransforms5local',
          self._valueOf(value),
      )

    @global_.SET
    def _setGlobal_(self, value: QMatrix4x4) -> None:
      """
      Writes Qt's data member 'QMatrix4x4
      QSSGGlobalRenderNodeData::InstanceTransforms::global'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QMatrix4x4
      if not isinstance(value, QMatrix4x4):
        raise TypeException('global_', value, QMatrix4x4)
      #  writes the data member QMatrix4x4
      #      QSSGGlobalRenderNodeData::InstanceTransforms::global
      self.uglySide.call(
          'ritual_set_24QSSGGlobalRenderNodeData18InstanceTransforms6global',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> InstanceTransforms:
      """
      Gives a new QSSGGlobalRenderNodeData::InstanceTransforms made by Qt's
      copy constructor: a C++ QSSGGlobalRenderNodeData::InstanceTransforms of
      its own, which Python owns, holding what this one holds.
      """
      return QSSGGlobalRenderNodeData.InstanceTransforms(self)

    def __deepcopy__(self, memo: dict) -> InstanceTransforms:
      """As '__copy__': C++ copies a QSSGGlobalRenderNodeData::InstanceTransforms whole."""
      return QSSGGlobalRenderNodeData.InstanceTransforms(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGGlobalRenderNodeData::InstanceTransforms::InstanceTransforms()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgglobalrendernodedata-instancetransforms.html
      """
      #  QSSGGlobalRenderNodeData::InstanceTransforms::InstanceTransforms()
      self._noteCreation(
          QSSGGlobalRenderNodeData.InstanceTransforms,
          lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN24QSSGGlobalRenderNodeData18InstanceTransformsC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QSSGGlobalRenderNodeData.InstanceTransforms,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QSSGGlobalRenderNodeData::InstanceTransforms::InstanceTransforms(const
      QSSGGlobalRenderNodeData::InstanceTransforms &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgglobalrendernodedata-instancetransforms.html

      Parameters
      ----------

      other : QSSGGlobalRenderNodeData.InstanceTransforms
        Passed on as a value: Qt reads the C++
        QSSGGlobalRenderNodeData::InstanceTransforms, which stays Python's
        own.
      """
      #  QSSGGlobalRenderNodeData::InstanceTransforms::
      #      InstanceTransforms(const
      #      QSSGGlobalRenderNodeData::InstanceTransforms &other)
      self._noteCreation(
          QSSGGlobalRenderNodeData.InstanceTransforms,
          lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN24QSSGGlobalRenderNodeData18InstanceTransformsC1ERK'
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

  class LayerNodeSection(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGGlobalRenderNodeData::LayerNodeSection: a plain
    Python object standing in front of one C++
    QSSGGlobalRenderNodeData::LayerNodeSection.

    C++ hands a QSSGGlobalRenderNodeData::LayerNodeSection around as a copy,
    so every C++ QSSGGlobalRenderNodeData::LayerNodeSection behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QSSGGlobalRenderNodeData::LayerNodeSection yet. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QSSGGlobalRenderNodeData::LayerNodeSection that Python can read are
    attributes, 2 in all: 'offset', 'size'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGGlobalRenderNodeData::LayerNodeSection::~LayerNodeSection()':
      the destructor: Python removes its C++
      QSSGGlobalRenderNodeData::LayerNodeSection by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QSSGGlobalRenderNodeData::LayerNodeSection is created at the
      first use, not by 'QSSGGlobalRenderNodeData::LayerNodeSection(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGGlobalRenderNodeData::LayerNodeSection back
      gives a copy the ritual made for Python, in a new cute
      QSSGGlobalRenderNodeData::LayerNodeSection.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGGlobalRenderNodeData::LayerNodeSection'

    #  Qt's '~QSSGGlobalRenderNodeData::LayerNodeSection()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QSSGGlobalRenderNodeData::LayerNodeSection behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN24QSSGGlobalRenderNodeData16LayerNodeSectionD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGGlobalRenderNodeData::LayerNodeSection,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    offset = Field()
    size = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @offset.GET
    def _getOffset(self) -> int:
      """
      Reads Qt's data member 'size_t
      QSSGGlobalRenderNodeData::LayerNodeSection::offset'.
      """
      #  reads the data member size_t
      #      QSSGGlobalRenderNodeData::LayerNodeSection::offset
      return self.uglySide.call(
          'ritual_get_24QSSGGlobalRenderNodeData16LayerNodeSection6offset',
      )

    @size.GET
    def _getSize(self) -> int:
      """
      Reads Qt's data member 'size_t
      QSSGGlobalRenderNodeData::LayerNodeSection::size'.
      """
      #  reads the data member size_t
      #      QSSGGlobalRenderNodeData::LayerNodeSection::size
      return self.uglySide.call(
          'ritual_get_24QSSGGlobalRenderNodeData16LayerNodeSection4size',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @offset.SET
    def _setOffset(self, value: int) -> None:
      """
      Writes Qt's data member 'size_t
      QSSGGlobalRenderNodeData::LayerNodeSection::offset'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('offset', value, int)
      #  writes the data member size_t
      #      QSSGGlobalRenderNodeData::LayerNodeSection::offset
      self.uglySide.call(
          'ritual_set_24QSSGGlobalRenderNodeData16LayerNodeSection6offset',
          value,
      )

    @size.SET
    def _setSize(self, value: int) -> None:
      """
      Writes Qt's data member 'size_t
      QSSGGlobalRenderNodeData::LayerNodeSection::size'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('size', value, int)
      #  writes the data member size_t
      #      QSSGGlobalRenderNodeData::LayerNodeSection::size
      self.uglySide.call(
          'ritual_set_24QSSGGlobalRenderNodeData16LayerNodeSection4size',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> LayerNodeSection:
      """
      Gives a new QSSGGlobalRenderNodeData::LayerNodeSection made by Qt's
      copy constructor: a C++ QSSGGlobalRenderNodeData::LayerNodeSection of
      its own, which Python owns, holding what this one holds.
      """
      return QSSGGlobalRenderNodeData.LayerNodeSection(self)

    def __deepcopy__(self, memo: dict) -> LayerNodeSection:
      """As '__copy__': C++ copies a QSSGGlobalRenderNodeData::LayerNodeSection whole."""
      return QSSGGlobalRenderNodeData.LayerNodeSection(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGGlobalRenderNodeData::LayerNodeSection::LayerNodeSection()', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgglobalrendernodedata-layernodesection.html
      """
      #  QSSGGlobalRenderNodeData::LayerNodeSection::LayerNodeSection()
      self._noteCreation(
          QSSGGlobalRenderNodeData.LayerNodeSection,
          lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN24QSSGGlobalRenderNodeData16LayerNodeSectionC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QSSGGlobalRenderNodeData.LayerNodeSection,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QSSGGlobalRenderNodeData::LayerNodeSection::LayerNodeSection(const
      QSSGGlobalRenderNodeData::LayerNodeSection &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgglobalrendernodedata-layernodesection.html

      Parameters
      ----------

      other : QSSGGlobalRenderNodeData.LayerNodeSection
        Passed on as a value: Qt reads the C++
        QSSGGlobalRenderNodeData::LayerNodeSection, which stays Python's own.
      """
      #  QSSGGlobalRenderNodeData::LayerNodeSection::LayerNodeSection(const
      #      QSSGGlobalRenderNodeData::LayerNodeSection &other)
      self._noteCreation(
          QSSGGlobalRenderNodeData.LayerNodeSection,
          lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN24QSSGGlobalRenderNodeData16LayerNodeSectionC1ERKS0'
              '_',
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
  __qt_class__ = 'QSSGGlobalRenderNodeData'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGGlobalRenderNodeData, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_rootNode = Field()
  m_size = Field()
  m_nodeCount = Field()
  m_version = Field()
  m_stateGeneration = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rootNode.GET
  def _getM_rootNode(self) -> Optional[QSSGRenderRoot]:
    """
    Reads Qt's data member 'QSSGRenderRoot *
    QSSGGlobalRenderNodeData::m_rootNode'.
    """
    #  reads the data member QSSGRenderRoot *
    #      QSSGGlobalRenderNodeData::m_rootNode
    address = self.uglySide.call(
        'ritual_get_24QSSGGlobalRenderNodeData10m_rootNode',
    )
    from . import QSSGRenderRoot
    return QSSGRenderRoot._cuteAt(address)

  @m_size.GET
  def _getM_size(self) -> int:
    """
    Reads Qt's data member 'size_t QSSGGlobalRenderNodeData::m_size'.
    """
    #  reads the data member size_t QSSGGlobalRenderNodeData::m_size
    return self.uglySide.call('ritual_get_24QSSGGlobalRenderNodeData6m_size')

  @m_nodeCount.GET
  def _getM_nodeCount(self) -> int:
    """
    Reads Qt's data member 'size_t QSSGGlobalRenderNodeData::m_nodeCount'.
    """
    #  reads the data member size_t QSSGGlobalRenderNodeData::m_nodeCount
    return self.uglySide.call(
        'ritual_get_24QSSGGlobalRenderNodeData11m_nodeCount',
    )

  @m_version.GET
  def _getM_version(self) -> int:
    """
    Reads Qt's data member 'QSSGGlobalRenderNodeData::VersionType
    QSSGGlobalRenderNodeData::m_version'.
    """
    #  reads the data member VersionType QSSGGlobalRenderNodeData::m_version
    return self.uglySide.call(
        'ritual_get_24QSSGGlobalRenderNodeData9m_version',
    )

  @m_stateGeneration.GET
  def _getM_stateGeneration(self) -> int:
    """
    Reads Qt's data member 'QSSGGlobalRenderNodeData::VersionType
    QSSGGlobalRenderNodeData::m_stateGeneration'.
    """
    #  reads the data member VersionType
    #      QSSGGlobalRenderNodeData::m_stateGeneration
    return self.uglySide.call(
        'ritual_get_24QSSGGlobalRenderNodeData17m_stateGeneration',
    )

  def version(self) -> int:
    """
    Calls Qt's 'VersionType QSSGGlobalRenderNodeData::version() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgglobalrendernodedata.html#version
    """
    #  VersionType QSSGGlobalRenderNodeData::version() const
    return self.uglySide.call(
        'ritual_ZNK24QSSGGlobalRenderNodeData7versionEv',
    )

  def stateGeneration(self) -> int:
    """
    Calls Qt's 'VersionType QSSGGlobalRenderNodeData::stateGeneration()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgglobalrendernodedata.html#stateGeneration
    """
    #  VersionType QSSGGlobalRenderNodeData::stateGeneration() const
    return self.uglySide.call(
        'ritual_ZNK24QSSGGlobalRenderNodeData15stateGenerationEv',
    )

  def nodeCount(self) -> int:
    """
    Calls Qt's 'size_t QSSGGlobalRenderNodeData::nodeCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgglobalrendernodedata.html#nodeCount
    """
    #  size_t QSSGGlobalRenderNodeData::nodeCount() const
    return self.uglySide.call(
        'ritual_ZNK24QSSGGlobalRenderNodeData9nodeCountEv',
    )

  def storageSize(self) -> int:
    """
    Calls Qt's 'size_t QSSGGlobalRenderNodeData::storageSize() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgglobalrendernodedata.html#storageSize
    """
    #  size_t QSSGGlobalRenderNodeData::storageSize() const
    return self.uglySide.call(
        'ritual_ZNK24QSSGGlobalRenderNodeData11storageSizeEv',
    )

  @overload(QSSGRenderNode)
  def getGlobalTransform(self, node: QSSGRenderNode) -> QMatrix4x4:
    """
    Calls Qt's 'QMatrix4x4 QSSGGlobalRenderNodeData::getGlobalTransform(const
    QSSGRenderNode &node) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgglobalrendernodedata.html#getGlobalTransform

    Parameters
    ----------

    node : QSSGRenderNode
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    QMatrix4x4
      A new cute QMatrix4x4 around the copy Qt gave back. Python owns it.
    """
    #  QMatrix4x4 QSSGGlobalRenderNodeData::getGlobalTransform(const
    #      QSSGRenderNode &node) const
    address = self.uglySide.call(
        'ritual_ZNK24QSSGGlobalRenderNodeData18getGlobalTransformERK14QSSGR'
        'enderNode',
        self._addressOf(node),
    )
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteOwning(address)

  @overload(QSSGRenderNode)
  def getGlobalOpacity(self, node: QSSGRenderNode) -> float:
    """
    Calls Qt's 'float QSSGGlobalRenderNodeData::getGlobalOpacity(const
    QSSGRenderNode &node) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgglobalrendernodedata.html#getGlobalOpacity

    Parameters
    ----------

    node : QSSGRenderNode
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  float QSSGGlobalRenderNodeData::getGlobalOpacity(const QSSGRenderNode
    #      &node) const
    return self.uglySide.call(
        'ritual_ZNK24QSSGGlobalRenderNodeData16getGlobalOpacityERK14QSSGRen'
        'derNode',
        self._addressOf(node),
    )

  @overload(QSSGRenderNode)
  def getInstanceTransforms(
      self,
      node: QSSGRenderNode,
  ) -> InstanceTransforms:
    """
    Calls Qt's 'InstanceTransforms
    QSSGGlobalRenderNodeData::getInstanceTransforms(const QSSGRenderNode
    &node) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgglobalrendernodedata.html

    Parameters
    ----------

    node : QSSGRenderNode
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    InstanceTransforms
      A new cute QSSGGlobalRenderNodeData::InstanceTransforms around the copy
      Qt gave back. Python owns it.
    """
    #  InstanceTransforms
    #      QSSGGlobalRenderNodeData::getInstanceTransforms(const
    #      QSSGRenderNode &node) const
    address = self.uglySide.call(
        'ritual_ZNK24QSSGGlobalRenderNodeData21getInstanceTransformsERK14QS'
        'SGRenderNode',
        self._addressOf(node),
    )
    return QSSGGlobalRenderNodeData.InstanceTransforms._cuteOwning(address)

  def threadPool(self) -> Optional[QThreadPool]:
    """
    Calls Qt's 'QThreadPool *QSSGGlobalRenderNodeData::threadPool() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgglobalrendernodedata.html#threadPool

    Returns
    -------

    Optional[QThreadPool]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QThreadPool *QSSGGlobalRenderNodeData::threadPool() const
    address = self.uglySide.call(
        'ritual_ZNK24QSSGGlobalRenderNodeData10threadPoolEv',
    )
    from ..QtCore import QThreadPool
    return QThreadPool._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rootNode.SET
  def _setM_rootNode(self, value: QSSGRenderRoot) -> None:
    """
    Writes Qt's data member 'QSSGRenderRoot *
    QSSGGlobalRenderNodeData::m_rootNode'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QSSGRenderRoot
    if not isinstance(value, (QSSGRenderRoot, NoneType)):
      raise TypeException('m_rootNode', value, QSSGRenderRoot, NoneType)
    #  writes the data member QSSGRenderRoot *
    #      QSSGGlobalRenderNodeData::m_rootNode
    self.uglySide.call(
        'ritual_set_24QSSGGlobalRenderNodeData10m_rootNode',
        self._addressOf(value),
    )

  @m_size.SET
  def _setM_size(self, value: int) -> None:
    """
    Writes Qt's data member 'size_t QSSGGlobalRenderNodeData::m_size'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_size', value, int)
    #  writes the data member size_t QSSGGlobalRenderNodeData::m_size
    self.uglySide.call('ritual_set_24QSSGGlobalRenderNodeData6m_size', value)

  @m_nodeCount.SET
  def _setM_nodeCount(self, value: int) -> None:
    """
    Writes Qt's data member 'size_t QSSGGlobalRenderNodeData::m_nodeCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_nodeCount', value, int)
    #  writes the data member size_t QSSGGlobalRenderNodeData::m_nodeCount
    self.uglySide.call(
        'ritual_set_24QSSGGlobalRenderNodeData11m_nodeCount', value,
    )

  @m_version.SET
  def _setM_version(self, value: int) -> None:
    """
    Writes Qt's data member 'QSSGGlobalRenderNodeData::VersionType
    QSSGGlobalRenderNodeData::m_version'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_version', value, int)
    #  writes the data member VersionType QSSGGlobalRenderNodeData::m_version
    self.uglySide.call(
        'ritual_set_24QSSGGlobalRenderNodeData9m_version', value,
    )

  @m_stateGeneration.SET
  def _setM_stateGeneration(self, value: int) -> None:
    """
    Writes Qt's data member 'QSSGGlobalRenderNodeData::VersionType
    QSSGGlobalRenderNodeData::m_stateGeneration'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_stateGeneration', value, int)
    #  writes the data member VersionType
    #      QSSGGlobalRenderNodeData::m_stateGeneration
    self.uglySide.call(
        'ritual_set_24QSSGGlobalRenderNodeData17m_stateGeneration', value,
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

  @overload(QSSGRenderRoot)
  @overload(NoneType)
  def __init__(self, root: Optional[QSSGRenderRoot]) -> None:
    """
    Notes what was given, for Qt's
    'QSSGGlobalRenderNodeData::QSSGGlobalRenderNodeData(QSSGRenderRoot
    *root)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgglobalrendernodedata.html

    Parameters
    ----------

    root : Optional[QSSGRenderRoot]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QSSGGlobalRenderNodeData::QSSGGlobalRenderNodeData(QSSGRenderRoot
    #      *root)
    self._noteCreation(QSSGGlobalRenderNodeData, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN24QSSGGlobalRenderNodeDataC1EP14QSSGRenderRoot',
        self._addressOf(root),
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

  def reindex(self) -> None:
    """
    Calls Qt's 'void QSSGGlobalRenderNodeData::reindex()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgglobalrendernodedata.html#reindex
    """
    #  void QSSGGlobalRenderNodeData::reindex()
    self.uglySide.call('ritual_ZN24QSSGGlobalRenderNodeData7reindexEv')

  def invalidate(self) -> None:
    """
    Calls Qt's 'void QSSGGlobalRenderNodeData::invalidate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgglobalrendernodedata.html#invalidate
    """
    #  void QSSGGlobalRenderNodeData::invalidate()
    self.uglySide.call('ritual_ZN24QSSGGlobalRenderNodeData10invalidateEv')

  def bumpStateGeneration(self) -> None:
    """
    Calls Qt's 'void QSSGGlobalRenderNodeData::bumpStateGeneration()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgglobalrendernodedata.html#bumpStateGeneration
    """
    #  void QSSGGlobalRenderNodeData::bumpStateGeneration()
    self.uglySide.call(
        'ritual_ZN24QSSGGlobalRenderNodeData19bumpStateGenerationEv',
    )

  @overload(QSSGRenderRoot)
  @overload(NoneType)
  def collectNodes(self, rootNode: Optional[QSSGRenderRoot]) -> None:
    """
    Calls Qt's 'void QSSGGlobalRenderNodeData::collectNodes(QSSGRenderRoot
    *rootNode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgglobalrendernodedata.html#collectNodes

    Parameters
    ----------

    rootNode : Optional[QSSGRenderRoot]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSSGGlobalRenderNodeData::collectNodes(QSSGRenderRoot *rootNode)
    self.uglySide.call(
        'ritual_ZN24QSSGGlobalRenderNodeData12collectNodesEP14QSSGRenderRoo'
        't',
        self._addressOf(rootNode),
    )

  def updateGlobalState(self) -> None:
    """
    Calls Qt's 'void QSSGGlobalRenderNodeData::updateGlobalState()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgglobalrendernodedata.html#updateGlobalState
    """
    #  void QSSGGlobalRenderNodeData::updateGlobalState()
    self.uglySide.call(
        'ritual_ZN24QSSGGlobalRenderNodeData17updateGlobalStateEv',
    )

  @staticmethod
  def getLayerNodeView(*__, **_) -> Never:
    """
    - Qt's 'LayerNodeView
      QSSGGlobalRenderNodeData::getLayerNodeView(QSSGRenderLayerHandle h)
      const': takes a type Python has no way to hand over yet.
    - Qt's 'LayerNodeView QSSGGlobalRenderNodeData::getLayerNodeView(const
      QSSGRenderLayer &layer) const': gives a type Python has no way to take
      yet.
    """
    raise NotImplementedError(
        "'QSSGGlobalRenderNodeData.getLayerNodeView' has no cute function "
        "yet. Qt's 'LayerNodeView "
        "QSSGGlobalRenderNodeData::getLayerNodeView(QSSGRenderLayerHandle "
        "h) const': takes a type Python has no way to hand over yet. Qt's "
        "'LayerNodeView QSSGGlobalRenderNodeData::getLayerNodeView(const "
        "QSSGRenderLayer &layer) const': gives a type Python has no way to "
        "take yet.")
