"""
QSSGRenderExtension binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/ssg/qssgrenderextensions.h,
#  Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.keenum import Kee

from ..cute import CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QSSGRenderGraphObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from . import QSSGFrameData
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSSGFrameData = WAIT['QSSGFrameData']


class QSSGRenderExtension(QSSGRenderGraphObject):
  """
  The cute side of Qt's QSSGRenderExtension: a plain Python object standing
  in front of one C++ QSSGRenderExtension.

  It is built on the cute 'QSSGRenderGraphObject', as Qt's
  QSSGRenderExtension is built on Qt's QSSGRenderGraphObject, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QSSGRenderExtension that has a ritual and that
  Python can call so far, 6 names in all: 'prepareData', 'prepareRender',
  'render', 'resetForFrame', 'mode', 'stage'. It can be made from Python, in
  2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRenderExtension::~QSSGRenderExtension()': the destructor:
    Python never removes a C++ QSSGRenderExtension.

  What to expect
  --------------

  - The C++ QSSGRenderExtension is created at the first use, not by
    'QSSGRenderExtension(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSSGRenderExtension.
  """

  #  The enums Qt writes inside QSSGRenderExtension, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class RenderMode(CuteNum, scoped=True):
    """
    The enum 'QSSGRenderExtension::RenderMode' of Qt, with the 2 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    Standalone = Kee[int](0)
    Main = Kee[int](1)

  class RenderStage(CuteNum, scoped=True):
    """
    The enum 'QSSGRenderExtension::RenderStage' of Qt, with the 2 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    PreColor = Kee[int](0)
    PostColor = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRenderExtension'

  #  A C++ QSSGRenderExtension Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSSGRenderExtension'

  #  The functions Qt calls itself that QSSGRenderExtension is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'prepareData': (
          ('_ZN19QSSGRenderExtension11prepareDataER13QSSGFrameData',
           ('bool', 'number', ''),
           (
               ('address', 'address',
                'QtQuick3DRuntimeRender:QSSGFrameData'),
           )),
      ),
      'prepareRender': (
          ('_ZN19QSSGRenderExtension13prepareRenderER13QSSGFrameData',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'QtQuick3DRuntimeRender:QSSGFrameData'),
           )),
      ),
      'render': (
          ('_ZN19QSSGRenderExtension6renderER13QSSGFrameData',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'QtQuick3DRuntimeRender:QSSGFrameData'),
           )),
      ),
      'resetForFrame': (
          ('_ZN19QSSGRenderExtension13resetForFrameEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'mode': (
          ('_ZNK19QSSGRenderExtension4modeEv',
           ('int', 'enum',
            'QtQuick3DRuntimeRender:QSSGRenderExtension.RenderMode'),
           ()),
      ),
      'stage': (
          ('_ZNK19QSSGRenderExtension5stageEv',
           ('int', 'enum',
            'QtQuick3DRuntimeRender:QSSGRenderExtension.RenderStage'),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @abstract
  def mode(self) -> RenderMode:
    """
    Qt's 'RenderMode QSSGRenderExtension::mode() const', an abstract method:
    a class built on QSSGRenderExtension writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderextension.html#mode

    Returns
    -------

    RenderMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'RenderMode(number)'
      gives.
    """

  @abstract
  def stage(self) -> RenderStage:
    """
    Qt's 'RenderStage QSSGRenderExtension::stage() const', an abstract
    method: a class built on QSSGRenderExtension writes it, and Qt calls what
    it wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderextension.html#stage

    Returns
    -------

    RenderStage
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'RenderStage(number)'
      gives.
    """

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
    'QSSGRenderExtension::QSSGRenderExtension()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderextension.html#QSSGRenderExtension
    """
    #  QSSGRenderExtension::QSSGRenderExtension()
    self._noteCreation(QSSGRenderExtension, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN19QSSGRenderExtensionC1Ev',
    ))

  @overload(QSSGRenderGraphObject.Type, int)
  def __init__(
      self,
      inType: QSSGRenderGraphObject.Type,
      inFlags: int,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRenderExtension::QSSGRenderExtension(Type inType, FlagT inFlags)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderextension.html#QSSGRenderExtension

    Parameters
    ----------

    inType : QSSGRenderGraphObject.Type
      Passed on as its number.

    inFlags : int
      Passed on as it is.
    """
    #  QSSGRenderExtension::QSSGRenderExtension(Type inType, FlagT inFlags)
    self._noteCreation(QSSGRenderExtension, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN19QSSGRenderExtensionC1EN21QSSGRenderGraphObject4TypeEj',
        inType.value, inFlags,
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

  @overload(QSSGFrameData)
  @abstract
  def prepareData(self, data: QSSGFrameData) -> bool:
    """
    Qt's 'bool QSSGRenderExtension::prepareData(QSSGFrameData &data)', an
    abstract method: a class built on QSSGRenderExtension writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderextension.html#prepareData

    Parameters
    ----------

    data : QSSGFrameData
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """

  @overload(QSSGFrameData)
  @abstract
  def prepareRender(self, data: QSSGFrameData) -> None:
    """
    Qt's 'void QSSGRenderExtension::prepareRender(QSSGFrameData &data)', an
    abstract method: a class built on QSSGRenderExtension writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderextension.html#prepareRender

    Parameters
    ----------

    data : QSSGFrameData
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """

  @overload(QSSGFrameData)
  @abstract
  def render(self, data: QSSGFrameData) -> None:
    """
    Qt's 'void QSSGRenderExtension::render(QSSGFrameData &data)', an abstract
    method: a class built on QSSGRenderExtension writes it, and Qt calls what
    it wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderextension.html#render

    Parameters
    ----------

    data : QSSGFrameData
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """

  @abstract
  def resetForFrame(self) -> None:
    """
    Qt's 'void QSSGRenderExtension::resetForFrame()', an abstract method: a
    class built on QSSGRenderExtension writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderextension.html#resetForFrame
    """


#  Qt's 'QList<QSSGRenderExtension *>': the list of QSSGRenderExtension,
#  which 'QList[QSSGRenderExtension]' gives. It is made here, so that there
#  is one as soon as there can be a QSSGRenderExtension.
QList.createSpecialization(
    QSSGRenderExtension, 'address',
    make='ritual_list_make_QSSGRenderExtension_ptr',
    add='ritual_list_add_QSSGRenderExtension_ptr',
    size='ritual_list_size_QSSGRenderExtension_ptr',
    at='ritual_list_at_QSSGRenderExtension_ptr',
    drop='ritual_list_drop_QSSGRenderExtension_ptr',
)
