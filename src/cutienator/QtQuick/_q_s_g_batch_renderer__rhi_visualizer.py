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
from . import QSGBatchRenderer

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtGui import QRhiCommandBuffer, QRhiShaderResourceBindings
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
  read are attributes, 3 in all: 'm_vs', 'm_fs', 'm_randomGenerator'; see the
  section 'NAMESPACE'.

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
      self._noteCreation(RhiVisualizer.DrawCall, lambda: Rituals.call(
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
      self._noteCreation(RhiVisualizer.DrawCall, lambda: Rituals.call(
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
  QList.createKind(
      DrawCall, 'value',
      make='ritual_list_make_QSGBatchRenderer__RhiVisualizer__DrawCall',
      add='ritual_list_add_QSGBatchRenderer__RhiVisualizer__DrawCall',
      size='ritual_list_size_QSGBatchRenderer__RhiVisualizer__DrawCall',
      at='ritual_list_at_QSGBatchRenderer__RhiVisualizer__DrawCall',
      drop='ritual_list_drop_QSGBatchRenderer__RhiVisualizer__DrawCall',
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

  #  A C++ QSGBatchRenderer::RhiVisualizer Python makes is of a C++ class of
  #  ours, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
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
