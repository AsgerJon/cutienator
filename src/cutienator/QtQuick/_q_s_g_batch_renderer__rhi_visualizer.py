"""
QSGBatchRenderer::RhiVisualizer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgrhivisualizer_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QSGBatchRenderer::RhiVisualizer to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..QtGui import QRhiGraphicsPipeline, QRhiVertexInputAttribute
from . import QSGBatchRenderer

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtGui import QRhi, QRhiCommandBuffer, QRhiRenderPassDescriptor
  from ..QtGui import QRhiResourceUpdateBatch, QRhiShaderResourceBindings
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRhiCommandBuffer = WAIT['QRhiCommandBuffer']
  QRhiShaderResourceBindings = WAIT['QRhiShaderResourceBindings']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class RhiVisualizer(QSGBatchRenderer.Visualizer):
  """
  The cute side of Qt's QSGBatchRenderer::RhiVisualizer: a plain Python
  object standing in front of one C++ QSGBatchRenderer::RhiVisualizer.

  It is built on the cute 'QSGBatchRenderer::Visualizer', as Qt's
  QSGBatchRenderer::RhiVisualizer is built on Qt's
  QSGBatchRenderer::Visualizer, and has everything that class has.

  C++ hands a QSGBatchRenderer::RhiVisualizer around as a copy, so every C++
  QSGBatchRenderer::RhiVisualizer behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QSGBatchRenderer::RhiVisualizer that has a ritual
  and that Python can call so far, 4 names in all: 'prepareVisualize',
  'visualize', 'releaseResources', 'recordDrawCalls'. None can be made from
  Python: one comes out of a function of another class that gives one back.
  The data members of Qt's QSGBatchRenderer::RhiVisualizer that Python can
  read are attributes, 4 in all: 'm_vs', 'm_fs', 'm_pipelines',
  'm_randomGenerator'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSGBatchRenderer::RhiVisualizer::~RhiVisualizer()': the destructor:
    Python removes its C++ QSGBatchRenderer::RhiVisualizer by it, and has no
    other use for it.

  What has no ritual
  ------------------

  2 of the 7 functions Qt declares: 2 leans on 'QSGBatchRenderer.

  What to expect
  --------------

  - The C++ QSGBatchRenderer::RhiVisualizer is created at the first use, not
    by 'QSGBatchRenderer::RhiVisualizer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSGBatchRenderer::RhiVisualizer back gives a copy the
    ritual made for Python, in a new cute QSGBatchRenderer::RhiVisualizer.
  - Each name of Qt's QSGBatchRenderer::RhiVisualizer that has no cute
    function yet, '__init__', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QSGBatchRenderer::RhiVisualizer, each a
  #  class in here as in C++.

  class BatchVis(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSGBatchRenderer::RhiVisualizer::BatchVis: a plain
    Python object standing in front of one C++
    QSGBatchRenderer::RhiVisualizer::BatchVis.

    C++ hands a QSGBatchRenderer::RhiVisualizer::BatchVis around as a copy,
    so every C++ QSGBatchRenderer::RhiVisualizer::BatchVis behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QSGBatchRenderer::RhiVisualizer::BatchVis that has
    a ritual and that Python can call so far, 2 names in all:
    'releaseResources', 'render'. It can be made from Python, in 2 ways; see
    '__init__'. The data members of Qt's
    QSGBatchRenderer::RhiVisualizer::BatchVis that Python can read are
    attributes, 4 in all: 'visualizer', 'forceUintIndex', 'ubuf', 'srb'; see
    the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSGBatchRenderer::RhiVisualizer::BatchVis::~BatchVis()': the
      destructor: Python removes its C++
      QSGBatchRenderer::RhiVisualizer::BatchVis by it, and has no other use
      for it.
    - Qt's 'reads the data member QList<DrawCall>
      QSGBatchRenderer::RhiVisualizer::BatchVis::drawCalls': a list of
      'QSGBatchRenderer::RhiVisualizer::DrawCall': names
      'QSGBatchRenderer::RhiVisualizer::DrawCall', which stands beside this
      class inside 'QSGBatchRenderer::RhiVisualizer' and cannot be named from
      here.

    What has no ritual
    ------------------

    2 of the 7 functions Qt declares: 1 Qt's library has no name for it, and
    its code in Qt's source does not compile apart from its file; 1 leans on
    'QSGBatchRenderer.

    What to expect
    --------------

    - The C++ QSGBatchRenderer::RhiVisualizer::BatchVis is created at the
      first use, not by 'QSGBatchRenderer::RhiVisualizer::BatchVis(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSGBatchRenderer::RhiVisualizer::BatchVis back
      gives a copy the ritual made for Python, in a new cute
      QSGBatchRenderer::RhiVisualizer::BatchVis.
    - Each name of Qt's QSGBatchRenderer::RhiVisualizer::BatchVis that has no
      cute function yet, 'gather', 'prepare', holds a function that raises
      'NotImplementedError', and its docstring says why.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QRhiCommandBuffer = WAIT['QRhiCommandBuffer']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSGBatchRenderer::RhiVisualizer::BatchVis'

    #  Qt's '~QSGBatchRenderer::RhiVisualizer::BatchVis()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QSGBatchRenderer::RhiVisualizer::BatchVis behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN16QSGBatchRenderer13RhiVisualizer8BatchVisD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSGBatchRenderer::RhiVisualizer::BatchVis,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    visualizer = Field()
    forceUintIndex = Field()
    ubuf = Field()
    srb = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @visualizer.GET
    def _getVisualizer(self) -> Optional[RhiVisualizer]:
      """
      Reads Qt's data member 'QSGBatchRenderer::RhiVisualizer *
      QSGBatchRenderer::RhiVisualizer::BatchVis::visualizer'.
      """
      #  reads the data member RhiVisualizer *
      #      QSGBatchRenderer::RhiVisualizer::BatchVis::visualizer
      address = self.uglySide.call(
          'ritual_get_16QSGBatchRenderer13RhiVisualizer8BatchVis10visualize'
          'r',
      )
      return RhiVisualizer._cuteAt(address)

    @forceUintIndex.GET
    def _getForceUintIndex(self) -> bool:
      """
      Reads Qt's data member 'bool
      QSGBatchRenderer::RhiVisualizer::BatchVis::forceUintIndex'.
      """
      #  reads the data member bool
      #      QSGBatchRenderer::RhiVisualizer::BatchVis::forceUintIndex
      return self.uglySide.call(
          'ritual_get_16QSGBatchRenderer13RhiVisualizer8BatchVis14forceUint'
          'Index',
      )

    @ubuf.GET
    def _getUbuf(self) -> Optional[QRhiBuffer]:
      """
      Reads Qt's data member 'QRhiBuffer *
      QSGBatchRenderer::RhiVisualizer::BatchVis::ubuf'.
      """
      #  reads the data member QRhiBuffer *
      #      QSGBatchRenderer::RhiVisualizer::BatchVis::ubuf
      address = self.uglySide.call(
          'ritual_get_16QSGBatchRenderer13RhiVisualizer8BatchVis4ubuf',
      )
      from ..QtGui import QRhiBuffer
      return QRhiBuffer._cuteAt(address)

    @srb.GET
    def _getSrb(self) -> Optional[QRhiShaderResourceBindings]:
      """
      Reads Qt's data member 'QRhiShaderResourceBindings *
      QSGBatchRenderer::RhiVisualizer::BatchVis::srb'.
      """
      #  reads the data member QRhiShaderResourceBindings *
      #      QSGBatchRenderer::RhiVisualizer::BatchVis::srb
      address = self.uglySide.call(
          'ritual_get_16QSGBatchRenderer13RhiVisualizer8BatchVis3srb',
      )
      from ..QtGui import QRhiShaderResourceBindings
      return QRhiShaderResourceBindings._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @visualizer.SET
    def _setVisualizer(self, value: RhiVisualizer) -> None:
      """
      Writes Qt's data member 'QSGBatchRenderer::RhiVisualizer *
      QSGBatchRenderer::RhiVisualizer::BatchVis::visualizer'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (RhiVisualizer, NoneType)):
        raise TypeException('visualizer', value, RhiVisualizer, NoneType)
      #  writes the data member RhiVisualizer *
      #      QSGBatchRenderer::RhiVisualizer::BatchVis::visualizer
      self.uglySide.call(
          'ritual_set_16QSGBatchRenderer13RhiVisualizer8BatchVis10visualize'
          'r',
          self._addressOf(value),
      )

    @forceUintIndex.SET
    def _setForceUintIndex(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QSGBatchRenderer::RhiVisualizer::BatchVis::forceUintIndex'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('forceUintIndex', value, bool)
      #  writes the data member bool
      #      QSGBatchRenderer::RhiVisualizer::BatchVis::forceUintIndex
      self.uglySide.call(
          'ritual_set_16QSGBatchRenderer13RhiVisualizer8BatchVis14forceUint'
          'Index',
          value,
      )

    @ubuf.SET
    def _setUbuf(self, value: QRhiBuffer) -> None:
      """
      Writes Qt's data member 'QRhiBuffer *
      QSGBatchRenderer::RhiVisualizer::BatchVis::ubuf'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QRhiBuffer
      if not isinstance(value, (QRhiBuffer, NoneType)):
        raise TypeException('ubuf', value, QRhiBuffer, NoneType)
      #  writes the data member QRhiBuffer *
      #      QSGBatchRenderer::RhiVisualizer::BatchVis::ubuf
      self.uglySide.call(
          'ritual_set_16QSGBatchRenderer13RhiVisualizer8BatchVis4ubuf',
          self._addressOf(value),
      )

    @srb.SET
    def _setSrb(self, value: QRhiShaderResourceBindings) -> None:
      """
      Writes Qt's data member 'QRhiShaderResourceBindings *
      QSGBatchRenderer::RhiVisualizer::BatchVis::srb'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QRhiShaderResourceBindings
      if not isinstance(value, (QRhiShaderResourceBindings, NoneType)):
        raise TypeException(
            'srb', value, QRhiShaderResourceBindings, NoneType)
      #  writes the data member QRhiShaderResourceBindings *
      #      QSGBatchRenderer::RhiVisualizer::BatchVis::srb
      self.uglySide.call(
          'ritual_set_16QSGBatchRenderer13RhiVisualizer8BatchVis3srb',
          self._addressOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> BatchVis:
      """
      Gives a new QSGBatchRenderer::RhiVisualizer::BatchVis made by Qt's copy
      constructor: a C++ QSGBatchRenderer::RhiVisualizer::BatchVis of its
      own, which Python owns, holding what this one holds.
      """
      return RhiVisualizer.BatchVis(self)

    def __deepcopy__(self, memo: dict) -> BatchVis:
      """As '__copy__': C++ copies a QSGBatchRenderer::RhiVisualizer::BatchVis whole."""
      return RhiVisualizer.BatchVis(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSGBatchRenderer::RhiVisualizer::BatchVis::BatchVis()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgbatchrenderer-rhivisualizer-batchvis.html
      """
      #  QSGBatchRenderer::RhiVisualizer::BatchVis::BatchVis()
      self._noteCreation(RhiVisualizer.BatchVis, lambda: Rituals.callFrom(
          'QtQuick',
          'ritual_ZN16QSGBatchRenderer13RhiVisualizer8BatchVisC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: RhiVisualizer.BatchVis) -> None:
      """
      Notes what was given, for Qt's
      'QSGBatchRenderer::RhiVisualizer::BatchVis::BatchVis(const
      QSGBatchRenderer::RhiVisualizer::BatchVis &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgbatchrenderer-rhivisualizer-batchvis.html

      Parameters
      ----------

      other : RhiVisualizer.BatchVis
        Passed on as a value: Qt reads the C++
        QSGBatchRenderer::RhiVisualizer::BatchVis, which stays Python's own.
      """
      #  QSGBatchRenderer::RhiVisualizer::BatchVis::BatchVis(const
      #      QSGBatchRenderer::RhiVisualizer::BatchVis &other)
      self._noteCreation(RhiVisualizer.BatchVis, lambda: Rituals.callFrom(
          'QtQuick',
          'ritual_ZN16QSGBatchRenderer13RhiVisualizer8BatchVisC1ERKS1_',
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

    def releaseResources(self) -> None:
      """
      Calls Qt's 'void
      QSGBatchRenderer::RhiVisualizer::BatchVis::releaseResources()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgbatchrenderer-rhivisualizer-batchvis.html
      """
      #  void QSGBatchRenderer::RhiVisualizer::BatchVis::releaseResources()
      self.uglySide.call(
          'ritual_ZN16QSGBatchRenderer13RhiVisualizer8BatchVis16releaseReso'
          'urcesEv',
      )

    @overload(QRhiCommandBuffer)
    @overload(NoneType)
    def render(self, cb: Optional[QRhiCommandBuffer]) -> None:
      """
      Calls Qt's 'void
      QSGBatchRenderer::RhiVisualizer::BatchVis::render(QRhiCommandBuffer
      *cb)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgbatchrenderer-rhivisualizer-batchvis.html

      Parameters
      ----------

      cb : Optional[QRhiCommandBuffer]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  void QSGBatchRenderer::RhiVisualizer::BatchVis::render(
      #      QRhiCommandBuffer *cb)
      self.uglySide.call(
          'ritual_ZN16QSGBatchRenderer13RhiVisualizer8BatchVis6renderEP17QR'
          'hiCommandBuffer',
          self._addressOf(cb),
      )

    @staticmethod
    def gather(*__, **_) -> Never:
      """
      Qt's 'void QSGBatchRenderer::RhiVisualizer::BatchVis::gather(Batch
      *b)': Qt's library has no name for it, and its code in Qt's source does
      not compile apart from its file: use of undeclared identifier
      'qsg_matrixForRoot'.
      """
      raise NotImplementedError(
          "'QSGBatchRenderer.RhiVisualizer.BatchVis.gather' has no cute "
          "function yet. Qt's 'void "
          "QSGBatchRenderer::RhiVisualizer::BatchVis::gather(Batch *b)': "
          "Qt's library has no name for it, and its code in Qt's source "
          "does not compile apart from its file: use of undeclared "
          "identifier 'qsg_matrixForRoot'.")

    @staticmethod
    def prepare(*__, **_) -> Never:
      """
      Qt's 'void QSGBatchRenderer::RhiVisualizer::BatchVis::prepare(const
      QDataBuffer<Batch *> &opaqueBatches, const QDataBuffer<Batch *>
      &alphaBatches, RhiVisualizer *visualizer, QRhi *rhi,
      QRhiResourceUpdateBatch *u, bool forceUintIndex)': leans on
      'QSGBatchRenderer::RhiVisualizer::BatchVis::gather(QSGBatchRenderer::
      Batch*)', which Qt's source does not mark for use from outside Qt and
      has no code for that could be taken.
      """
      raise NotImplementedError(
          "'QSGBatchRenderer.RhiVisualizer.BatchVis.prepare' has no cute "
          "function yet. Qt's 'void "
          "QSGBatchRenderer::RhiVisualizer::BatchVis::prepare(const "
          "QDataBuffer<Batch *> &opaqueBatches, const QDataBuffer<Batch *> "
          "&alphaBatches, RhiVisualizer *visualizer, QRhi *rhi, "
          "QRhiResourceUpdateBatch *u, bool forceUintIndex)': leans on "
          "'QSGBatchRenderer::RhiVisualizer::BatchVis::gather(QSGBatchRender"
          "er::Batch*)', which Qt's source does not mark for use from "
          "outside Qt and has no code for that could be taken.")

  class ChangeVis(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSGBatchRenderer::RhiVisualizer::ChangeVis: a plain
    Python object standing in front of one C++
    QSGBatchRenderer::RhiVisualizer::ChangeVis.

    C++ hands a QSGBatchRenderer::RhiVisualizer::ChangeVis around as a copy,
    so every C++ QSGBatchRenderer::RhiVisualizer::ChangeVis behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QSGBatchRenderer::RhiVisualizer::ChangeVis that
    has a ritual and that Python can call so far, 2 names in all:
    'releaseResources', 'render'. It can be made from Python, in 2 ways; see
    '__init__'. The data members of Qt's
    QSGBatchRenderer::RhiVisualizer::ChangeVis that Python can read are
    attributes, 5 in all: 'visualizer', 'vbuf', 'ibuf', 'ubuf', 'srb'; see
    the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSGBatchRenderer::RhiVisualizer::ChangeVis::~ChangeVis()': the
      destructor: Python removes its C++
      QSGBatchRenderer::RhiVisualizer::ChangeVis by it, and has no other use
      for it.
    - Qt's 'reads the data member QList<DrawCall>
      QSGBatchRenderer::RhiVisualizer::ChangeVis::drawCalls': a list of
      'QSGBatchRenderer::RhiVisualizer::DrawCall': names
      'QSGBatchRenderer::RhiVisualizer::DrawCall', which stands beside this
      class inside 'QSGBatchRenderer::RhiVisualizer' and cannot be named from
      here.

    What has no ritual
    ------------------

    2 of the 7 functions Qt declares: 1 Qt's library has no name for it, and
    its code in Qt's source does not compile apart from its file; 1 leans on
    'QSGBatchRenderer.

    What to expect
    --------------

    - The C++ QSGBatchRenderer::RhiVisualizer::ChangeVis is created at the
      first use, not by 'QSGBatchRenderer::RhiVisualizer::ChangeVis(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSGBatchRenderer::RhiVisualizer::ChangeVis back
      gives a copy the ritual made for Python, in a new cute
      QSGBatchRenderer::RhiVisualizer::ChangeVis.
    - Each name of Qt's QSGBatchRenderer::RhiVisualizer::ChangeVis that has
      no cute function yet, 'gather', 'prepare', holds a function that raises
      'NotImplementedError', and its docstring says why.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QRhiCommandBuffer = WAIT['QRhiCommandBuffer']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSGBatchRenderer::RhiVisualizer::ChangeVis'

    #  Qt's '~QSGBatchRenderer::RhiVisualizer::ChangeVis()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QSGBatchRenderer::RhiVisualizer::ChangeVis behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN16QSGBatchRenderer13RhiVisualizer9ChangeVisD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSGBatchRenderer::RhiVisualizer::ChangeVis,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    visualizer = Field()
    vbuf = Field()
    ibuf = Field()
    ubuf = Field()
    srb = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @visualizer.GET
    def _getVisualizer(self) -> Optional[RhiVisualizer]:
      """
      Reads Qt's data member 'QSGBatchRenderer::RhiVisualizer *
      QSGBatchRenderer::RhiVisualizer::ChangeVis::visualizer'.
      """
      #  reads the data member RhiVisualizer *
      #      QSGBatchRenderer::RhiVisualizer::ChangeVis::visualizer
      address = self.uglySide.call(
          'ritual_get_16QSGBatchRenderer13RhiVisualizer9ChangeVis10visualiz'
          'er',
      )
      return RhiVisualizer._cuteAt(address)

    @vbuf.GET
    def _getVbuf(self) -> Optional[QRhiBuffer]:
      """
      Reads Qt's data member 'QRhiBuffer *
      QSGBatchRenderer::RhiVisualizer::ChangeVis::vbuf'.
      """
      #  reads the data member QRhiBuffer *
      #      QSGBatchRenderer::RhiVisualizer::ChangeVis::vbuf
      address = self.uglySide.call(
          'ritual_get_16QSGBatchRenderer13RhiVisualizer9ChangeVis4vbuf',
      )
      from ..QtGui import QRhiBuffer
      return QRhiBuffer._cuteAt(address)

    @ibuf.GET
    def _getIbuf(self) -> Optional[QRhiBuffer]:
      """
      Reads Qt's data member 'QRhiBuffer *
      QSGBatchRenderer::RhiVisualizer::ChangeVis::ibuf'.
      """
      #  reads the data member QRhiBuffer *
      #      QSGBatchRenderer::RhiVisualizer::ChangeVis::ibuf
      address = self.uglySide.call(
          'ritual_get_16QSGBatchRenderer13RhiVisualizer9ChangeVis4ibuf',
      )
      from ..QtGui import QRhiBuffer
      return QRhiBuffer._cuteAt(address)

    @ubuf.GET
    def _getUbuf(self) -> Optional[QRhiBuffer]:
      """
      Reads Qt's data member 'QRhiBuffer *
      QSGBatchRenderer::RhiVisualizer::ChangeVis::ubuf'.
      """
      #  reads the data member QRhiBuffer *
      #      QSGBatchRenderer::RhiVisualizer::ChangeVis::ubuf
      address = self.uglySide.call(
          'ritual_get_16QSGBatchRenderer13RhiVisualizer9ChangeVis4ubuf',
      )
      from ..QtGui import QRhiBuffer
      return QRhiBuffer._cuteAt(address)

    @srb.GET
    def _getSrb(self) -> Optional[QRhiShaderResourceBindings]:
      """
      Reads Qt's data member 'QRhiShaderResourceBindings *
      QSGBatchRenderer::RhiVisualizer::ChangeVis::srb'.
      """
      #  reads the data member QRhiShaderResourceBindings *
      #      QSGBatchRenderer::RhiVisualizer::ChangeVis::srb
      address = self.uglySide.call(
          'ritual_get_16QSGBatchRenderer13RhiVisualizer9ChangeVis3srb',
      )
      from ..QtGui import QRhiShaderResourceBindings
      return QRhiShaderResourceBindings._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @visualizer.SET
    def _setVisualizer(self, value: RhiVisualizer) -> None:
      """
      Writes Qt's data member 'QSGBatchRenderer::RhiVisualizer *
      QSGBatchRenderer::RhiVisualizer::ChangeVis::visualizer'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (RhiVisualizer, NoneType)):
        raise TypeException('visualizer', value, RhiVisualizer, NoneType)
      #  writes the data member RhiVisualizer *
      #      QSGBatchRenderer::RhiVisualizer::ChangeVis::visualizer
      self.uglySide.call(
          'ritual_set_16QSGBatchRenderer13RhiVisualizer9ChangeVis10visualiz'
          'er',
          self._addressOf(value),
      )

    @vbuf.SET
    def _setVbuf(self, value: QRhiBuffer) -> None:
      """
      Writes Qt's data member 'QRhiBuffer *
      QSGBatchRenderer::RhiVisualizer::ChangeVis::vbuf'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QRhiBuffer
      if not isinstance(value, (QRhiBuffer, NoneType)):
        raise TypeException('vbuf', value, QRhiBuffer, NoneType)
      #  writes the data member QRhiBuffer *
      #      QSGBatchRenderer::RhiVisualizer::ChangeVis::vbuf
      self.uglySide.call(
          'ritual_set_16QSGBatchRenderer13RhiVisualizer9ChangeVis4vbuf',
          self._addressOf(value),
      )

    @ibuf.SET
    def _setIbuf(self, value: QRhiBuffer) -> None:
      """
      Writes Qt's data member 'QRhiBuffer *
      QSGBatchRenderer::RhiVisualizer::ChangeVis::ibuf'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QRhiBuffer
      if not isinstance(value, (QRhiBuffer, NoneType)):
        raise TypeException('ibuf', value, QRhiBuffer, NoneType)
      #  writes the data member QRhiBuffer *
      #      QSGBatchRenderer::RhiVisualizer::ChangeVis::ibuf
      self.uglySide.call(
          'ritual_set_16QSGBatchRenderer13RhiVisualizer9ChangeVis4ibuf',
          self._addressOf(value),
      )

    @ubuf.SET
    def _setUbuf(self, value: QRhiBuffer) -> None:
      """
      Writes Qt's data member 'QRhiBuffer *
      QSGBatchRenderer::RhiVisualizer::ChangeVis::ubuf'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QRhiBuffer
      if not isinstance(value, (QRhiBuffer, NoneType)):
        raise TypeException('ubuf', value, QRhiBuffer, NoneType)
      #  writes the data member QRhiBuffer *
      #      QSGBatchRenderer::RhiVisualizer::ChangeVis::ubuf
      self.uglySide.call(
          'ritual_set_16QSGBatchRenderer13RhiVisualizer9ChangeVis4ubuf',
          self._addressOf(value),
      )

    @srb.SET
    def _setSrb(self, value: QRhiShaderResourceBindings) -> None:
      """
      Writes Qt's data member 'QRhiShaderResourceBindings *
      QSGBatchRenderer::RhiVisualizer::ChangeVis::srb'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QRhiShaderResourceBindings
      if not isinstance(value, (QRhiShaderResourceBindings, NoneType)):
        raise TypeException(
            'srb', value, QRhiShaderResourceBindings, NoneType)
      #  writes the data member QRhiShaderResourceBindings *
      #      QSGBatchRenderer::RhiVisualizer::ChangeVis::srb
      self.uglySide.call(
          'ritual_set_16QSGBatchRenderer13RhiVisualizer9ChangeVis3srb',
          self._addressOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ChangeVis:
      """
      Gives a new QSGBatchRenderer::RhiVisualizer::ChangeVis made by Qt's
      copy constructor: a C++ QSGBatchRenderer::RhiVisualizer::ChangeVis of
      its own, which Python owns, holding what this one holds.
      """
      return RhiVisualizer.ChangeVis(self)

    def __deepcopy__(self, memo: dict) -> ChangeVis:
      """As '__copy__': C++ copies a QSGBatchRenderer::RhiVisualizer::ChangeVis whole."""
      return RhiVisualizer.ChangeVis(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSGBatchRenderer::RhiVisualizer::ChangeVis::ChangeVis()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgbatchrenderer-rhivisualizer-changevis.html
      """
      #  QSGBatchRenderer::RhiVisualizer::ChangeVis::ChangeVis()
      self._noteCreation(RhiVisualizer.ChangeVis, lambda: Rituals.callFrom(
          'QtQuick',
          'ritual_ZN16QSGBatchRenderer13RhiVisualizer9ChangeVisC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: RhiVisualizer.ChangeVis) -> None:
      """
      Notes what was given, for Qt's
      'QSGBatchRenderer::RhiVisualizer::ChangeVis::ChangeVis(const
      QSGBatchRenderer::RhiVisualizer::ChangeVis &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgbatchrenderer-rhivisualizer-changevis.html

      Parameters
      ----------

      other : RhiVisualizer.ChangeVis
        Passed on as a value: Qt reads the C++
        QSGBatchRenderer::RhiVisualizer::ChangeVis, which stays Python's own.
      """
      #  QSGBatchRenderer::RhiVisualizer::ChangeVis::ChangeVis(const
      #      QSGBatchRenderer::RhiVisualizer::ChangeVis &other)
      self._noteCreation(RhiVisualizer.ChangeVis, lambda: Rituals.callFrom(
          'QtQuick',
          'ritual_ZN16QSGBatchRenderer13RhiVisualizer9ChangeVisC1ERKS1_',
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

    def releaseResources(self) -> None:
      """
      Calls Qt's 'void
      QSGBatchRenderer::RhiVisualizer::ChangeVis::releaseResources()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgbatchrenderer-rhivisualizer-changevis.html
      """
      #  void QSGBatchRenderer::RhiVisualizer::ChangeVis::releaseResources()
      self.uglySide.call(
          'ritual_ZN16QSGBatchRenderer13RhiVisualizer9ChangeVis16releaseRes'
          'ourcesEv',
      )

    @overload(QRhiCommandBuffer)
    @overload(NoneType)
    def render(self, cb: Optional[QRhiCommandBuffer]) -> None:
      """
      Calls Qt's 'void
      QSGBatchRenderer::RhiVisualizer::ChangeVis::render(QRhiCommandBuffer
      *cb)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgbatchrenderer-rhivisualizer-changevis.html

      Parameters
      ----------

      cb : Optional[QRhiCommandBuffer]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  void QSGBatchRenderer::RhiVisualizer::ChangeVis::render(
      #      QRhiCommandBuffer *cb)
      self.uglySide.call(
          'ritual_ZN16QSGBatchRenderer13RhiVisualizer9ChangeVis6renderEP17Q'
          'RhiCommandBuffer',
          self._addressOf(cb),
      )

    @staticmethod
    def gather(*__, **_) -> Never:
      """
      Qt's 'void QSGBatchRenderer::RhiVisualizer::ChangeVis::gather(Node
      *n)': Qt's library has no name for it, and its code in Qt's source does
      not compile apart from its file: expected ')'.
      """
      raise NotImplementedError(
          "'QSGBatchRenderer.RhiVisualizer.ChangeVis.gather' has no cute "
          "function yet. Qt's 'void "
          "QSGBatchRenderer::RhiVisualizer::ChangeVis::gather(Node *n)': "
          "Qt's library has no name for it, and its code in Qt's source "
          "does not compile apart from its file: expected ')'.")

    @staticmethod
    def prepare(*__, **_) -> Never:
      """
      Qt's 'void QSGBatchRenderer::RhiVisualizer::ChangeVis::prepare(Node *n,
      RhiVisualizer *visualizer, QRhi *rhi, QRhiResourceUpdateBatch *u)':
      leans on
      'QSGBatchRenderer::RhiVisualizer::ChangeVis::gather(QSGBatchRenderer::
      Node*)', which Qt's source does not mark for use from outside Qt and
      has no code for that could be taken.
      """
      raise NotImplementedError(
          "'QSGBatchRenderer.RhiVisualizer.ChangeVis.prepare' has no cute "
          "function yet. Qt's 'void "
          "QSGBatchRenderer::RhiVisualizer::ChangeVis::prepare(Node *n, "
          "RhiVisualizer *visualizer, QRhi *rhi, QRhiResourceUpdateBatch "
          "*u)': leans on "
          "'QSGBatchRenderer::RhiVisualizer::ChangeVis::gather(QSGBatchRende"
          "rer::Node*)', which Qt's source does not mark for use from "
          "outside Qt and has no code for that could be taken.")

  class ClipVis(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSGBatchRenderer::RhiVisualizer::ClipVis: a plain
    Python object standing in front of one C++
    QSGBatchRenderer::RhiVisualizer::ClipVis.

    C++ hands a QSGBatchRenderer::RhiVisualizer::ClipVis around as a copy, so
    every C++ QSGBatchRenderer::RhiVisualizer::ClipVis behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QSGBatchRenderer::RhiVisualizer::ClipVis that has
    a ritual and that Python can call so far, 2 names in all:
    'releaseResources', 'render'. It can be made from Python, in 2 ways; see
    '__init__'. The data members of Qt's
    QSGBatchRenderer::RhiVisualizer::ClipVis that Python can read are
    attributes, 5 in all: 'visualizer', 'vbuf', 'ibuf', 'ubuf', 'srb'; see
    the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSGBatchRenderer::RhiVisualizer::ClipVis::~ClipVis()': the
      destructor: Python removes its C++
      QSGBatchRenderer::RhiVisualizer::ClipVis by it, and has no other use
      for it.
    - Qt's 'reads the data member QList<DrawCall>
      QSGBatchRenderer::RhiVisualizer::ClipVis::drawCalls': a list of
      'QSGBatchRenderer::RhiVisualizer::DrawCall': names
      'QSGBatchRenderer::RhiVisualizer::DrawCall', which stands beside this
      class inside 'QSGBatchRenderer::RhiVisualizer' and cannot be named from
      here.

    What has no ritual
    ------------------

    2 of the 7 functions Qt declares: 1 Qt's library has no name for it, and
    its code in Qt's source does not compile apart from its file; 1 leans on
    'QSGBatchRenderer.

    What to expect
    --------------

    - The C++ QSGBatchRenderer::RhiVisualizer::ClipVis is created at the
      first use, not by 'QSGBatchRenderer::RhiVisualizer::ClipVis(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSGBatchRenderer::RhiVisualizer::ClipVis back gives
      a copy the ritual made for Python, in a new cute
      QSGBatchRenderer::RhiVisualizer::ClipVis.
    - Each name of Qt's QSGBatchRenderer::RhiVisualizer::ClipVis that has no
      cute function yet, 'gather', 'prepare', holds a function that raises
      'NotImplementedError', and its docstring says why.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QRhiCommandBuffer = WAIT['QRhiCommandBuffer']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSGBatchRenderer::RhiVisualizer::ClipVis'

    #  Qt's '~QSGBatchRenderer::RhiVisualizer::ClipVis()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QSGBatchRenderer::RhiVisualizer::ClipVis behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN16QSGBatchRenderer13RhiVisualizer7ClipVisD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSGBatchRenderer::RhiVisualizer::ClipVis,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    visualizer = Field()
    vbuf = Field()
    ibuf = Field()
    ubuf = Field()
    srb = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @visualizer.GET
    def _getVisualizer(self) -> Optional[RhiVisualizer]:
      """
      Reads Qt's data member 'QSGBatchRenderer::RhiVisualizer *
      QSGBatchRenderer::RhiVisualizer::ClipVis::visualizer'.
      """
      #  reads the data member RhiVisualizer *
      #      QSGBatchRenderer::RhiVisualizer::ClipVis::visualizer
      address = self.uglySide.call(
          'ritual_get_16QSGBatchRenderer13RhiVisualizer7ClipVis10visualizer',
      )
      return RhiVisualizer._cuteAt(address)

    @vbuf.GET
    def _getVbuf(self) -> Optional[QRhiBuffer]:
      """
      Reads Qt's data member 'QRhiBuffer *
      QSGBatchRenderer::RhiVisualizer::ClipVis::vbuf'.
      """
      #  reads the data member QRhiBuffer *
      #      QSGBatchRenderer::RhiVisualizer::ClipVis::vbuf
      address = self.uglySide.call(
          'ritual_get_16QSGBatchRenderer13RhiVisualizer7ClipVis4vbuf',
      )
      from ..QtGui import QRhiBuffer
      return QRhiBuffer._cuteAt(address)

    @ibuf.GET
    def _getIbuf(self) -> Optional[QRhiBuffer]:
      """
      Reads Qt's data member 'QRhiBuffer *
      QSGBatchRenderer::RhiVisualizer::ClipVis::ibuf'.
      """
      #  reads the data member QRhiBuffer *
      #      QSGBatchRenderer::RhiVisualizer::ClipVis::ibuf
      address = self.uglySide.call(
          'ritual_get_16QSGBatchRenderer13RhiVisualizer7ClipVis4ibuf',
      )
      from ..QtGui import QRhiBuffer
      return QRhiBuffer._cuteAt(address)

    @ubuf.GET
    def _getUbuf(self) -> Optional[QRhiBuffer]:
      """
      Reads Qt's data member 'QRhiBuffer *
      QSGBatchRenderer::RhiVisualizer::ClipVis::ubuf'.
      """
      #  reads the data member QRhiBuffer *
      #      QSGBatchRenderer::RhiVisualizer::ClipVis::ubuf
      address = self.uglySide.call(
          'ritual_get_16QSGBatchRenderer13RhiVisualizer7ClipVis4ubuf',
      )
      from ..QtGui import QRhiBuffer
      return QRhiBuffer._cuteAt(address)

    @srb.GET
    def _getSrb(self) -> Optional[QRhiShaderResourceBindings]:
      """
      Reads Qt's data member 'QRhiShaderResourceBindings *
      QSGBatchRenderer::RhiVisualizer::ClipVis::srb'.
      """
      #  reads the data member QRhiShaderResourceBindings *
      #      QSGBatchRenderer::RhiVisualizer::ClipVis::srb
      address = self.uglySide.call(
          'ritual_get_16QSGBatchRenderer13RhiVisualizer7ClipVis3srb',
      )
      from ..QtGui import QRhiShaderResourceBindings
      return QRhiShaderResourceBindings._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @visualizer.SET
    def _setVisualizer(self, value: RhiVisualizer) -> None:
      """
      Writes Qt's data member 'QSGBatchRenderer::RhiVisualizer *
      QSGBatchRenderer::RhiVisualizer::ClipVis::visualizer'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (RhiVisualizer, NoneType)):
        raise TypeException('visualizer', value, RhiVisualizer, NoneType)
      #  writes the data member RhiVisualizer *
      #      QSGBatchRenderer::RhiVisualizer::ClipVis::visualizer
      self.uglySide.call(
          'ritual_set_16QSGBatchRenderer13RhiVisualizer7ClipVis10visualizer',
          self._addressOf(value),
      )

    @vbuf.SET
    def _setVbuf(self, value: QRhiBuffer) -> None:
      """
      Writes Qt's data member 'QRhiBuffer *
      QSGBatchRenderer::RhiVisualizer::ClipVis::vbuf'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QRhiBuffer
      if not isinstance(value, (QRhiBuffer, NoneType)):
        raise TypeException('vbuf', value, QRhiBuffer, NoneType)
      #  writes the data member QRhiBuffer *
      #      QSGBatchRenderer::RhiVisualizer::ClipVis::vbuf
      self.uglySide.call(
          'ritual_set_16QSGBatchRenderer13RhiVisualizer7ClipVis4vbuf',
          self._addressOf(value),
      )

    @ibuf.SET
    def _setIbuf(self, value: QRhiBuffer) -> None:
      """
      Writes Qt's data member 'QRhiBuffer *
      QSGBatchRenderer::RhiVisualizer::ClipVis::ibuf'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QRhiBuffer
      if not isinstance(value, (QRhiBuffer, NoneType)):
        raise TypeException('ibuf', value, QRhiBuffer, NoneType)
      #  writes the data member QRhiBuffer *
      #      QSGBatchRenderer::RhiVisualizer::ClipVis::ibuf
      self.uglySide.call(
          'ritual_set_16QSGBatchRenderer13RhiVisualizer7ClipVis4ibuf',
          self._addressOf(value),
      )

    @ubuf.SET
    def _setUbuf(self, value: QRhiBuffer) -> None:
      """
      Writes Qt's data member 'QRhiBuffer *
      QSGBatchRenderer::RhiVisualizer::ClipVis::ubuf'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QRhiBuffer
      if not isinstance(value, (QRhiBuffer, NoneType)):
        raise TypeException('ubuf', value, QRhiBuffer, NoneType)
      #  writes the data member QRhiBuffer *
      #      QSGBatchRenderer::RhiVisualizer::ClipVis::ubuf
      self.uglySide.call(
          'ritual_set_16QSGBatchRenderer13RhiVisualizer7ClipVis4ubuf',
          self._addressOf(value),
      )

    @srb.SET
    def _setSrb(self, value: QRhiShaderResourceBindings) -> None:
      """
      Writes Qt's data member 'QRhiShaderResourceBindings *
      QSGBatchRenderer::RhiVisualizer::ClipVis::srb'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QRhiShaderResourceBindings
      if not isinstance(value, (QRhiShaderResourceBindings, NoneType)):
        raise TypeException(
            'srb', value, QRhiShaderResourceBindings, NoneType)
      #  writes the data member QRhiShaderResourceBindings *
      #      QSGBatchRenderer::RhiVisualizer::ClipVis::srb
      self.uglySide.call(
          'ritual_set_16QSGBatchRenderer13RhiVisualizer7ClipVis3srb',
          self._addressOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ClipVis:
      """
      Gives a new QSGBatchRenderer::RhiVisualizer::ClipVis made by Qt's copy
      constructor: a C++ QSGBatchRenderer::RhiVisualizer::ClipVis of its own,
      which Python owns, holding what this one holds.
      """
      return RhiVisualizer.ClipVis(self)

    def __deepcopy__(self, memo: dict) -> ClipVis:
      """As '__copy__': C++ copies a QSGBatchRenderer::RhiVisualizer::ClipVis whole."""
      return RhiVisualizer.ClipVis(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSGBatchRenderer::RhiVisualizer::ClipVis::ClipVis()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgbatchrenderer-rhivisualizer-clipvis.html
      """
      #  QSGBatchRenderer::RhiVisualizer::ClipVis::ClipVis()
      self._noteCreation(RhiVisualizer.ClipVis, lambda: Rituals.callFrom(
          'QtQuick',
          'ritual_ZN16QSGBatchRenderer13RhiVisualizer7ClipVisC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: RhiVisualizer.ClipVis) -> None:
      """
      Notes what was given, for Qt's
      'QSGBatchRenderer::RhiVisualizer::ClipVis::ClipVis(const
      QSGBatchRenderer::RhiVisualizer::ClipVis &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgbatchrenderer-rhivisualizer-clipvis.html

      Parameters
      ----------

      other : RhiVisualizer.ClipVis
        Passed on as a value: Qt reads the C++
        QSGBatchRenderer::RhiVisualizer::ClipVis, which stays Python's own.
      """
      #  QSGBatchRenderer::RhiVisualizer::ClipVis::ClipVis(const
      #      QSGBatchRenderer::RhiVisualizer::ClipVis &other)
      self._noteCreation(RhiVisualizer.ClipVis, lambda: Rituals.callFrom(
          'QtQuick',
          'ritual_ZN16QSGBatchRenderer13RhiVisualizer7ClipVisC1ERKS1_',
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

    def releaseResources(self) -> None:
      """
      Calls Qt's 'void
      QSGBatchRenderer::RhiVisualizer::ClipVis::releaseResources()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgbatchrenderer-rhivisualizer-clipvis.html
      """
      #  void QSGBatchRenderer::RhiVisualizer::ClipVis::releaseResources()
      self.uglySide.call(
          'ritual_ZN16QSGBatchRenderer13RhiVisualizer7ClipVis16releaseResou'
          'rcesEv',
      )

    @overload(QRhiCommandBuffer)
    @overload(NoneType)
    def render(self, cb: Optional[QRhiCommandBuffer]) -> None:
      """
      Calls Qt's 'void
      QSGBatchRenderer::RhiVisualizer::ClipVis::render(QRhiCommandBuffer
      *cb)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgbatchrenderer-rhivisualizer-clipvis.html

      Parameters
      ----------

      cb : Optional[QRhiCommandBuffer]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  void QSGBatchRenderer::RhiVisualizer::ClipVis::render(
      #      QRhiCommandBuffer *cb)
      self.uglySide.call(
          'ritual_ZN16QSGBatchRenderer13RhiVisualizer7ClipVis6renderEP17QRh'
          'iCommandBuffer',
          self._addressOf(cb),
      )

    @staticmethod
    def gather(*__, **_) -> Never:
      """
      Qt's 'void QSGBatchRenderer::RhiVisualizer::ClipVis::gather(QSGNode
      *node)': Qt's library has no name for it, and its code in Qt's source
      does not compile apart from its file: use of undeclared identifier
      'fillVertexIndex'.
      """
      raise NotImplementedError(
          "'QSGBatchRenderer.RhiVisualizer.ClipVis.gather' has no cute "
          "function yet. Qt's 'void "
          "QSGBatchRenderer::RhiVisualizer::ClipVis::gather(QSGNode "
          "*node)': Qt's library has no name for it, and its code in Qt's "
          "source does not compile apart from its file: use of undeclared "
          "identifier 'fillVertexIndex'.")

    @staticmethod
    def prepare(*__, **_) -> Never:
      """
      Qt's 'void QSGBatchRenderer::RhiVisualizer::ClipVis::prepare(QSGNode
      *node, RhiVisualizer *visualizer, QRhi *rhi, QRhiResourceUpdateBatch
      *u)': leans on
      'QSGBatchRenderer::RhiVisualizer::ClipVis::gather(QSGNode*)', which
      Qt's source does not mark for use from outside Qt and has no code for
      that could be taken.
      """
      raise NotImplementedError(
          "'QSGBatchRenderer.RhiVisualizer.ClipVis.prepare' has no cute "
          "function yet. Qt's 'void "
          "QSGBatchRenderer::RhiVisualizer::ClipVis::prepare(QSGNode *node, "
          "RhiVisualizer *visualizer, QRhi *rhi, QRhiResourceUpdateBatch "
          "*u)': leans on "
          "'QSGBatchRenderer::RhiVisualizer::ClipVis::gather(QSGNode*)', "
          "which Qt's source does not mark for use from outside Qt and has "
          "no code for that could be taken.")

  class DrawCall(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSGBatchRenderer::RhiVisualizer::DrawCall: a plain
    Python object standing in front of one C++
    QSGBatchRenderer::RhiVisualizer::DrawCall.

    C++ hands a QSGBatchRenderer::RhiVisualizer::DrawCall around as a copy,
    so every C++ QSGBatchRenderer::RhiVisualizer::DrawCall behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QSGBatchRenderer::RhiVisualizer::DrawCall yet. It can
    be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSGBatchRenderer::RhiVisualizer::DrawCall::~DrawCall()': the
      destructor: Python removes its C++
      QSGBatchRenderer::RhiVisualizer::DrawCall by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QSGBatchRenderer::RhiVisualizer::DrawCall is created at the
      first use, not by 'QSGBatchRenderer::RhiVisualizer::DrawCall(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSGBatchRenderer::RhiVisualizer::DrawCall back
      gives a copy the ritual made for Python, in a new cute
      QSGBatchRenderer::RhiVisualizer::DrawCall.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSGBatchRenderer::RhiVisualizer::DrawCall'

    #  Qt's '~QSGBatchRenderer::RhiVisualizer::DrawCall()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QSGBatchRenderer::RhiVisualizer::DrawCall behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN16QSGBatchRenderer13RhiVisualizer8DrawCallD1Ev')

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

    def __copy__(self) -> DrawCall:
      """
      Gives a new QSGBatchRenderer::RhiVisualizer::DrawCall made by Qt's copy
      constructor: a C++ QSGBatchRenderer::RhiVisualizer::DrawCall of its
      own, which Python owns, holding what this one holds.
      """
      return RhiVisualizer.DrawCall(self)

    def __deepcopy__(self, memo: dict) -> DrawCall:
      """As '__copy__': C++ copies a QSGBatchRenderer::RhiVisualizer::DrawCall whole."""
      return RhiVisualizer.DrawCall(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSGBatchRenderer::RhiVisualizer::DrawCall::DrawCall()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgbatchrenderer-rhivisualizer-drawcall.html
      """
      #  QSGBatchRenderer::RhiVisualizer::DrawCall::DrawCall()
      self._noteCreation(RhiVisualizer.DrawCall, lambda: Rituals.callFrom(
          'QtQuick',
          'ritual_ZN16QSGBatchRenderer13RhiVisualizer8DrawCallC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: RhiVisualizer.DrawCall) -> None:
      """
      Notes what was given, for Qt's
      'QSGBatchRenderer::RhiVisualizer::DrawCall::DrawCall(const
      QSGBatchRenderer::RhiVisualizer::DrawCall &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgbatchrenderer-rhivisualizer-drawcall.html

      Parameters
      ----------

      other : RhiVisualizer.DrawCall
        Passed on as a value: Qt reads the C++
        QSGBatchRenderer::RhiVisualizer::DrawCall, which stays Python's own.
      """
      #  QSGBatchRenderer::RhiVisualizer::DrawCall::DrawCall(const
      #      QSGBatchRenderer::RhiVisualizer::DrawCall &other)
      self._noteCreation(RhiVisualizer.DrawCall, lambda: Rituals.callFrom(
          'QtQuick',
          'ritual_ZN16QSGBatchRenderer13RhiVisualizer8DrawCallC1ERKS1_',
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

  #  Qt's 'QList<QSGBatchRenderer::RhiVisualizer::DrawCall>': the list of
  #  QSGBatchRenderer::RhiVisualizer::DrawCall, which 'QList[DrawCall]'
  #  gives. It is made here, so that there is one as soon as there can be a
  #  QSGBatchRenderer::RhiVisualizer::DrawCall.
  QList.createSpecialization(
      DrawCall, 'value',
      make='ritual_list_make_QSGBatchRenderer__RhiVisualizer__DrawCall',
      add='ritual_list_add_QSGBatchRenderer__RhiVisualizer__DrawCall',
      size='ritual_list_size_QSGBatchRenderer__RhiVisualizer__DrawCall',
      at='ritual_list_at_QSGBatchRenderer__RhiVisualizer__DrawCall',
      drop='ritual_list_drop_QSGBatchRenderer__RhiVisualizer__DrawCall',
  )

  class Fade(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSGBatchRenderer::RhiVisualizer::Fade: a plain
    Python object standing in front of one C++
    QSGBatchRenderer::RhiVisualizer::Fade.

    C++ hands a QSGBatchRenderer::RhiVisualizer::Fade around as a copy, so
    every C++ QSGBatchRenderer::RhiVisualizer::Fade behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QSGBatchRenderer::RhiVisualizer::Fade that has a
    ritual and that Python can call so far, 3 names in all: 'prepare',
    'releaseResources', 'render'. It can be made from Python, in 2 ways; see
    '__init__'. The data members of Qt's
    QSGBatchRenderer::RhiVisualizer::Fade that Python can read are
    attributes, 5 in all: 'visualizer', 'vbuf', 'ubuf', 'ps', 'srb'; see the
    section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSGBatchRenderer::RhiVisualizer::Fade::~Fade()': the destructor:
      Python removes its C++ QSGBatchRenderer::RhiVisualizer::Fade by it, and
      has no other use for it.

    What to expect
    --------------

    - The C++ QSGBatchRenderer::RhiVisualizer::Fade is created at the first
      use, not by 'QSGBatchRenderer::RhiVisualizer::Fade(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSGBatchRenderer::RhiVisualizer::Fade back gives a
      copy the ritual made for Python, in a new cute
      QSGBatchRenderer::RhiVisualizer::Fade.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QRhi = WAIT['QRhi']
      QRhiCommandBuffer = WAIT['QRhiCommandBuffer']
      QRhiRenderPassDescriptor = WAIT['QRhiRenderPassDescriptor']
      QRhiResourceUpdateBatch = WAIT['QRhiResourceUpdateBatch']
      RhiVisualizer = WAIT['QSGBatchRenderer.RhiVisualizer']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSGBatchRenderer::RhiVisualizer::Fade'

    #  Qt's '~QSGBatchRenderer::RhiVisualizer::Fade()'. Naming it makes this
    #  a value class: Python owns every C++
    #  QSGBatchRenderer::RhiVisualizer::Fade behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = 'ritual_ZN16QSGBatchRenderer13RhiVisualizer4FadeD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSGBatchRenderer::RhiVisualizer::Fade, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    visualizer = Field()
    vbuf = Field()
    ubuf = Field()
    ps = Field()
    srb = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @visualizer.GET
    def _getVisualizer(self) -> Optional[RhiVisualizer]:
      """
      Reads Qt's data member 'QSGBatchRenderer::RhiVisualizer *
      QSGBatchRenderer::RhiVisualizer::Fade::visualizer'.
      """
      #  reads the data member RhiVisualizer *
      #      QSGBatchRenderer::RhiVisualizer::Fade::visualizer
      address = self.uglySide.call(
          'ritual_get_16QSGBatchRenderer13RhiVisualizer4Fade10visualizer',
      )
      return RhiVisualizer._cuteAt(address)

    @vbuf.GET
    def _getVbuf(self) -> Optional[QRhiBuffer]:
      """
      Reads Qt's data member 'QRhiBuffer *
      QSGBatchRenderer::RhiVisualizer::Fade::vbuf'.
      """
      #  reads the data member QRhiBuffer *
      #      QSGBatchRenderer::RhiVisualizer::Fade::vbuf
      address = self.uglySide.call(
          'ritual_get_16QSGBatchRenderer13RhiVisualizer4Fade4vbuf',
      )
      from ..QtGui import QRhiBuffer
      return QRhiBuffer._cuteAt(address)

    @ubuf.GET
    def _getUbuf(self) -> Optional[QRhiBuffer]:
      """
      Reads Qt's data member 'QRhiBuffer *
      QSGBatchRenderer::RhiVisualizer::Fade::ubuf'.
      """
      #  reads the data member QRhiBuffer *
      #      QSGBatchRenderer::RhiVisualizer::Fade::ubuf
      address = self.uglySide.call(
          'ritual_get_16QSGBatchRenderer13RhiVisualizer4Fade4ubuf',
      )
      from ..QtGui import QRhiBuffer
      return QRhiBuffer._cuteAt(address)

    @ps.GET
    def _getPs(self) -> Optional[QRhiGraphicsPipeline]:
      """
      Reads Qt's data member 'QRhiGraphicsPipeline *
      QSGBatchRenderer::RhiVisualizer::Fade::ps'.
      """
      #  reads the data member QRhiGraphicsPipeline *
      #      QSGBatchRenderer::RhiVisualizer::Fade::ps
      address = self.uglySide.call(
          'ritual_get_16QSGBatchRenderer13RhiVisualizer4Fade2ps',
      )
      from ..QtGui import QRhiGraphicsPipeline
      return QRhiGraphicsPipeline._cuteAt(address)

    @srb.GET
    def _getSrb(self) -> Optional[QRhiShaderResourceBindings]:
      """
      Reads Qt's data member 'QRhiShaderResourceBindings *
      QSGBatchRenderer::RhiVisualizer::Fade::srb'.
      """
      #  reads the data member QRhiShaderResourceBindings *
      #      QSGBatchRenderer::RhiVisualizer::Fade::srb
      address = self.uglySide.call(
          'ritual_get_16QSGBatchRenderer13RhiVisualizer4Fade3srb',
      )
      from ..QtGui import QRhiShaderResourceBindings
      return QRhiShaderResourceBindings._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @visualizer.SET
    def _setVisualizer(self, value: RhiVisualizer) -> None:
      """
      Writes Qt's data member 'QSGBatchRenderer::RhiVisualizer *
      QSGBatchRenderer::RhiVisualizer::Fade::visualizer'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (RhiVisualizer, NoneType)):
        raise TypeException('visualizer', value, RhiVisualizer, NoneType)
      #  writes the data member RhiVisualizer *
      #      QSGBatchRenderer::RhiVisualizer::Fade::visualizer
      self.uglySide.call(
          'ritual_set_16QSGBatchRenderer13RhiVisualizer4Fade10visualizer',
          self._addressOf(value),
      )

    @vbuf.SET
    def _setVbuf(self, value: QRhiBuffer) -> None:
      """
      Writes Qt's data member 'QRhiBuffer *
      QSGBatchRenderer::RhiVisualizer::Fade::vbuf'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QRhiBuffer
      if not isinstance(value, (QRhiBuffer, NoneType)):
        raise TypeException('vbuf', value, QRhiBuffer, NoneType)
      #  writes the data member QRhiBuffer *
      #      QSGBatchRenderer::RhiVisualizer::Fade::vbuf
      self.uglySide.call(
          'ritual_set_16QSGBatchRenderer13RhiVisualizer4Fade4vbuf',
          self._addressOf(value),
      )

    @ubuf.SET
    def _setUbuf(self, value: QRhiBuffer) -> None:
      """
      Writes Qt's data member 'QRhiBuffer *
      QSGBatchRenderer::RhiVisualizer::Fade::ubuf'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QRhiBuffer
      if not isinstance(value, (QRhiBuffer, NoneType)):
        raise TypeException('ubuf', value, QRhiBuffer, NoneType)
      #  writes the data member QRhiBuffer *
      #      QSGBatchRenderer::RhiVisualizer::Fade::ubuf
      self.uglySide.call(
          'ritual_set_16QSGBatchRenderer13RhiVisualizer4Fade4ubuf',
          self._addressOf(value),
      )

    @ps.SET
    def _setPs(self, value: QRhiGraphicsPipeline) -> None:
      """
      Writes Qt's data member 'QRhiGraphicsPipeline *
      QSGBatchRenderer::RhiVisualizer::Fade::ps'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QRhiGraphicsPipeline
      if not isinstance(value, (QRhiGraphicsPipeline, NoneType)):
        raise TypeException('ps', value, QRhiGraphicsPipeline, NoneType)
      #  writes the data member QRhiGraphicsPipeline *
      #      QSGBatchRenderer::RhiVisualizer::Fade::ps
      self.uglySide.call(
          'ritual_set_16QSGBatchRenderer13RhiVisualizer4Fade2ps',
          self._addressOf(value),
      )

    @srb.SET
    def _setSrb(self, value: QRhiShaderResourceBindings) -> None:
      """
      Writes Qt's data member 'QRhiShaderResourceBindings *
      QSGBatchRenderer::RhiVisualizer::Fade::srb'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QRhiShaderResourceBindings
      if not isinstance(value, (QRhiShaderResourceBindings, NoneType)):
        raise TypeException(
            'srb', value, QRhiShaderResourceBindings, NoneType)
      #  writes the data member QRhiShaderResourceBindings *
      #      QSGBatchRenderer::RhiVisualizer::Fade::srb
      self.uglySide.call(
          'ritual_set_16QSGBatchRenderer13RhiVisualizer4Fade3srb',
          self._addressOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Fade:
      """
      Gives a new QSGBatchRenderer::RhiVisualizer::Fade made by Qt's copy
      constructor: a C++ QSGBatchRenderer::RhiVisualizer::Fade of its own,
      which Python owns, holding what this one holds.
      """
      return RhiVisualizer.Fade(self)

    def __deepcopy__(self, memo: dict) -> Fade:
      """As '__copy__': C++ copies a QSGBatchRenderer::RhiVisualizer::Fade whole."""
      return RhiVisualizer.Fade(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSGBatchRenderer::RhiVisualizer::Fade::Fade()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgbatchrenderer-rhivisualizer-fade.html#Fade
      """
      #  QSGBatchRenderer::RhiVisualizer::Fade::Fade()
      self._noteCreation(RhiVisualizer.Fade, lambda: Rituals.callFrom(
          'QtQuick', 'ritual_ZN16QSGBatchRenderer13RhiVisualizer4FadeC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: RhiVisualizer.Fade) -> None:
      """
      Notes what was given, for Qt's
      'QSGBatchRenderer::RhiVisualizer::Fade::Fade(const
      QSGBatchRenderer::RhiVisualizer::Fade &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgbatchrenderer-rhivisualizer-fade.html#Fade

      Parameters
      ----------

      other : RhiVisualizer.Fade
        Passed on as a value: Qt reads the C++
        QSGBatchRenderer::RhiVisualizer::Fade, which stays Python's own.
      """
      #  QSGBatchRenderer::RhiVisualizer::Fade::Fade(const
      #      QSGBatchRenderer::RhiVisualizer::Fade &other)
      self._noteCreation(RhiVisualizer.Fade, lambda: Rituals.callFrom(
          'QtQuick',
          'ritual_ZN16QSGBatchRenderer13RhiVisualizer4FadeC1ERKS1_',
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

    @overload(
        RhiVisualizer, QRhi, QRhiResourceUpdateBatch,
        QRhiRenderPassDescriptor,
    )
    @overload(RhiVisualizer, QRhi, QRhiResourceUpdateBatch, NoneType)
    @overload(RhiVisualizer, QRhi, NoneType, QRhiRenderPassDescriptor)
    @overload(RhiVisualizer, QRhi, NoneType, NoneType)
    @overload(
        RhiVisualizer, NoneType, QRhiResourceUpdateBatch,
        QRhiRenderPassDescriptor,
    )
    @overload(RhiVisualizer, NoneType, QRhiResourceUpdateBatch, NoneType)
    @overload(RhiVisualizer, NoneType, NoneType, QRhiRenderPassDescriptor)
    @overload(RhiVisualizer, NoneType, NoneType, NoneType)
    @overload(
        NoneType, QRhi, QRhiResourceUpdateBatch, QRhiRenderPassDescriptor,
    )
    @overload(NoneType, QRhi, QRhiResourceUpdateBatch, NoneType)
    @overload(NoneType, QRhi, NoneType, QRhiRenderPassDescriptor)
    @overload(NoneType, QRhi, NoneType, NoneType)
    @overload(
        NoneType, NoneType, QRhiResourceUpdateBatch,
        QRhiRenderPassDescriptor,
    )
    @overload(NoneType, NoneType, QRhiResourceUpdateBatch, NoneType)
    @overload(NoneType, NoneType, NoneType, QRhiRenderPassDescriptor)
    @overload(NoneType, NoneType, NoneType, NoneType)
    def prepare(
        self,
        visualizer: Optional[RhiVisualizer],
        rhi: Optional[QRhi],
        u: Optional[QRhiResourceUpdateBatch],
        rpDesc: Optional[QRhiRenderPassDescriptor],
    ) -> None:
      """
      Calls Qt's 'void
      QSGBatchRenderer::RhiVisualizer::Fade::prepare(RhiVisualizer
      *visualizer, QRhi *rhi, QRhiResourceUpdateBatch *u,
      QRhiRenderPassDescriptor *rpDesc)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgbatchrenderer-rhivisualizer-fade.html#prepare

      Parameters
      ----------

      visualizer : Optional[RhiVisualizer]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      rhi : Optional[QRhi]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      u : Optional[QRhiResourceUpdateBatch]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      rpDesc : Optional[QRhiRenderPassDescriptor]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  void QSGBatchRenderer::RhiVisualizer::Fade::prepare(RhiVisualizer
      #      *visualizer, QRhi *rhi, QRhiResourceUpdateBatch *u,
      #      QRhiRenderPassDescriptor *rpDesc)
      self.uglySide.call(
          'ritual_ZN16QSGBatchRenderer13RhiVisualizer4Fade7prepareEPS0_P4QR'
          'hiP23QRhiResourceUpdateBatchP24QRhiRenderPassDescriptor',
          self._addressOf(visualizer), self._addressOf(rhi),
          self._addressOf(u), self._addressOf(rpDesc),
      )

    def releaseResources(self) -> None:
      """
      Calls Qt's 'void
      QSGBatchRenderer::RhiVisualizer::Fade::releaseResources()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgbatchrenderer-rhivisualizer-fade.html
      """
      #  void QSGBatchRenderer::RhiVisualizer::Fade::releaseResources()
      self.uglySide.call(
          'ritual_ZN16QSGBatchRenderer13RhiVisualizer4Fade16releaseResource'
          'sEv',
      )

    @overload(QRhiCommandBuffer)
    @overload(NoneType)
    def render(self, cb: Optional[QRhiCommandBuffer]) -> None:
      """
      Calls Qt's 'void
      QSGBatchRenderer::RhiVisualizer::Fade::render(QRhiCommandBuffer *cb)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgbatchrenderer-rhivisualizer-fade.html#render

      Parameters
      ----------

      cb : Optional[QRhiCommandBuffer]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  void QSGBatchRenderer::RhiVisualizer::Fade::render(QRhiCommandBuffer
      #      *cb)
      self.uglySide.call(
          'ritual_ZN16QSGBatchRenderer13RhiVisualizer4Fade6renderEP17QRhiCo'
          'mmandBuffer',
          self._addressOf(cb),
      )

  class OverdrawVis(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSGBatchRenderer::RhiVisualizer::OverdrawVis: a
    plain Python object standing in front of one C++
    QSGBatchRenderer::RhiVisualizer::OverdrawVis.

    C++ hands a QSGBatchRenderer::RhiVisualizer::OverdrawVis around as a
    copy, so every C++ QSGBatchRenderer::RhiVisualizer::OverdrawVis behind a
    cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QSGBatchRenderer::RhiVisualizer::OverdrawVis that
    has a ritual and that Python can call so far, 2 names in all:
    'releaseResources', 'render'. It can be made from Python, in 2 ways; see
    '__init__'. The data members of Qt's
    QSGBatchRenderer::RhiVisualizer::OverdrawVis that Python can read are
    attributes, 7 in all: 'visualizer', 'vbuf', 'ibuf', 'ubuf', 'srb',
    'step', 'rotation'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSGBatchRenderer::RhiVisualizer::OverdrawVis::~OverdrawVis()':
      the destructor: Python removes its C++
      QSGBatchRenderer::RhiVisualizer::OverdrawVis by it, and has no other
      use for it.
    - Qt's 'reads the data member QList<DrawCall>
      QSGBatchRenderer::RhiVisualizer::OverdrawVis::drawCalls': a list of
      'QSGBatchRenderer::RhiVisualizer::DrawCall': names
      'QSGBatchRenderer::RhiVisualizer::DrawCall', which stands beside this
      class inside 'QSGBatchRenderer::RhiVisualizer' and cannot be named from
      here.

    What has no ritual
    ------------------

    2 of the 7 functions Qt declares: 1 Qt's library has no name for it, and
    its code in Qt's source does not compile apart from its file; 1 leans on
    'QSGBatchRenderer.

    What to expect
    --------------

    - The C++ QSGBatchRenderer::RhiVisualizer::OverdrawVis is created at the
      first use, not by 'QSGBatchRenderer::RhiVisualizer::OverdrawVis(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSGBatchRenderer::RhiVisualizer::OverdrawVis back
      gives a copy the ritual made for Python, in a new cute
      QSGBatchRenderer::RhiVisualizer::OverdrawVis.
    - Each name of Qt's QSGBatchRenderer::RhiVisualizer::OverdrawVis that has
      no cute function yet, 'gather', 'prepare', holds a function that raises
      'NotImplementedError', and its docstring says why.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QRhiCommandBuffer = WAIT['QRhiCommandBuffer']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSGBatchRenderer::RhiVisualizer::OverdrawVis'

    #  Qt's '~QSGBatchRenderer::RhiVisualizer::OverdrawVis()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QSGBatchRenderer::RhiVisualizer::OverdrawVis behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN16QSGBatchRenderer13RhiVisualizer11OverdrawVisD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSGBatchRenderer::RhiVisualizer::OverdrawVis,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    visualizer = Field()
    vbuf = Field()
    ibuf = Field()
    ubuf = Field()
    srb = Field()
    step = Field()
    rotation = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @visualizer.GET
    def _getVisualizer(self) -> Optional[RhiVisualizer]:
      """
      Reads Qt's data member 'QSGBatchRenderer::RhiVisualizer *
      QSGBatchRenderer::RhiVisualizer::OverdrawVis::visualizer'.
      """
      #  reads the data member RhiVisualizer *
      #      QSGBatchRenderer::RhiVisualizer::OverdrawVis::visualizer
      address = self.uglySide.call(
          'ritual_get_16QSGBatchRenderer13RhiVisualizer11OverdrawVis10visua'
          'lizer',
      )
      return RhiVisualizer._cuteAt(address)

    @vbuf.GET
    def _getVbuf(self) -> Optional[QRhiBuffer]:
      """
      Reads Qt's data member 'QRhiBuffer *
      QSGBatchRenderer::RhiVisualizer::OverdrawVis::vbuf'.
      """
      #  reads the data member QRhiBuffer *
      #      QSGBatchRenderer::RhiVisualizer::OverdrawVis::vbuf
      address = self.uglySide.call(
          'ritual_get_16QSGBatchRenderer13RhiVisualizer11OverdrawVis4vbuf',
      )
      from ..QtGui import QRhiBuffer
      return QRhiBuffer._cuteAt(address)

    @ibuf.GET
    def _getIbuf(self) -> Optional[QRhiBuffer]:
      """
      Reads Qt's data member 'QRhiBuffer *
      QSGBatchRenderer::RhiVisualizer::OverdrawVis::ibuf'.
      """
      #  reads the data member QRhiBuffer *
      #      QSGBatchRenderer::RhiVisualizer::OverdrawVis::ibuf
      address = self.uglySide.call(
          'ritual_get_16QSGBatchRenderer13RhiVisualizer11OverdrawVis4ibuf',
      )
      from ..QtGui import QRhiBuffer
      return QRhiBuffer._cuteAt(address)

    @ubuf.GET
    def _getUbuf(self) -> Optional[QRhiBuffer]:
      """
      Reads Qt's data member 'QRhiBuffer *
      QSGBatchRenderer::RhiVisualizer::OverdrawVis::ubuf'.
      """
      #  reads the data member QRhiBuffer *
      #      QSGBatchRenderer::RhiVisualizer::OverdrawVis::ubuf
      address = self.uglySide.call(
          'ritual_get_16QSGBatchRenderer13RhiVisualizer11OverdrawVis4ubuf',
      )
      from ..QtGui import QRhiBuffer
      return QRhiBuffer._cuteAt(address)

    @srb.GET
    def _getSrb(self) -> Optional[QRhiShaderResourceBindings]:
      """
      Reads Qt's data member 'QRhiShaderResourceBindings *
      QSGBatchRenderer::RhiVisualizer::OverdrawVis::srb'.
      """
      #  reads the data member QRhiShaderResourceBindings *
      #      QSGBatchRenderer::RhiVisualizer::OverdrawVis::srb
      address = self.uglySide.call(
          'ritual_get_16QSGBatchRenderer13RhiVisualizer11OverdrawVis3srb',
      )
      from ..QtGui import QRhiShaderResourceBindings
      return QRhiShaderResourceBindings._cuteAt(address)

    @step.GET
    def _getStep(self) -> float:
      """
      Reads Qt's data member 'float
      QSGBatchRenderer::RhiVisualizer::OverdrawVis::step'.
      """
      #  reads the data member float
      #      QSGBatchRenderer::RhiVisualizer::OverdrawVis::step
      return self.uglySide.call(
          'ritual_get_16QSGBatchRenderer13RhiVisualizer11OverdrawVis4step',
      )

    @rotation.GET
    def _getRotation(self) -> QMatrix4x4:
      """
      Reads Qt's data member 'QMatrix4x4
      QSGBatchRenderer::RhiVisualizer::OverdrawVis::rotation' in place: what
      it gives stands for the member itself, and a change made through it
      changes this QSGBatchRenderer::RhiVisualizer::OverdrawVis. It keeps
      this object alive while it is held.
      """
      #  reads the data member QMatrix4x4
      #      QSGBatchRenderer::RhiVisualizer::OverdrawVis::rotation
      address = self.uglySide.call(
          'ritual_get_16QSGBatchRenderer13RhiVisualizer11OverdrawVis8rotati'
          'on',
      )
      from ..QtGui import QMatrix4x4
      return QMatrix4x4._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @visualizer.SET
    def _setVisualizer(self, value: RhiVisualizer) -> None:
      """
      Writes Qt's data member 'QSGBatchRenderer::RhiVisualizer *
      QSGBatchRenderer::RhiVisualizer::OverdrawVis::visualizer'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (RhiVisualizer, NoneType)):
        raise TypeException('visualizer', value, RhiVisualizer, NoneType)
      #  writes the data member RhiVisualizer *
      #      QSGBatchRenderer::RhiVisualizer::OverdrawVis::visualizer
      self.uglySide.call(
          'ritual_set_16QSGBatchRenderer13RhiVisualizer11OverdrawVis10visua'
          'lizer',
          self._addressOf(value),
      )

    @vbuf.SET
    def _setVbuf(self, value: QRhiBuffer) -> None:
      """
      Writes Qt's data member 'QRhiBuffer *
      QSGBatchRenderer::RhiVisualizer::OverdrawVis::vbuf'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QRhiBuffer
      if not isinstance(value, (QRhiBuffer, NoneType)):
        raise TypeException('vbuf', value, QRhiBuffer, NoneType)
      #  writes the data member QRhiBuffer *
      #      QSGBatchRenderer::RhiVisualizer::OverdrawVis::vbuf
      self.uglySide.call(
          'ritual_set_16QSGBatchRenderer13RhiVisualizer11OverdrawVis4vbuf',
          self._addressOf(value),
      )

    @ibuf.SET
    def _setIbuf(self, value: QRhiBuffer) -> None:
      """
      Writes Qt's data member 'QRhiBuffer *
      QSGBatchRenderer::RhiVisualizer::OverdrawVis::ibuf'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QRhiBuffer
      if not isinstance(value, (QRhiBuffer, NoneType)):
        raise TypeException('ibuf', value, QRhiBuffer, NoneType)
      #  writes the data member QRhiBuffer *
      #      QSGBatchRenderer::RhiVisualizer::OverdrawVis::ibuf
      self.uglySide.call(
          'ritual_set_16QSGBatchRenderer13RhiVisualizer11OverdrawVis4ibuf',
          self._addressOf(value),
      )

    @ubuf.SET
    def _setUbuf(self, value: QRhiBuffer) -> None:
      """
      Writes Qt's data member 'QRhiBuffer *
      QSGBatchRenderer::RhiVisualizer::OverdrawVis::ubuf'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QRhiBuffer
      if not isinstance(value, (QRhiBuffer, NoneType)):
        raise TypeException('ubuf', value, QRhiBuffer, NoneType)
      #  writes the data member QRhiBuffer *
      #      QSGBatchRenderer::RhiVisualizer::OverdrawVis::ubuf
      self.uglySide.call(
          'ritual_set_16QSGBatchRenderer13RhiVisualizer11OverdrawVis4ubuf',
          self._addressOf(value),
      )

    @srb.SET
    def _setSrb(self, value: QRhiShaderResourceBindings) -> None:
      """
      Writes Qt's data member 'QRhiShaderResourceBindings *
      QSGBatchRenderer::RhiVisualizer::OverdrawVis::srb'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QRhiShaderResourceBindings
      if not isinstance(value, (QRhiShaderResourceBindings, NoneType)):
        raise TypeException(
            'srb', value, QRhiShaderResourceBindings, NoneType)
      #  writes the data member QRhiShaderResourceBindings *
      #      QSGBatchRenderer::RhiVisualizer::OverdrawVis::srb
      self.uglySide.call(
          'ritual_set_16QSGBatchRenderer13RhiVisualizer11OverdrawVis3srb',
          self._addressOf(value),
      )

    @step.SET
    def _setStep(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QSGBatchRenderer::RhiVisualizer::OverdrawVis::step'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('step', value, int, float)
      #  writes the data member float
      #      QSGBatchRenderer::RhiVisualizer::OverdrawVis::step
      self.uglySide.call(
          'ritual_set_16QSGBatchRenderer13RhiVisualizer11OverdrawVis4step',
          value,
      )

    @rotation.SET
    def _setRotation(self, value: QMatrix4x4) -> None:
      """
      Writes Qt's data member 'QMatrix4x4
      QSGBatchRenderer::RhiVisualizer::OverdrawVis::rotation'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QMatrix4x4
      if not isinstance(value, QMatrix4x4):
        raise TypeException('rotation', value, QMatrix4x4)
      #  writes the data member QMatrix4x4
      #      QSGBatchRenderer::RhiVisualizer::OverdrawVis::rotation
      self.uglySide.call(
          'ritual_set_16QSGBatchRenderer13RhiVisualizer11OverdrawVis8rotati'
          'on',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> OverdrawVis:
      """
      Gives a new QSGBatchRenderer::RhiVisualizer::OverdrawVis made by Qt's
      copy constructor: a C++ QSGBatchRenderer::RhiVisualizer::OverdrawVis of
      its own, which Python owns, holding what this one holds.
      """
      return RhiVisualizer.OverdrawVis(self)

    def __deepcopy__(self, memo: dict) -> OverdrawVis:
      """As '__copy__': C++ copies a QSGBatchRenderer::RhiVisualizer::OverdrawVis whole."""
      return RhiVisualizer.OverdrawVis(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSGBatchRenderer::RhiVisualizer::OverdrawVis::OverdrawVis()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgbatchrenderer-rhivisualizer-overdrawvis.html
      """
      #  QSGBatchRenderer::RhiVisualizer::OverdrawVis::OverdrawVis()
      self._noteCreation(RhiVisualizer.OverdrawVis, lambda: Rituals.callFrom(
          'QtQuick',
          'ritual_ZN16QSGBatchRenderer13RhiVisualizer11OverdrawVisC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: RhiVisualizer.OverdrawVis) -> None:
      """
      Notes what was given, for Qt's
      'QSGBatchRenderer::RhiVisualizer::OverdrawVis::OverdrawVis(const
      QSGBatchRenderer::RhiVisualizer::OverdrawVis &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgbatchrenderer-rhivisualizer-overdrawvis.html

      Parameters
      ----------

      other : RhiVisualizer.OverdrawVis
        Passed on as a value: Qt reads the C++
        QSGBatchRenderer::RhiVisualizer::OverdrawVis, which stays Python's
        own.
      """
      #  QSGBatchRenderer::RhiVisualizer::OverdrawVis::OverdrawVis(const
      #      QSGBatchRenderer::RhiVisualizer::OverdrawVis &other)
      self._noteCreation(RhiVisualizer.OverdrawVis, lambda: Rituals.callFrom(
          'QtQuick',
          'ritual_ZN16QSGBatchRenderer13RhiVisualizer11OverdrawVisC1ERKS1_',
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

    def releaseResources(self) -> None:
      """
      Calls Qt's 'void
      QSGBatchRenderer::RhiVisualizer::OverdrawVis::releaseResources()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgbatchrenderer-rhivisualizer-overdrawvis.html
      """
      #  void
      #      QSGBatchRenderer::RhiVisualizer::OverdrawVis::releaseResources()
      self.uglySide.call(
          'ritual_ZN16QSGBatchRenderer13RhiVisualizer11OverdrawVis16release'
          'ResourcesEv',
      )

    @overload(QRhiCommandBuffer)
    @overload(NoneType)
    def render(self, cb: Optional[QRhiCommandBuffer]) -> None:
      """
      Calls Qt's 'void
      QSGBatchRenderer::RhiVisualizer::OverdrawVis::render(QRhiCommandBuffer
      *cb)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgbatchrenderer-rhivisualizer-overdrawvis.html

      Parameters
      ----------

      cb : Optional[QRhiCommandBuffer]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  void QSGBatchRenderer::RhiVisualizer::OverdrawVis::render(
      #      QRhiCommandBuffer *cb)
      self.uglySide.call(
          'ritual_ZN16QSGBatchRenderer13RhiVisualizer11OverdrawVis6renderEP'
          '17QRhiCommandBuffer',
          self._addressOf(cb),
      )

    @staticmethod
    def gather(*__, **_) -> Never:
      """
      Qt's 'void QSGBatchRenderer::RhiVisualizer::OverdrawVis::gather(Node
      *n)': Qt's library has no name for it, and its code in Qt's source does
      not compile apart from its file: use of undeclared identifier
      'qsg_matrixForRoot'.
      """
      raise NotImplementedError(
          "'QSGBatchRenderer.RhiVisualizer.OverdrawVis.gather' has no cute "
          "function yet. Qt's 'void "
          "QSGBatchRenderer::RhiVisualizer::OverdrawVis::gather(Node *n)': "
          "Qt's library has no name for it, and its code in Qt's source "
          "does not compile apart from its file: use of undeclared "
          "identifier 'qsg_matrixForRoot'.")

    @staticmethod
    def prepare(*__, **_) -> Never:
      """
      Qt's 'void QSGBatchRenderer::RhiVisualizer::OverdrawVis::prepare(Node
      *n, RhiVisualizer *visualizer, QRhi *rhi, QRhiResourceUpdateBatch *u)':
      leans on 'QSGBatchRenderer::RhiVisualizer::OverdrawVis::gather(
      QSGBatchRenderer::Node*)', which Qt's source does not mark for use from
      outside Qt and has no code for that could be taken.
      """
      raise NotImplementedError(
          "'QSGBatchRenderer.RhiVisualizer.OverdrawVis.prepare' has no cute "
          "function yet. Qt's 'void "
          "QSGBatchRenderer::RhiVisualizer::OverdrawVis::prepare(Node *n, "
          "RhiVisualizer *visualizer, QRhi *rhi, QRhiResourceUpdateBatch "
          "*u)': leans on "
          "'QSGBatchRenderer::RhiVisualizer::OverdrawVis::gather(QSGBatchRen"
          "derer::Node*)', which Qt's source does not mark for use from "
          "outside Qt and has no code for that could be taken.")

  class PipelineCache(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSGBatchRenderer::RhiVisualizer::PipelineCache: a
    plain Python object standing in front of one C++
    QSGBatchRenderer::RhiVisualizer::PipelineCache.

    C++ hands a QSGBatchRenderer::RhiVisualizer::PipelineCache around as a
    copy, so every C++ QSGBatchRenderer::RhiVisualizer::PipelineCache behind
    a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QSGBatchRenderer::RhiVisualizer::PipelineCache
    that has a ritual and that Python can call so far, 2 names in all:
    'pipeline', 'releaseResources'. It can be made from Python, in 2 ways;
    see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QSGBatchRenderer::RhiVisualizer::PipelineCache::~PipelineCache()': the
      destructor: Python removes its C++
      QSGBatchRenderer::RhiVisualizer::PipelineCache by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ QSGBatchRenderer::RhiVisualizer::PipelineCache is created at
      the first use, not by
      'QSGBatchRenderer::RhiVisualizer::PipelineCache(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSGBatchRenderer::RhiVisualizer::PipelineCache back
      gives a copy the ritual made for Python, in a new cute
      QSGBatchRenderer::RhiVisualizer::PipelineCache.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QRhi = WAIT['QRhi']
      QRhiRenderPassDescriptor = WAIT['QRhiRenderPassDescriptor']
      QRhiShaderResourceBindings = WAIT['QRhiShaderResourceBindings']
      RhiVisualizer = WAIT['QSGBatchRenderer.RhiVisualizer']

    #  The classes Qt writes inside
    #  QSGBatchRenderer::RhiVisualizer::PipelineCache, each a class in here
    #  as in C++.

    class Pipeline(CuteMixin, metaclass=MetaCute):
      """
      The cute side of Qt's
      QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline: a plain
      Python object standing in front of one C++
      QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline.

      C++ hands a QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline
      around as a copy, so every C++
      QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline behind a cute
      one is Python's own: it is removed, by the ritual named in
      '__delete_ritual__', when the cute object goes.

      What exists
      -----------

      No function of Qt's
      QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline yet. It can be
      made from Python, in 2 ways; see '__init__'. The data members of Qt's
      QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline that Python
      can read are attributes, 4 in all: 'topology', 'format', 'stride',
      'ps'; see the section 'NAMESPACE'.

      What has a ritual and is left out, and why
      ------------------------------------------

      - Qt's
        'QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline::~Pipeline(
        )': the destructor: Python removes its C++
        QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline by it, and
        has no other use for it.

      What to expect
      --------------

      - The C++ QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline is
        created at the first use, not by
        'QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline(...)'.
      - A wrong argument is refused in Python, with 'DispatchException', and
        never reaches C++.
      - None is taken wherever Qt takes an object by its address, or text as
        C has it, and is passed on as nothing. Whether Qt can do with nothing
        there is as in C++.
      - A function giving a
        QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline back gives a
        copy the ritual made for Python, in a new cute
        QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline.
      """

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      #  Class Variables
      #  The class of Qt this class stands for.
      __qt_class__ = 'QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline'

      #  Qt's '~QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline()'.
      #  Naming it makes this a value class: Python owns every C++
      #  QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline behind a
      #  cute one, and removes it by this ritual.
      __delete_ritual__ = (
          'ritual_ZN16QSGBatchRenderer13RhiVisualizer13PipelineCache8PipelineD1Ev')

      #  Fallback Variables

      #  Private Variables

      #  Public Variables
      #  The data members of Qt's
      #  QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline, each read
      #  and written by rituals of its own. A member that is a value of a
      #  class is read in place: what reading it gives stands for the member
      #  itself, so a change made through it changes this object, as in C++.
      #  One that cannot be changed has no function writing it, and writing
      #  it is refused.
      topology = Field()
      format = Field()
      stride = Field()
      ps = Field()

      #  Virtual Variables

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @topology.GET
      def _getTopology(self) -> QRhiGraphicsPipeline.Topology:
        """
        Reads Qt's data member 'QRhiGraphicsPipeline::Topology
        QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline::topology'.
        """
        #  reads the data member QRhiGraphicsPipeline::Topology
        #      QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline::
        #      topology
        return QRhiGraphicsPipeline.Topology(self.uglySide.call(
            'ritual_get_16QSGBatchRenderer13RhiVisualizer13PipelineCache8Pi'
            'peline8topology',
        ))

      @format.GET
      def _getFormat(self) -> QRhiVertexInputAttribute.Format:
        """
        Reads Qt's data member 'QRhiVertexInputAttribute::Format
        QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline::format'.
        """
        #  reads the data member QRhiVertexInputAttribute::Format
        #      QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline::
        #      format
        return QRhiVertexInputAttribute.Format(self.uglySide.call(
            'ritual_get_16QSGBatchRenderer13RhiVisualizer13PipelineCache8Pi'
            'peline6format',
        ))

      @stride.GET
      def _getStride(self) -> int:
        """
        Reads Qt's data member 'quint32
        QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline::stride'.
        """
        #  reads the data member quint32
        #      QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline::
        #      stride
        return self.uglySide.call(
            'ritual_get_16QSGBatchRenderer13RhiVisualizer13PipelineCache8Pi'
            'peline6stride',
        )

      @ps.GET
      def _getPs(self) -> Optional[QRhiGraphicsPipeline]:
        """
        Reads Qt's data member 'QRhiGraphicsPipeline *
        QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline::ps'.
        """
        #  reads the data member QRhiGraphicsPipeline *
        #      QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline::ps
        address = self.uglySide.call(
            'ritual_get_16QSGBatchRenderer13RhiVisualizer13PipelineCache8Pi'
            'peline2ps',
        )
        return QRhiGraphicsPipeline._cuteAt(address)

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @topology.SET
      def _setTopology(self, value: QRhiGraphicsPipeline.Topology) -> None:
        """
        Writes Qt's data member 'QRhiGraphicsPipeline::Topology
        QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline::topology'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, QRhiGraphicsPipeline.Topology):
          raise TypeException(
              'topology', value, QRhiGraphicsPipeline.Topology)
        #  writes the data member QRhiGraphicsPipeline::Topology
        #      QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline::
        #      topology
        self.uglySide.call(
            'ritual_set_16QSGBatchRenderer13RhiVisualizer13PipelineCache8Pi'
            'peline8topology',
            value.value,
        )

      @format.SET
      def _setFormat(self, value: QRhiVertexInputAttribute.Format) -> None:
        """
        Writes Qt's data member 'QRhiVertexInputAttribute::Format
        QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline::format'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, QRhiVertexInputAttribute.Format):
          raise TypeException(
              'format', value, QRhiVertexInputAttribute.Format)
        #  writes the data member QRhiVertexInputAttribute::Format
        #      QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline::
        #      format
        self.uglySide.call(
            'ritual_set_16QSGBatchRenderer13RhiVisualizer13PipelineCache8Pi'
            'peline6format',
            value.value,
        )

      @stride.SET
      def _setStride(self, value: int) -> None:
        """
        Writes Qt's data member 'quint32
        QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline::stride'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, int):
          raise TypeException('stride', value, int)
        #  writes the data member quint32
        #      QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline::
        #      stride
        self.uglySide.call(
            'ritual_set_16QSGBatchRenderer13RhiVisualizer13PipelineCache8Pi'
            'peline6stride',
            value,
        )

      @ps.SET
      def _setPs(self, value: QRhiGraphicsPipeline) -> None:
        """
        Writes Qt's data member 'QRhiGraphicsPipeline *
        QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline::ps'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, (QRhiGraphicsPipeline, NoneType)):
          raise TypeException('ps', value, QRhiGraphicsPipeline, NoneType)
        #  writes the data member QRhiGraphicsPipeline *
        #      QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline::ps
        self.uglySide.call(
            'ritual_set_16QSGBatchRenderer13RhiVisualizer13PipelineCache8Pi'
            'peline2ps',
            self._addressOf(value),
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      def __copy__(self) -> Pipeline:
        """
        Gives a new QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline
        made by Qt's copy constructor: a C++
        QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline of its own,
        which Python owns, holding what this one holds.
        """
        return RhiVisualizer.PipelineCache.Pipeline(self)

      def __deepcopy__(self, memo: dict) -> Pipeline:
        """As '__copy__': C++ copies a QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline whole."""
        return RhiVisualizer.PipelineCache.Pipeline(self)

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @overload()
      def __init__(self) -> None:
        """
        Notes what was given, for Qt's
        'QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline::Pipeline(
        )', which is called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qsgbatchrenderer-rhivisualizer-pipelinecache-pipeline.html
        """
        #  QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline::
        #      Pipeline()
        self._noteCreation(
            RhiVisualizer.PipelineCache.Pipeline, lambda: Rituals.callFrom(
                'QtQuick',
                'ritual_ZN16QSGBatchRenderer13RhiVisualizer13PipelineCache8'
                'PipelineC1Ev',
            ))

      @overload(THIS)
      def __init__(
          self,
          other: RhiVisualizer.PipelineCache.Pipeline,
      ) -> None:
        """
        Notes what was given, for Qt's
        'QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline::Pipeline(
        const QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline
        &other)', which is called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qsgbatchrenderer-rhivisualizer-pipelinecache-pipeline.html

        Parameters
        ----------

        other : RhiVisualizer.PipelineCache.Pipeline
          Passed on as a value: Qt reads the C++
          QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline, which
          stays Python's own.
        """
        #  QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline::
        #      Pipeline(const
        #      QSGBatchRenderer::RhiVisualizer::PipelineCache::Pipeline
        #      &other)
        self._noteCreation(
            RhiVisualizer.PipelineCache.Pipeline, lambda: Rituals.callFrom(
                'QtQuick',
                'ritual_ZN16QSGBatchRenderer13RhiVisualizer13PipelineCache8'
                'PipelineC1ERKS2_',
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
    __qt_class__ = 'QSGBatchRenderer::RhiVisualizer::PipelineCache'

    #  Qt's '~QSGBatchRenderer::RhiVisualizer::PipelineCache()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QSGBatchRenderer::RhiVisualizer::PipelineCache behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN16QSGBatchRenderer13RhiVisualizer13PipelineCacheD1Ev')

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

    def __copy__(self) -> PipelineCache:
      """
      Gives a new QSGBatchRenderer::RhiVisualizer::PipelineCache made by Qt's
      copy constructor: a C++ QSGBatchRenderer::RhiVisualizer::PipelineCache
      of its own, which Python owns, holding what this one holds.
      """
      return RhiVisualizer.PipelineCache(self)

    def __deepcopy__(self, memo: dict) -> PipelineCache:
      """As '__copy__': C++ copies a QSGBatchRenderer::RhiVisualizer::PipelineCache whole."""
      return RhiVisualizer.PipelineCache(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSGBatchRenderer::RhiVisualizer::PipelineCache::PipelineCache()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgbatchrenderer-rhivisualizer-pipelinecache.html
      """
      #  QSGBatchRenderer::RhiVisualizer::PipelineCache::PipelineCache()
      self._noteCreation(
          RhiVisualizer.PipelineCache, lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN16QSGBatchRenderer13RhiVisualizer13PipelineCacheC1E'
              'v',
          ))

    @overload(THIS)
    def __init__(self, other: RhiVisualizer.PipelineCache) -> None:
      """
      Notes what was given, for Qt's
      'QSGBatchRenderer::RhiVisualizer::PipelineCache::PipelineCache(const
      QSGBatchRenderer::RhiVisualizer::PipelineCache &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgbatchrenderer-rhivisualizer-pipelinecache.html

      Parameters
      ----------

      other : RhiVisualizer.PipelineCache
        Passed on as a value: Qt reads the C++
        QSGBatchRenderer::RhiVisualizer::PipelineCache, which stays Python's
        own.
      """
      #  QSGBatchRenderer::RhiVisualizer::PipelineCache::PipelineCache(const
      #      QSGBatchRenderer::RhiVisualizer::PipelineCache &other)
      self._noteCreation(
          RhiVisualizer.PipelineCache, lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN16QSGBatchRenderer13RhiVisualizer13PipelineCacheC1E'
              'RKS1_',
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

    @overload(
        RhiVisualizer, QRhi, QRhiShaderResourceBindings,
        QRhiRenderPassDescriptor, QRhiGraphicsPipeline.Topology,
        QRhiVertexInputAttribute.Format, int, bool,
    )
    @overload(
        RhiVisualizer, QRhi, QRhiShaderResourceBindings, NoneType,
        QRhiGraphicsPipeline.Topology, QRhiVertexInputAttribute.Format, int,
        bool,
    )
    @overload(
        RhiVisualizer, QRhi, NoneType, QRhiRenderPassDescriptor,
        QRhiGraphicsPipeline.Topology, QRhiVertexInputAttribute.Format, int,
        bool,
    )
    @overload(
        RhiVisualizer, QRhi, NoneType, NoneType,
        QRhiGraphicsPipeline.Topology, QRhiVertexInputAttribute.Format, int,
        bool,
    )
    @overload(
        RhiVisualizer, NoneType, QRhiShaderResourceBindings,
        QRhiRenderPassDescriptor, QRhiGraphicsPipeline.Topology,
        QRhiVertexInputAttribute.Format, int, bool,
    )
    @overload(
        RhiVisualizer, NoneType, QRhiShaderResourceBindings, NoneType,
        QRhiGraphicsPipeline.Topology, QRhiVertexInputAttribute.Format, int,
        bool,
    )
    @overload(
        RhiVisualizer, NoneType, NoneType, QRhiRenderPassDescriptor,
        QRhiGraphicsPipeline.Topology, QRhiVertexInputAttribute.Format, int,
        bool,
    )
    @overload(
        RhiVisualizer, NoneType, NoneType, NoneType,
        QRhiGraphicsPipeline.Topology, QRhiVertexInputAttribute.Format, int,
        bool,
    )
    @overload(
        NoneType, QRhi, QRhiShaderResourceBindings, QRhiRenderPassDescriptor,
        QRhiGraphicsPipeline.Topology, QRhiVertexInputAttribute.Format, int,
        bool,
    )
    @overload(
        NoneType, QRhi, QRhiShaderResourceBindings, NoneType,
        QRhiGraphicsPipeline.Topology, QRhiVertexInputAttribute.Format, int,
        bool,
    )
    @overload(
        NoneType, QRhi, NoneType, QRhiRenderPassDescriptor,
        QRhiGraphicsPipeline.Topology, QRhiVertexInputAttribute.Format, int,
        bool,
    )
    @overload(
        NoneType, QRhi, NoneType, NoneType, QRhiGraphicsPipeline.Topology,
        QRhiVertexInputAttribute.Format, int, bool,
    )
    @overload(
        NoneType, NoneType, QRhiShaderResourceBindings,
        QRhiRenderPassDescriptor, QRhiGraphicsPipeline.Topology,
        QRhiVertexInputAttribute.Format, int, bool,
    )
    @overload(
        NoneType, NoneType, QRhiShaderResourceBindings, NoneType,
        QRhiGraphicsPipeline.Topology, QRhiVertexInputAttribute.Format, int,
        bool,
    )
    @overload(
        NoneType, NoneType, NoneType, QRhiRenderPassDescriptor,
        QRhiGraphicsPipeline.Topology, QRhiVertexInputAttribute.Format, int,
        bool,
    )
    @overload(
        NoneType, NoneType, NoneType, NoneType,
        QRhiGraphicsPipeline.Topology, QRhiVertexInputAttribute.Format, int,
        bool,
    )
    def pipeline(
        self,
        visualizer: Optional[RhiVisualizer],
        rhi: Optional[QRhi],
        srb: Optional[QRhiShaderResourceBindings],
        rpDesc: Optional[QRhiRenderPassDescriptor],
        topology: QRhiGraphicsPipeline.Topology,
        vertexFormat: QRhiVertexInputAttribute.Format,
        vertexStride: int,
        blendOneOne: bool,
    ) -> Optional[QRhiGraphicsPipeline]:
      """
      Calls Qt's 'QRhiGraphicsPipeline
      *QSGBatchRenderer::RhiVisualizer::PipelineCache::pipeline(RhiVisualizer
      *visualizer, QRhi *rhi, QRhiShaderResourceBindings *srb,
      QRhiRenderPassDescriptor *rpDesc, QRhiGraphicsPipeline::Topology
      topology, QRhiVertexInputAttribute::Format vertexFormat, quint32
      vertexStride, bool blendOneOne)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgbatchrenderer-rhivisualizer-pipelinecache.html

      Parameters
      ----------

      visualizer : Optional[RhiVisualizer]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      rhi : Optional[QRhi]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      srb : Optional[QRhiShaderResourceBindings]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      rpDesc : Optional[QRhiRenderPassDescriptor]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      topology : QRhiGraphicsPipeline.Topology
        Passed on as its number.

      vertexFormat : QRhiVertexInputAttribute.Format
        Passed on as its number.

      vertexStride : int
        Passed on as it is.

      blendOneOne : bool
        Passed on as it is.

      Returns
      -------

      Optional[QRhiGraphicsPipeline]
        The cute object standing for what Qt gave back. None when Qt gave
        back no object.
      """
      #  QRhiGraphicsPipeline
      #      *QSGBatchRenderer::RhiVisualizer::PipelineCache::pipeline(
      #      RhiVisualizer *visualizer, QRhi *rhi, QRhiShaderResourceBindings
      #      *srb, QRhiRenderPassDescriptor *rpDesc,
      #      QRhiGraphicsPipeline::Topology topology,
      #      QRhiVertexInputAttribute::Format vertexFormat, quint32
      #      vertexStride, bool blendOneOne)
      address = self.uglySide.call(
          'ritual_ZN16QSGBatchRenderer13RhiVisualizer13PipelineCache8pipeli'
          'neEPS0_P4QRhiP26QRhiShaderResourceBindingsP24QRhiRenderPassDescr'
          'iptorN20QRhiGraphicsPipeline8TopologyEN24QRhiVertexInputAttribut'
          'e6FormatEjb',
          self._addressOf(visualizer), self._addressOf(rhi),
          self._addressOf(srb), self._addressOf(rpDesc), topology.value,
          vertexFormat.value, vertexStride, blendOneOne,
      )
      return QRhiGraphicsPipeline._cuteAt(address)

    def releaseResources(self) -> None:
      """
      Calls Qt's 'void
      QSGBatchRenderer::RhiVisualizer::PipelineCache::releaseResources()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgbatchrenderer-rhivisualizer-pipelinecache.html
      """
      #  void QSGBatchRenderer::RhiVisualizer::PipelineCache::
      #      releaseResources()
      self.uglySide.call(
          'ritual_ZN16QSGBatchRenderer13RhiVisualizer13PipelineCache16relea'
          'seResourcesEv',
      )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGBatchRenderer::RhiVisualizer'

  #  A C++ QSGBatchRenderer::RhiVisualizer Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSGBatchRenderer_RhiVisualizer'

  #  Qt's '~QSGBatchRenderer::RhiVisualizer()'. Naming it makes this a value
  #  class: Python owns every C++ QSGBatchRenderer::RhiVisualizer behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN16QSGBatchRenderer13RhiVisualizerD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGBatchRenderer::RhiVisualizer, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_vs = Field()
  m_fs = Field()
  m_pipelines = Field()
  m_randomGenerator = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_vs.GET
  def _getM_vs(self) -> QShader:
    """
    Reads Qt's data member 'QShader QSGBatchRenderer::RhiVisualizer::m_vs' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSGBatchRenderer::RhiVisualizer. It keeps this
    object alive while it is held.
    """
    #  reads the data member QShader QSGBatchRenderer::RhiVisualizer::m_vs
    address = self.uglySide.call(
        'ritual_get_16QSGBatchRenderer13RhiVisualizer4m_vs',
    )
    from ..QtGui import QShader
    return QShader._cuteInside(address, self)

  @m_fs.GET
  def _getM_fs(self) -> QShader:
    """
    Reads Qt's data member 'QShader QSGBatchRenderer::RhiVisualizer::m_fs' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSGBatchRenderer::RhiVisualizer. It keeps this
    object alive while it is held.
    """
    #  reads the data member QShader QSGBatchRenderer::RhiVisualizer::m_fs
    address = self.uglySide.call(
        'ritual_get_16QSGBatchRenderer13RhiVisualizer4m_fs',
    )
    from ..QtGui import QShader
    return QShader._cuteInside(address, self)

  @m_pipelines.GET
  def _getM_pipelines(self) -> PipelineCache:
    """
    Reads Qt's data member 'QSGBatchRenderer::RhiVisualizer::PipelineCache
    QSGBatchRenderer::RhiVisualizer::m_pipelines' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSGBatchRenderer::RhiVisualizer. It keeps this object alive while it is
    held.
    """
    #  reads the data member PipelineCache
    #      QSGBatchRenderer::RhiVisualizer::m_pipelines
    address = self.uglySide.call(
        'ritual_get_16QSGBatchRenderer13RhiVisualizer11m_pipelines',
    )
    return QSGBatchRenderer.RhiVisualizer.PipelineCache._cuteInside(address, self)

  @m_randomGenerator.GET
  def _getM_randomGenerator(self) -> QRandomGenerator:
    """
    Reads Qt's data member 'QRandomGenerator
    QSGBatchRenderer::RhiVisualizer::m_randomGenerator' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSGBatchRenderer::RhiVisualizer. It keeps this object alive while it
    is held.
    """
    #  reads the data member QRandomGenerator
    #      QSGBatchRenderer::RhiVisualizer::m_randomGenerator
    address = self.uglySide.call(
        'ritual_get_16QSGBatchRenderer13RhiVisualizer17m_randomGenerator',
    )
    from ..QtCore import QRandomGenerator
    return QRandomGenerator._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_vs.SET
  def _setM_vs(self, value: QShader) -> None:
    """
    Writes Qt's data member 'QShader QSGBatchRenderer::RhiVisualizer::m_vs'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QShader
    if not isinstance(value, QShader):
      raise TypeException('m_vs', value, QShader)
    #  writes the data member QShader QSGBatchRenderer::RhiVisualizer::m_vs
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer13RhiVisualizer4m_vs',
        self._valueOf(value),
    )

  @m_fs.SET
  def _setM_fs(self, value: QShader) -> None:
    """
    Writes Qt's data member 'QShader QSGBatchRenderer::RhiVisualizer::m_fs'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QShader
    if not isinstance(value, QShader):
      raise TypeException('m_fs', value, QShader)
    #  writes the data member QShader QSGBatchRenderer::RhiVisualizer::m_fs
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer13RhiVisualizer4m_fs',
        self._valueOf(value),
    )

  @m_pipelines.SET
  def _setM_pipelines(self, value: PipelineCache) -> None:
    """
    Writes Qt's data member 'QSGBatchRenderer::RhiVisualizer::PipelineCache
    QSGBatchRenderer::RhiVisualizer::m_pipelines'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSGBatchRenderer.RhiVisualizer.PipelineCache):
      raise TypeException(
          'm_pipelines', value, QSGBatchRenderer.RhiVisualizer.PipelineCache)
    #  writes the data member PipelineCache
    #      QSGBatchRenderer::RhiVisualizer::m_pipelines
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer13RhiVisualizer11m_pipelines',
        self._valueOf(value),
    )

  @m_randomGenerator.SET
  def _setM_randomGenerator(self, value: QRandomGenerator) -> None:
    """
    Writes Qt's data member 'QRandomGenerator
    QSGBatchRenderer::RhiVisualizer::m_randomGenerator'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRandomGenerator
    if not isinstance(value, QRandomGenerator):
      raise TypeException('m_randomGenerator', value, QRandomGenerator)
    #  writes the data member QRandomGenerator
    #      QSGBatchRenderer::RhiVisualizer::m_randomGenerator
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer13RhiVisualizer17m_randomGenerator',
        self._valueOf(value),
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
    - Qt's 'QSGBatchRenderer::RhiVisualizer::RhiVisualizer(Renderer
      *renderer)': leans on
      'QSGBatchRenderer::Visualizer::visualizeChangesPrepare(
      QSGBatchRenderer::Node*, unsigned int)', which Qt's source does not
      mark for use from outside Qt and has no code for that could be taken.
    - Qt's 'QSGBatchRenderer::RhiVisualizer::RhiVisualizer(const
      QSGBatchRenderer::RhiVisualizer &other)': leans on
      'QSGBatchRenderer::Visualizer::visualizeChangesPrepare(
      QSGBatchRenderer::Node*, unsigned int)', which Qt's source does not
      mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QSGBatchRenderer.RhiVisualizer.__init__' has no cute function "
        "yet. Qt's 'QSGBatchRenderer::RhiVisualizer::RhiVisualizer(Renderer "
        "*renderer)': leans on "
        "'QSGBatchRenderer::Visualizer::visualizeChangesPrepare(QSGBatchRend"
        "erer::Node*, unsigned int)', which Qt's source does not mark for "
        "use from outside Qt and has no code for that could be taken. Qt's "
        "'QSGBatchRenderer::RhiVisualizer::RhiVisualizer(const "
        "QSGBatchRenderer::RhiVisualizer &other)': leans on "
        "'QSGBatchRenderer::Visualizer::visualizeChangesPrepare(QSGBatchRend"
        "erer::Node*, unsigned int)', which Qt's source does not mark for "
        "use from outside Qt and has no code for that could be taken.")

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

  def prepareVisualize(self) -> None:
    """
    Calls Qt's 'void QSGBatchRenderer::RhiVisualizer::prepareVisualize()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-rhivisualizer.html
    """
    #  void QSGBatchRenderer::RhiVisualizer::prepareVisualize()
    self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer13RhiVisualizer16prepareVisualizeEv',
    )

  def visualize(self) -> None:
    """
    Calls Qt's 'void QSGBatchRenderer::RhiVisualizer::visualize()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-rhivisualizer.html#visualize
    """
    #  void QSGBatchRenderer::RhiVisualizer::visualize()
    ritual = 'ritual_ZN16QSGBatchRenderer13RhiVisualizer9visualizeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QSGBatchRenderer13RhiVisualizer9visualizeEv'
    self.uglySide.call(ritual)

  def releaseResources(self) -> None:
    """
    Calls Qt's 'void QSGBatchRenderer::RhiVisualizer::releaseResources()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-rhivisualizer.html
    """
    #  void QSGBatchRenderer::RhiVisualizer::releaseResources()
    ritual = 'ritual_ZN16QSGBatchRenderer13RhiVisualizer16releaseResourcesEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QSGBatchRenderer13RhiVisualizer16releaseResources'
          'Ev')
    self.uglySide.call(ritual)

  @overload(QList[DrawCall], QRhiCommandBuffer, QRhiShaderResourceBindings)
  @overload(QList[DrawCall], QRhiCommandBuffer, NoneType)
  @overload(QList[DrawCall], NoneType, QRhiShaderResourceBindings)
  @overload(QList[DrawCall], NoneType, NoneType)
  @overload(
      QList[DrawCall], QRhiCommandBuffer, QRhiShaderResourceBindings, bool,
  )
  @overload(QList[DrawCall], QRhiCommandBuffer, NoneType, bool)
  @overload(QList[DrawCall], NoneType, QRhiShaderResourceBindings, bool)
  @overload(QList[DrawCall], NoneType, NoneType, bool)
  def recordDrawCalls(
      self,
      drawCalls: QList[DrawCall],
      cb: Optional[QRhiCommandBuffer],
      srb: Optional[QRhiShaderResourceBindings],
      blendOneOne: bool = False,
  ) -> None:
    """
    Calls Qt's 'void QSGBatchRenderer::RhiVisualizer::recordDrawCalls(const
    QList<DrawCall> &drawCalls, QRhiCommandBuffer *cb,
    QRhiShaderResourceBindings *srb, bool blendOneOne)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-rhivisualizer.html

    Parameters
    ----------

    drawCalls : QList[DrawCall]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    srb : Optional[QRhiShaderResourceBindings]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    blendOneOne : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QSGBatchRenderer::RhiVisualizer::recordDrawCalls(const
    #      QList<DrawCall> &drawCalls, QRhiCommandBuffer *cb,
    #      QRhiShaderResourceBindings *srb, bool blendOneOne)
    self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer13RhiVisualizer15recordDrawCallsERK5QLi'
        'stINS0_8DrawCallEEP17QRhiCommandBufferP26QRhiShaderResourceBinding'
        'sb',
        self._valueOf(drawCalls), self._addressOf(cb), self._addressOf(srb),
        blendOneOne,
    )
