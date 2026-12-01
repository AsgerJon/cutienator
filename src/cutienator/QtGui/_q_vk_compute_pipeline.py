"""
QVkComputePipeline binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qrhivulkan_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QVkComputePipeline to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from . import QRhiComputePipeline

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional


class QVkComputePipeline(QRhiComputePipeline):
  """
  The cute side of Qt's QVkComputePipeline: a plain Python object standing in
  front of one C++ QVkComputePipeline.

  It is built on the cute 'QRhiComputePipeline', as Qt's QVkComputePipeline
  is built on Qt's QRhiComputePipeline, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QVkComputePipeline that has a ritual and that Python
  can call so far, 2 names in all: 'destroy', 'create'. None can be made from
  Python: one comes out of a function of another class that gives one back.
  The data members of Qt's QVkComputePipeline that Python can read are
  attributes, 4 in all: 'layout', 'pipeline', 'lastActiveFrameSlot',
  'generation'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QVkComputePipeline::~QVkComputePipeline()': the destructor: Python
    never removes a C++ QVkComputePipeline.
  - Qt's 'writes the data member VkPipelineLayout
    QVkComputePipeline::layout': a data member of a type Python has no way to
    hand over yet.
  - Qt's 'writes the data member VkPipeline QVkComputePipeline::pipeline': a
    data member of a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  1 of the 4 functions Qt declares: 1 leans on 'QVkComputePipeline.

  What to expect
  --------------

  - The C++ QVkComputePipeline is created at the first use, not by
    'QVkComputePipeline(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QVkComputePipeline.
  - Each name of Qt's QVkComputePipeline that has no cute function yet,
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
  __qt_class__ = 'QVkComputePipeline'

  #  A C++ QVkComputePipeline Python makes is of a C++ class of ours, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QVkComputePipeline'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QVkComputePipeline, each read and written by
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
    Reads Qt's data member 'VkPipelineLayout QVkComputePipeline::layout'.
    """
    #  reads the data member VkPipelineLayout QVkComputePipeline::layout
    return self.uglySide.call('ritual_get_18QVkComputePipeline6layout')

  @pipeline.GET
  def _getPipeline(self) -> Optional[int]:
    """
    Reads Qt's data member 'VkPipeline QVkComputePipeline::pipeline'.
    """
    #  reads the data member VkPipeline QVkComputePipeline::pipeline
    return self.uglySide.call('ritual_get_18QVkComputePipeline8pipeline')

  @lastActiveFrameSlot.GET
  def _getLastActiveFrameSlot(self) -> int:
    """
    Reads Qt's data member 'int QVkComputePipeline::lastActiveFrameSlot'.
    """
    #  reads the data member int QVkComputePipeline::lastActiveFrameSlot
    return self.uglySide.call(
        'ritual_get_18QVkComputePipeline19lastActiveFrameSlot',
    )

  @generation.GET
  def _getGeneration(self) -> int:
    """
    Reads Qt's data member 'uint QVkComputePipeline::generation'.
    """
    #  reads the data member uint QVkComputePipeline::generation
    return self.uglySide.call('ritual_get_18QVkComputePipeline10generation')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @lastActiveFrameSlot.SET
  def _setLastActiveFrameSlot(self, value: int) -> None:
    """
    Writes Qt's data member 'int QVkComputePipeline::lastActiveFrameSlot'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lastActiveFrameSlot', value, int)
    #  writes the data member int QVkComputePipeline::lastActiveFrameSlot
    self.uglySide.call(
        'ritual_set_18QVkComputePipeline19lastActiveFrameSlot', value,
    )

  @generation.SET
  def _setGeneration(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QVkComputePipeline::generation'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('generation', value, int)
    #  writes the data member uint QVkComputePipeline::generation
    self.uglySide.call('ritual_set_18QVkComputePipeline10generation', value)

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
    Qt's 'QVkComputePipeline::QVkComputePipeline(QRhiImplementation *rhi)':
    leans on 'QVkComputePipeline::create()', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QVkComputePipeline.__init__' has no cute function yet. Qt's "
        "'QVkComputePipeline::QVkComputePipeline(QRhiImplementation *rhi)': "
        "leans on 'QVkComputePipeline::create()', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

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
    Calls Qt's 'void QVkComputePipeline::destroy()'.

    Qt's own words: https://doc.qt.io/qt-6/qvkcomputepipeline.html#destroy
    """
    #  void QVkComputePipeline::destroy()
    ritual = 'ritual_ZN18QVkComputePipeline7destroyEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN18QVkComputePipeline7destroyEv'
    self.uglySide.call(ritual)

  def create(self) -> bool:
    """
    Calls Qt's 'bool QVkComputePipeline::create()'.

    Qt's own words: https://doc.qt.io/qt-6/qvkcomputepipeline.html#create
    """
    #  bool QVkComputePipeline::create()
    return self.uglySide.call('ritual_ZN18QVkComputePipeline6createEv')
