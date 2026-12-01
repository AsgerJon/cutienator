"""
QVkGraphicsPipeline binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qrhivulkan_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QVkGraphicsPipeline to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from . import QRhiGraphicsPipeline

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional


class QVkGraphicsPipeline(QRhiGraphicsPipeline):
  """
  The cute side of Qt's QVkGraphicsPipeline: a plain Python object standing
  in front of one C++ QVkGraphicsPipeline.

  It is built on the cute 'QRhiGraphicsPipeline', as Qt's QVkGraphicsPipeline
  is built on Qt's QRhiGraphicsPipeline, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QVkGraphicsPipeline that has a ritual and that
  Python can call so far, 2 names in all: 'destroy', 'create'. None can be
  made from Python: one comes out of a function of another class that gives
  one back. The data members of Qt's QVkGraphicsPipeline that Python can read
  are attributes, 4 in all: 'layout', 'pipeline', 'lastActiveFrameSlot',
  'generation'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QVkGraphicsPipeline::~QVkGraphicsPipeline()': the destructor:
    Python never removes a C++ QVkGraphicsPipeline.
  - Qt's 'writes the data member VkPipelineLayout
    QVkGraphicsPipeline::layout': a data member of a type Python has no way
    to hand over yet.
  - Qt's 'writes the data member VkPipeline QVkGraphicsPipeline::pipeline': a
    data member of a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  1 of the 4 functions Qt declares: 1 leans on 'QVkGraphicsPipeline.

  What to expect
  --------------

  - The C++ QVkGraphicsPipeline is created at the first use, not by
    'QVkGraphicsPipeline(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QVkGraphicsPipeline.
  - Each name of Qt's QVkGraphicsPipeline that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QVkGraphicsPipeline'

  #  A C++ QVkGraphicsPipeline Python makes is of a C++ class of ours, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QVkGraphicsPipeline'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QVkGraphicsPipeline, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  layout = Field()
  pipeline = Field()
  lastActiveFrameSlot = Field()
  generation = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @layout.GET
  def _getLayout(self) -> Optional[int]:
    """
    Reads Qt's data member 'VkPipelineLayout QVkGraphicsPipeline::layout'.
    """
    #  reads the data member VkPipelineLayout QVkGraphicsPipeline::layout
    return self.uglySide.call('ritual_get_19QVkGraphicsPipeline6layout')

  @pipeline.GET
  def _getPipeline(self) -> Optional[int]:
    """
    Reads Qt's data member 'VkPipeline QVkGraphicsPipeline::pipeline'.
    """
    #  reads the data member VkPipeline QVkGraphicsPipeline::pipeline
    return self.uglySide.call('ritual_get_19QVkGraphicsPipeline8pipeline')

  @lastActiveFrameSlot.GET
  def _getLastActiveFrameSlot(self) -> int:
    """
    Reads Qt's data member 'int QVkGraphicsPipeline::lastActiveFrameSlot'.
    """
    #  reads the data member int QVkGraphicsPipeline::lastActiveFrameSlot
    return self.uglySide.call(
        'ritual_get_19QVkGraphicsPipeline19lastActiveFrameSlot',
    )

  @generation.GET
  def _getGeneration(self) -> int:
    """
    Reads Qt's data member 'uint QVkGraphicsPipeline::generation'.
    """
    #  reads the data member uint QVkGraphicsPipeline::generation
    return self.uglySide.call('ritual_get_19QVkGraphicsPipeline10generation')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @lastActiveFrameSlot.SET
  def _setLastActiveFrameSlot(self, value: int) -> None:
    """
    Writes Qt's data member 'int QVkGraphicsPipeline::lastActiveFrameSlot'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lastActiveFrameSlot', value, int)
    #  writes the data member int QVkGraphicsPipeline::lastActiveFrameSlot
    self.uglySide.call(
        'ritual_set_19QVkGraphicsPipeline19lastActiveFrameSlot', value,
    )

  @generation.SET
  def _setGeneration(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QVkGraphicsPipeline::generation'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('generation', value, int)
    #  writes the data member uint QVkGraphicsPipeline::generation
    self.uglySide.call('ritual_set_19QVkGraphicsPipeline10generation', value)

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
    Qt's 'QVkGraphicsPipeline::QVkGraphicsPipeline(QRhiImplementation *rhi)':
    leans on 'QVkGraphicsPipeline::create()', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QVkGraphicsPipeline.__init__' has no cute function yet. Qt's "
        "'QVkGraphicsPipeline::QVkGraphicsPipeline(QRhiImplementation "
        "*rhi)': leans on 'QVkGraphicsPipeline::create()', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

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
    Calls Qt's 'void QVkGraphicsPipeline::destroy()'.

    Qt's own words: https://doc.qt.io/qt-6/qvkgraphicspipeline.html#destroy
    """
    #  void QVkGraphicsPipeline::destroy()
    ritual = 'ritual_ZN19QVkGraphicsPipeline7destroyEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19QVkGraphicsPipeline7destroyEv'
    self.uglySide.call(ritual)

  def create(self) -> bool:
    """
    Calls Qt's 'bool QVkGraphicsPipeline::create()'.

    Qt's own words: https://doc.qt.io/qt-6/qvkgraphicspipeline.html#create
    """
    #  bool QVkGraphicsPipeline::create()
    return self.uglySide.call('ritual_ZN19QVkGraphicsPipeline6createEv')
