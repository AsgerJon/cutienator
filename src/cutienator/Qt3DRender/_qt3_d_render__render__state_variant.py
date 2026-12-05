"""
Qt3DRender::Render::StateVariant binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/statevariant_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::Render::StateVariant to be private: it declares the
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
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional


class StateVariant(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::Render::StateVariant: a plain Python
  object standing in front of one C++ Qt3DRender::Render::StateVariant.

  C++ hands a Qt3DRender::Render::StateVariant around as a copy, so every C++
  Qt3DRender::Render::StateVariant behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::StateVariant that has a ritual
  and that Python can call so far, 4 names in all: 'state', 'constState',
  '__eq__', '__ne__'. It can be made from Python, in 2 ways; see '__init__'.
  The data members of Qt's Qt3DRender::Render::StateVariant that Python can
  read are attributes, 1 in all: 'type'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::Render::StateVariant::~StateVariant()': the destructor:
    Python removes its C++ Qt3DRender::Render::StateVariant by it, and has no
    other use for it.

  What has no ritual
  ------------------

  2 of the 9 functions Qt declares: 2 a template.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::StateVariant is created at the first use, not
    by 'Qt3DRender::Render::StateVariant(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::Render::StateVariant back gives a copy
    the ritual made for Python, in a new cute
    Qt3DRender::Render::StateVariant.
  - Each name of Qt's Qt3DRender::Render::StateVariant that has no cute
    function yet, 'createState', 'fromValue', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside Qt3DRender::Render::StateVariant, each a
  #  class in here as in C++.

  class u_Data(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's Qt3DRender::Render::StateVariant::u_Data: a plain
    Python object standing in front of one C++
    Qt3DRender::Render::StateVariant::u_Data.

    C++ hands a Qt3DRender::Render::StateVariant::u_Data around as a copy, so
    every C++ Qt3DRender::Render::StateVariant::u_Data behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's Qt3DRender::Render::StateVariant::u_Data yet. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    Qt3DRender::Render::StateVariant::u_Data that Python can read are
    attributes, 21 in all: 'blendEquationArguments', 'blendEquation',
    'alphaFunc', 'msaaEnabled', 'depthRange', 'depthTest', 'noDepthMask',
    'cullFace', 'frontFace', 'dithering', 'scissorTest', 'stencilTest',
    'alphaCoverage', 'pointSize', 'polygonOffset', 'colorMask', 'clipPlane',
    'seamlessCubemap', 'stencilOp', 'stencilMask', 'lineWidth'; see the
    section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'u_Data &Qt3DRender::Render::StateVariant::u_Data::operator=(const
      u_Data &other)': assignment: Python binds a name and has no operator
      for it.
    - Qt's 'Qt3DRender::Render::StateVariant::u_Data::~u_Data()': the
      destructor: Python removes its C++
      Qt3DRender::Render::StateVariant::u_Data by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ Qt3DRender::Render::StateVariant::u_Data is created at the
      first use, not by 'Qt3DRender::Render::StateVariant::u_Data(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a Qt3DRender::Render::StateVariant::u_Data back gives
      a copy the ritual made for Python, in a new cute
      Qt3DRender::Render::StateVariant::u_Data.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'Qt3DRender::Render::StateVariant::u_Data'

    #  Qt's '~Qt3DRender::Render::StateVariant::u_Data()'. Naming it makes
    #  this a value class: Python owns every C++
    #  Qt3DRender::Render::StateVariant::u_Data behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN10Qt3DRender6Render12StateVariant6u_DataD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's Qt3DRender::Render::StateVariant::u_Data,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    blendEquationArguments = Field()
    blendEquation = Field()
    alphaFunc = Field()
    msaaEnabled = Field()
    depthRange = Field()
    depthTest = Field()
    noDepthMask = Field()
    cullFace = Field()
    frontFace = Field()
    dithering = Field()
    scissorTest = Field()
    stencilTest = Field()
    alphaCoverage = Field()
    pointSize = Field()
    polygonOffset = Field()
    colorMask = Field()
    clipPlane = Field()
    seamlessCubemap = Field()
    stencilOp = Field()
    stencilMask = Field()
    lineWidth = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @blendEquationArguments.GET
    def _getBlendEquationArguments(
        self,
    ) -> Qt3DRender.Render.BlendEquationArguments:
      """
      Reads Qt's data member 'Qt3DRender::Render::BlendEquationArguments
      Qt3DRender::Render::StateVariant::u_Data::blendEquationArguments' in
      place: what it gives stands for the member itself, and a change made
      through it changes this Qt3DRender::Render::StateVariant::u_Data. It
      keeps this object alive while it is held.
      """
      #  reads the data member BlendEquationArguments
      #      Qt3DRender::Render::StateVariant::u_Data::blendEquationArguments
      address = self.uglySide.call(
          'ritual_get_10Qt3DRender6Render12StateVariant6u_Data22blendEquati'
          'onArguments',
      )
      return Qt3DRender.Render.BlendEquationArguments._cuteInside(address, self)

    @blendEquation.GET
    def _getBlendEquation(self) -> Qt3DRender.Render.BlendEquation:
      """
      Reads Qt's data member 'Qt3DRender::Render::BlendEquation
      Qt3DRender::Render::StateVariant::u_Data::blendEquation' in place: what
      it gives stands for the member itself, and a change made through it
      changes this Qt3DRender::Render::StateVariant::u_Data. It keeps this
      object alive while it is held.
      """
      #  reads the data member BlendEquation
      #      Qt3DRender::Render::StateVariant::u_Data::blendEquation
      address = self.uglySide.call(
          'ritual_get_10Qt3DRender6Render12StateVariant6u_Data13blendEquati'
          'on',
      )
      return Qt3DRender.Render.BlendEquation._cuteInside(address, self)

    @alphaFunc.GET
    def _getAlphaFunc(self) -> Qt3DRender.Render.AlphaFunc:
      """
      Reads Qt's data member 'Qt3DRender::Render::AlphaFunc
      Qt3DRender::Render::StateVariant::u_Data::alphaFunc' in place: what it
      gives stands for the member itself, and a change made through it
      changes this Qt3DRender::Render::StateVariant::u_Data. It keeps this
      object alive while it is held.
      """
      #  reads the data member AlphaFunc
      #      Qt3DRender::Render::StateVariant::u_Data::alphaFunc
      address = self.uglySide.call(
          'ritual_get_10Qt3DRender6Render12StateVariant6u_Data9alphaFunc',
      )
      return Qt3DRender.Render.AlphaFunc._cuteInside(address, self)

    @msaaEnabled.GET
    def _getMsaaEnabled(self) -> Qt3DRender.Render.MSAAEnabled:
      """
      Reads Qt's data member 'Qt3DRender::Render::MSAAEnabled
      Qt3DRender::Render::StateVariant::u_Data::msaaEnabled' in place: what
      it gives stands for the member itself, and a change made through it
      changes this Qt3DRender::Render::StateVariant::u_Data. It keeps this
      object alive while it is held.
      """
      #  reads the data member MSAAEnabled
      #      Qt3DRender::Render::StateVariant::u_Data::msaaEnabled
      address = self.uglySide.call(
          'ritual_get_10Qt3DRender6Render12StateVariant6u_Data11msaaEnabled',
      )
      return Qt3DRender.Render.MSAAEnabled._cuteInside(address, self)

    @depthRange.GET
    def _getDepthRange(self) -> Qt3DRender.Render.DepthRange:
      """
      Reads Qt's data member 'Qt3DRender::Render::DepthRange
      Qt3DRender::Render::StateVariant::u_Data::depthRange' in place: what it
      gives stands for the member itself, and a change made through it
      changes this Qt3DRender::Render::StateVariant::u_Data. It keeps this
      object alive while it is held.
      """
      #  reads the data member DepthRange
      #      Qt3DRender::Render::StateVariant::u_Data::depthRange
      address = self.uglySide.call(
          'ritual_get_10Qt3DRender6Render12StateVariant6u_Data10depthRange',
      )
      return Qt3DRender.Render.DepthRange._cuteInside(address, self)

    @depthTest.GET
    def _getDepthTest(self) -> Qt3DRender.Render.DepthTest:
      """
      Reads Qt's data member 'Qt3DRender::Render::DepthTest
      Qt3DRender::Render::StateVariant::u_Data::depthTest' in place: what it
      gives stands for the member itself, and a change made through it
      changes this Qt3DRender::Render::StateVariant::u_Data. It keeps this
      object alive while it is held.
      """
      #  reads the data member DepthTest
      #      Qt3DRender::Render::StateVariant::u_Data::depthTest
      address = self.uglySide.call(
          'ritual_get_10Qt3DRender6Render12StateVariant6u_Data9depthTest',
      )
      return Qt3DRender.Render.DepthTest._cuteInside(address, self)

    @noDepthMask.GET
    def _getNoDepthMask(self) -> Qt3DRender.Render.NoDepthMask:
      """
      Reads Qt's data member 'Qt3DRender::Render::NoDepthMask
      Qt3DRender::Render::StateVariant::u_Data::noDepthMask' in place: what
      it gives stands for the member itself, and a change made through it
      changes this Qt3DRender::Render::StateVariant::u_Data. It keeps this
      object alive while it is held.
      """
      #  reads the data member NoDepthMask
      #      Qt3DRender::Render::StateVariant::u_Data::noDepthMask
      address = self.uglySide.call(
          'ritual_get_10Qt3DRender6Render12StateVariant6u_Data11noDepthMask',
      )
      return Qt3DRender.Render.NoDepthMask._cuteInside(address, self)

    @cullFace.GET
    def _getCullFace(self) -> Qt3DRender.Render.CullFace:
      """
      Reads Qt's data member 'Qt3DRender::Render::CullFace
      Qt3DRender::Render::StateVariant::u_Data::cullFace' in place: what it
      gives stands for the member itself, and a change made through it
      changes this Qt3DRender::Render::StateVariant::u_Data. It keeps this
      object alive while it is held.
      """
      #  reads the data member CullFace
      #      Qt3DRender::Render::StateVariant::u_Data::cullFace
      address = self.uglySide.call(
          'ritual_get_10Qt3DRender6Render12StateVariant6u_Data8cullFace',
      )
      return Qt3DRender.Render.CullFace._cuteInside(address, self)

    @frontFace.GET
    def _getFrontFace(self) -> Qt3DRender.Render.FrontFace:
      """
      Reads Qt's data member 'Qt3DRender::Render::FrontFace
      Qt3DRender::Render::StateVariant::u_Data::frontFace' in place: what it
      gives stands for the member itself, and a change made through it
      changes this Qt3DRender::Render::StateVariant::u_Data. It keeps this
      object alive while it is held.
      """
      #  reads the data member FrontFace
      #      Qt3DRender::Render::StateVariant::u_Data::frontFace
      address = self.uglySide.call(
          'ritual_get_10Qt3DRender6Render12StateVariant6u_Data9frontFace',
      )
      return Qt3DRender.Render.FrontFace._cuteInside(address, self)

    @dithering.GET
    def _getDithering(self) -> Qt3DRender.Render.Dithering:
      """
      Reads Qt's data member 'Qt3DRender::Render::Dithering
      Qt3DRender::Render::StateVariant::u_Data::dithering' in place: what it
      gives stands for the member itself, and a change made through it
      changes this Qt3DRender::Render::StateVariant::u_Data. It keeps this
      object alive while it is held.
      """
      #  reads the data member Dithering
      #      Qt3DRender::Render::StateVariant::u_Data::dithering
      address = self.uglySide.call(
          'ritual_get_10Qt3DRender6Render12StateVariant6u_Data9dithering',
      )
      return Qt3DRender.Render.Dithering._cuteInside(address, self)

    @scissorTest.GET
    def _getScissorTest(self) -> Qt3DRender.Render.ScissorTest:
      """
      Reads Qt's data member 'Qt3DRender::Render::ScissorTest
      Qt3DRender::Render::StateVariant::u_Data::scissorTest' in place: what
      it gives stands for the member itself, and a change made through it
      changes this Qt3DRender::Render::StateVariant::u_Data. It keeps this
      object alive while it is held.
      """
      #  reads the data member ScissorTest
      #      Qt3DRender::Render::StateVariant::u_Data::scissorTest
      address = self.uglySide.call(
          'ritual_get_10Qt3DRender6Render12StateVariant6u_Data11scissorTest',
      )
      return Qt3DRender.Render.ScissorTest._cuteInside(address, self)

    @stencilTest.GET
    def _getStencilTest(self) -> Qt3DRender.Render.StencilTest:
      """
      Reads Qt's data member 'Qt3DRender::Render::StencilTest
      Qt3DRender::Render::StateVariant::u_Data::stencilTest' in place: what
      it gives stands for the member itself, and a change made through it
      changes this Qt3DRender::Render::StateVariant::u_Data. It keeps this
      object alive while it is held.
      """
      #  reads the data member StencilTest
      #      Qt3DRender::Render::StateVariant::u_Data::stencilTest
      address = self.uglySide.call(
          'ritual_get_10Qt3DRender6Render12StateVariant6u_Data11stencilTest',
      )
      return Qt3DRender.Render.StencilTest._cuteInside(address, self)

    @alphaCoverage.GET
    def _getAlphaCoverage(self) -> Qt3DRender.Render.AlphaCoverage:
      """
      Reads Qt's data member 'Qt3DRender::Render::AlphaCoverage
      Qt3DRender::Render::StateVariant::u_Data::alphaCoverage' in place: what
      it gives stands for the member itself, and a change made through it
      changes this Qt3DRender::Render::StateVariant::u_Data. It keeps this
      object alive while it is held.
      """
      #  reads the data member AlphaCoverage
      #      Qt3DRender::Render::StateVariant::u_Data::alphaCoverage
      address = self.uglySide.call(
          'ritual_get_10Qt3DRender6Render12StateVariant6u_Data13alphaCovera'
          'ge',
      )
      return Qt3DRender.Render.AlphaCoverage._cuteInside(address, self)

    @pointSize.GET
    def _getPointSize(self) -> Qt3DRender.Render.PointSize:
      """
      Reads Qt's data member 'Qt3DRender::Render::PointSize
      Qt3DRender::Render::StateVariant::u_Data::pointSize' in place: what it
      gives stands for the member itself, and a change made through it
      changes this Qt3DRender::Render::StateVariant::u_Data. It keeps this
      object alive while it is held.
      """
      #  reads the data member PointSize
      #      Qt3DRender::Render::StateVariant::u_Data::pointSize
      address = self.uglySide.call(
          'ritual_get_10Qt3DRender6Render12StateVariant6u_Data9pointSize',
      )
      return Qt3DRender.Render.PointSize._cuteInside(address, self)

    @polygonOffset.GET
    def _getPolygonOffset(self) -> Qt3DRender.Render.PolygonOffset:
      """
      Reads Qt's data member 'Qt3DRender::Render::PolygonOffset
      Qt3DRender::Render::StateVariant::u_Data::polygonOffset' in place: what
      it gives stands for the member itself, and a change made through it
      changes this Qt3DRender::Render::StateVariant::u_Data. It keeps this
      object alive while it is held.
      """
      #  reads the data member PolygonOffset
      #      Qt3DRender::Render::StateVariant::u_Data::polygonOffset
      address = self.uglySide.call(
          'ritual_get_10Qt3DRender6Render12StateVariant6u_Data13polygonOffs'
          'et',
      )
      return Qt3DRender.Render.PolygonOffset._cuteInside(address, self)

    @colorMask.GET
    def _getColorMask(self) -> Qt3DRender.Render.ColorMask:
      """
      Reads Qt's data member 'Qt3DRender::Render::ColorMask
      Qt3DRender::Render::StateVariant::u_Data::colorMask' in place: what it
      gives stands for the member itself, and a change made through it
      changes this Qt3DRender::Render::StateVariant::u_Data. It keeps this
      object alive while it is held.
      """
      #  reads the data member ColorMask
      #      Qt3DRender::Render::StateVariant::u_Data::colorMask
      address = self.uglySide.call(
          'ritual_get_10Qt3DRender6Render12StateVariant6u_Data9colorMask',
      )
      return Qt3DRender.Render.ColorMask._cuteInside(address, self)

    @clipPlane.GET
    def _getClipPlane(self) -> Qt3DRender.Render.ClipPlane:
      """
      Reads Qt's data member 'Qt3DRender::Render::ClipPlane
      Qt3DRender::Render::StateVariant::u_Data::clipPlane' in place: what it
      gives stands for the member itself, and a change made through it
      changes this Qt3DRender::Render::StateVariant::u_Data. It keeps this
      object alive while it is held.
      """
      #  reads the data member ClipPlane
      #      Qt3DRender::Render::StateVariant::u_Data::clipPlane
      address = self.uglySide.call(
          'ritual_get_10Qt3DRender6Render12StateVariant6u_Data9clipPlane',
      )
      return Qt3DRender.Render.ClipPlane._cuteInside(address, self)

    @seamlessCubemap.GET
    def _getSeamlessCubemap(self) -> Qt3DRender.Render.SeamlessCubemap:
      """
      Reads Qt's data member 'Qt3DRender::Render::SeamlessCubemap
      Qt3DRender::Render::StateVariant::u_Data::seamlessCubemap' in place:
      what it gives stands for the member itself, and a change made through
      it changes this Qt3DRender::Render::StateVariant::u_Data. It keeps this
      object alive while it is held.
      """
      #  reads the data member SeamlessCubemap
      #      Qt3DRender::Render::StateVariant::u_Data::seamlessCubemap
      address = self.uglySide.call(
          'ritual_get_10Qt3DRender6Render12StateVariant6u_Data15seamlessCub'
          'emap',
      )
      return Qt3DRender.Render.SeamlessCubemap._cuteInside(address, self)

    @stencilOp.GET
    def _getStencilOp(self) -> Qt3DRender.Render.StencilOp:
      """
      Reads Qt's data member 'Qt3DRender::Render::StencilOp
      Qt3DRender::Render::StateVariant::u_Data::stencilOp' in place: what it
      gives stands for the member itself, and a change made through it
      changes this Qt3DRender::Render::StateVariant::u_Data. It keeps this
      object alive while it is held.
      """
      #  reads the data member StencilOp
      #      Qt3DRender::Render::StateVariant::u_Data::stencilOp
      address = self.uglySide.call(
          'ritual_get_10Qt3DRender6Render12StateVariant6u_Data9stencilOp',
      )
      return Qt3DRender.Render.StencilOp._cuteInside(address, self)

    @stencilMask.GET
    def _getStencilMask(self) -> Qt3DRender.Render.StencilMask:
      """
      Reads Qt's data member 'Qt3DRender::Render::StencilMask
      Qt3DRender::Render::StateVariant::u_Data::stencilMask' in place: what
      it gives stands for the member itself, and a change made through it
      changes this Qt3DRender::Render::StateVariant::u_Data. It keeps this
      object alive while it is held.
      """
      #  reads the data member StencilMask
      #      Qt3DRender::Render::StateVariant::u_Data::stencilMask
      address = self.uglySide.call(
          'ritual_get_10Qt3DRender6Render12StateVariant6u_Data11stencilMask',
      )
      return Qt3DRender.Render.StencilMask._cuteInside(address, self)

    @lineWidth.GET
    def _getLineWidth(self) -> Qt3DRender.Render.LineWidth:
      """
      Reads Qt's data member 'Qt3DRender::Render::LineWidth
      Qt3DRender::Render::StateVariant::u_Data::lineWidth' in place: what it
      gives stands for the member itself, and a change made through it
      changes this Qt3DRender::Render::StateVariant::u_Data. It keeps this
      object alive while it is held.
      """
      #  reads the data member LineWidth
      #      Qt3DRender::Render::StateVariant::u_Data::lineWidth
      address = self.uglySide.call(
          'ritual_get_10Qt3DRender6Render12StateVariant6u_Data9lineWidth',
      )
      return Qt3DRender.Render.LineWidth._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @blendEquationArguments.SET
    def _setBlendEquationArguments(
        self,
        value: Qt3DRender.Render.BlendEquationArguments,
    ) -> None:
      """
      Writes Qt's data member 'Qt3DRender::Render::BlendEquationArguments
      Qt3DRender::Render::StateVariant::u_Data::blendEquationArguments'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt3DRender.Render.BlendEquationArguments):
        raise TypeException(
            'blendEquationArguments', value, Qt3DRender.Render.BlendEquationArguments)
      #  writes the data member BlendEquationArguments
      #      Qt3DRender::Render::StateVariant::u_Data::blendEquationArguments
      self.uglySide.call(
          'ritual_set_10Qt3DRender6Render12StateVariant6u_Data22blendEquati'
          'onArguments',
          self._valueOf(value),
      )

    @blendEquation.SET
    def _setBlendEquation(
        self,
        value: Qt3DRender.Render.BlendEquation,
    ) -> None:
      """
      Writes Qt's data member 'Qt3DRender::Render::BlendEquation
      Qt3DRender::Render::StateVariant::u_Data::blendEquation'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt3DRender.Render.BlendEquation):
        raise TypeException(
            'blendEquation', value, Qt3DRender.Render.BlendEquation)
      #  writes the data member BlendEquation
      #      Qt3DRender::Render::StateVariant::u_Data::blendEquation
      self.uglySide.call(
          'ritual_set_10Qt3DRender6Render12StateVariant6u_Data13blendEquati'
          'on',
          self._valueOf(value),
      )

    @alphaFunc.SET
    def _setAlphaFunc(self, value: Qt3DRender.Render.AlphaFunc) -> None:
      """
      Writes Qt's data member 'Qt3DRender::Render::AlphaFunc
      Qt3DRender::Render::StateVariant::u_Data::alphaFunc'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt3DRender.Render.AlphaFunc):
        raise TypeException('alphaFunc', value, Qt3DRender.Render.AlphaFunc)
      #  writes the data member AlphaFunc
      #      Qt3DRender::Render::StateVariant::u_Data::alphaFunc
      self.uglySide.call(
          'ritual_set_10Qt3DRender6Render12StateVariant6u_Data9alphaFunc',
          self._valueOf(value),
      )

    @msaaEnabled.SET
    def _setMsaaEnabled(self, value: Qt3DRender.Render.MSAAEnabled) -> None:
      """
      Writes Qt's data member 'Qt3DRender::Render::MSAAEnabled
      Qt3DRender::Render::StateVariant::u_Data::msaaEnabled'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt3DRender.Render.MSAAEnabled):
        raise TypeException(
            'msaaEnabled', value, Qt3DRender.Render.MSAAEnabled)
      #  writes the data member MSAAEnabled
      #      Qt3DRender::Render::StateVariant::u_Data::msaaEnabled
      self.uglySide.call(
          'ritual_set_10Qt3DRender6Render12StateVariant6u_Data11msaaEnabled',
          self._valueOf(value),
      )

    @depthRange.SET
    def _setDepthRange(self, value: Qt3DRender.Render.DepthRange) -> None:
      """
      Writes Qt's data member 'Qt3DRender::Render::DepthRange
      Qt3DRender::Render::StateVariant::u_Data::depthRange'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt3DRender.Render.DepthRange):
        raise TypeException(
            'depthRange', value, Qt3DRender.Render.DepthRange)
      #  writes the data member DepthRange
      #      Qt3DRender::Render::StateVariant::u_Data::depthRange
      self.uglySide.call(
          'ritual_set_10Qt3DRender6Render12StateVariant6u_Data10depthRange',
          self._valueOf(value),
      )

    @depthTest.SET
    def _setDepthTest(self, value: Qt3DRender.Render.DepthTest) -> None:
      """
      Writes Qt's data member 'Qt3DRender::Render::DepthTest
      Qt3DRender::Render::StateVariant::u_Data::depthTest'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt3DRender.Render.DepthTest):
        raise TypeException('depthTest', value, Qt3DRender.Render.DepthTest)
      #  writes the data member DepthTest
      #      Qt3DRender::Render::StateVariant::u_Data::depthTest
      self.uglySide.call(
          'ritual_set_10Qt3DRender6Render12StateVariant6u_Data9depthTest',
          self._valueOf(value),
      )

    @noDepthMask.SET
    def _setNoDepthMask(self, value: Qt3DRender.Render.NoDepthMask) -> None:
      """
      Writes Qt's data member 'Qt3DRender::Render::NoDepthMask
      Qt3DRender::Render::StateVariant::u_Data::noDepthMask'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt3DRender.Render.NoDepthMask):
        raise TypeException(
            'noDepthMask', value, Qt3DRender.Render.NoDepthMask)
      #  writes the data member NoDepthMask
      #      Qt3DRender::Render::StateVariant::u_Data::noDepthMask
      self.uglySide.call(
          'ritual_set_10Qt3DRender6Render12StateVariant6u_Data11noDepthMask',
          self._valueOf(value),
      )

    @cullFace.SET
    def _setCullFace(self, value: Qt3DRender.Render.CullFace) -> None:
      """
      Writes Qt's data member 'Qt3DRender::Render::CullFace
      Qt3DRender::Render::StateVariant::u_Data::cullFace'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt3DRender.Render.CullFace):
        raise TypeException('cullFace', value, Qt3DRender.Render.CullFace)
      #  writes the data member CullFace
      #      Qt3DRender::Render::StateVariant::u_Data::cullFace
      self.uglySide.call(
          'ritual_set_10Qt3DRender6Render12StateVariant6u_Data8cullFace',
          self._valueOf(value),
      )

    @frontFace.SET
    def _setFrontFace(self, value: Qt3DRender.Render.FrontFace) -> None:
      """
      Writes Qt's data member 'Qt3DRender::Render::FrontFace
      Qt3DRender::Render::StateVariant::u_Data::frontFace'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt3DRender.Render.FrontFace):
        raise TypeException('frontFace', value, Qt3DRender.Render.FrontFace)
      #  writes the data member FrontFace
      #      Qt3DRender::Render::StateVariant::u_Data::frontFace
      self.uglySide.call(
          'ritual_set_10Qt3DRender6Render12StateVariant6u_Data9frontFace',
          self._valueOf(value),
      )

    @dithering.SET
    def _setDithering(self, value: Qt3DRender.Render.Dithering) -> None:
      """
      Writes Qt's data member 'Qt3DRender::Render::Dithering
      Qt3DRender::Render::StateVariant::u_Data::dithering'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt3DRender.Render.Dithering):
        raise TypeException('dithering', value, Qt3DRender.Render.Dithering)
      #  writes the data member Dithering
      #      Qt3DRender::Render::StateVariant::u_Data::dithering
      self.uglySide.call(
          'ritual_set_10Qt3DRender6Render12StateVariant6u_Data9dithering',
          self._valueOf(value),
      )

    @scissorTest.SET
    def _setScissorTest(self, value: Qt3DRender.Render.ScissorTest) -> None:
      """
      Writes Qt's data member 'Qt3DRender::Render::ScissorTest
      Qt3DRender::Render::StateVariant::u_Data::scissorTest'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt3DRender.Render.ScissorTest):
        raise TypeException(
            'scissorTest', value, Qt3DRender.Render.ScissorTest)
      #  writes the data member ScissorTest
      #      Qt3DRender::Render::StateVariant::u_Data::scissorTest
      self.uglySide.call(
          'ritual_set_10Qt3DRender6Render12StateVariant6u_Data11scissorTest',
          self._valueOf(value),
      )

    @stencilTest.SET
    def _setStencilTest(self, value: Qt3DRender.Render.StencilTest) -> None:
      """
      Writes Qt's data member 'Qt3DRender::Render::StencilTest
      Qt3DRender::Render::StateVariant::u_Data::stencilTest'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt3DRender.Render.StencilTest):
        raise TypeException(
            'stencilTest', value, Qt3DRender.Render.StencilTest)
      #  writes the data member StencilTest
      #      Qt3DRender::Render::StateVariant::u_Data::stencilTest
      self.uglySide.call(
          'ritual_set_10Qt3DRender6Render12StateVariant6u_Data11stencilTest',
          self._valueOf(value),
      )

    @alphaCoverage.SET
    def _setAlphaCoverage(
        self,
        value: Qt3DRender.Render.AlphaCoverage,
    ) -> None:
      """
      Writes Qt's data member 'Qt3DRender::Render::AlphaCoverage
      Qt3DRender::Render::StateVariant::u_Data::alphaCoverage'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt3DRender.Render.AlphaCoverage):
        raise TypeException(
            'alphaCoverage', value, Qt3DRender.Render.AlphaCoverage)
      #  writes the data member AlphaCoverage
      #      Qt3DRender::Render::StateVariant::u_Data::alphaCoverage
      self.uglySide.call(
          'ritual_set_10Qt3DRender6Render12StateVariant6u_Data13alphaCovera'
          'ge',
          self._valueOf(value),
      )

    @pointSize.SET
    def _setPointSize(self, value: Qt3DRender.Render.PointSize) -> None:
      """
      Writes Qt's data member 'Qt3DRender::Render::PointSize
      Qt3DRender::Render::StateVariant::u_Data::pointSize'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt3DRender.Render.PointSize):
        raise TypeException('pointSize', value, Qt3DRender.Render.PointSize)
      #  writes the data member PointSize
      #      Qt3DRender::Render::StateVariant::u_Data::pointSize
      self.uglySide.call(
          'ritual_set_10Qt3DRender6Render12StateVariant6u_Data9pointSize',
          self._valueOf(value),
      )

    @polygonOffset.SET
    def _setPolygonOffset(
        self,
        value: Qt3DRender.Render.PolygonOffset,
    ) -> None:
      """
      Writes Qt's data member 'Qt3DRender::Render::PolygonOffset
      Qt3DRender::Render::StateVariant::u_Data::polygonOffset'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt3DRender.Render.PolygonOffset):
        raise TypeException(
            'polygonOffset', value, Qt3DRender.Render.PolygonOffset)
      #  writes the data member PolygonOffset
      #      Qt3DRender::Render::StateVariant::u_Data::polygonOffset
      self.uglySide.call(
          'ritual_set_10Qt3DRender6Render12StateVariant6u_Data13polygonOffs'
          'et',
          self._valueOf(value),
      )

    @colorMask.SET
    def _setColorMask(self, value: Qt3DRender.Render.ColorMask) -> None:
      """
      Writes Qt's data member 'Qt3DRender::Render::ColorMask
      Qt3DRender::Render::StateVariant::u_Data::colorMask'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt3DRender.Render.ColorMask):
        raise TypeException('colorMask', value, Qt3DRender.Render.ColorMask)
      #  writes the data member ColorMask
      #      Qt3DRender::Render::StateVariant::u_Data::colorMask
      self.uglySide.call(
          'ritual_set_10Qt3DRender6Render12StateVariant6u_Data9colorMask',
          self._valueOf(value),
      )

    @clipPlane.SET
    def _setClipPlane(self, value: Qt3DRender.Render.ClipPlane) -> None:
      """
      Writes Qt's data member 'Qt3DRender::Render::ClipPlane
      Qt3DRender::Render::StateVariant::u_Data::clipPlane'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt3DRender.Render.ClipPlane):
        raise TypeException('clipPlane', value, Qt3DRender.Render.ClipPlane)
      #  writes the data member ClipPlane
      #      Qt3DRender::Render::StateVariant::u_Data::clipPlane
      self.uglySide.call(
          'ritual_set_10Qt3DRender6Render12StateVariant6u_Data9clipPlane',
          self._valueOf(value),
      )

    @seamlessCubemap.SET
    def _setSeamlessCubemap(
        self,
        value: Qt3DRender.Render.SeamlessCubemap,
    ) -> None:
      """
      Writes Qt's data member 'Qt3DRender::Render::SeamlessCubemap
      Qt3DRender::Render::StateVariant::u_Data::seamlessCubemap'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt3DRender.Render.SeamlessCubemap):
        raise TypeException(
            'seamlessCubemap', value, Qt3DRender.Render.SeamlessCubemap)
      #  writes the data member SeamlessCubemap
      #      Qt3DRender::Render::StateVariant::u_Data::seamlessCubemap
      self.uglySide.call(
          'ritual_set_10Qt3DRender6Render12StateVariant6u_Data15seamlessCub'
          'emap',
          self._valueOf(value),
      )

    @stencilOp.SET
    def _setStencilOp(self, value: Qt3DRender.Render.StencilOp) -> None:
      """
      Writes Qt's data member 'Qt3DRender::Render::StencilOp
      Qt3DRender::Render::StateVariant::u_Data::stencilOp'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt3DRender.Render.StencilOp):
        raise TypeException('stencilOp', value, Qt3DRender.Render.StencilOp)
      #  writes the data member StencilOp
      #      Qt3DRender::Render::StateVariant::u_Data::stencilOp
      self.uglySide.call(
          'ritual_set_10Qt3DRender6Render12StateVariant6u_Data9stencilOp',
          self._valueOf(value),
      )

    @stencilMask.SET
    def _setStencilMask(self, value: Qt3DRender.Render.StencilMask) -> None:
      """
      Writes Qt's data member 'Qt3DRender::Render::StencilMask
      Qt3DRender::Render::StateVariant::u_Data::stencilMask'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt3DRender.Render.StencilMask):
        raise TypeException(
            'stencilMask', value, Qt3DRender.Render.StencilMask)
      #  writes the data member StencilMask
      #      Qt3DRender::Render::StateVariant::u_Data::stencilMask
      self.uglySide.call(
          'ritual_set_10Qt3DRender6Render12StateVariant6u_Data11stencilMask',
          self._valueOf(value),
      )

    @lineWidth.SET
    def _setLineWidth(self, value: Qt3DRender.Render.LineWidth) -> None:
      """
      Writes Qt's data member 'Qt3DRender::Render::LineWidth
      Qt3DRender::Render::StateVariant::u_Data::lineWidth'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt3DRender.Render.LineWidth):
        raise TypeException('lineWidth', value, Qt3DRender.Render.LineWidth)
      #  writes the data member LineWidth
      #      Qt3DRender::Render::StateVariant::u_Data::lineWidth
      self.uglySide.call(
          'ritual_set_10Qt3DRender6Render12StateVariant6u_Data9lineWidth',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> u_Data:
      """
      Gives a new Qt3DRender::Render::StateVariant::u_Data made by Qt's copy
      constructor: a C++ Qt3DRender::Render::StateVariant::u_Data of its own,
      which Python owns, holding what this one holds.
      """
      return StateVariant.u_Data(self)

    def __deepcopy__(self, memo: dict) -> u_Data:
      """As '__copy__': C++ copies a Qt3DRender::Render::StateVariant::u_Data whole."""
      return StateVariant.u_Data(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DRender::Render::StateVariant::u_Data::u_Data()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-render-statevariant-u_data.html
      """
      #  Qt3DRender::Render::StateVariant::u_Data::u_Data()
      self._noteCreation(StateVariant.u_Data, lambda: Rituals.callFrom(
          'Qt3DRender',
          'ritual_ZN10Qt3DRender6Render12StateVariant6u_DataC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: StateVariant.u_Data) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DRender::Render::StateVariant::u_Data::u_Data(const u_Data
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-render-statevariant-u_data.html

      Parameters
      ----------

      other : StateVariant.u_Data
        Passed on as a value: Qt reads the C++
        Qt3DRender::Render::StateVariant::u_Data, which stays Python's own.
      """
      #  Qt3DRender::Render::StateVariant::u_Data::u_Data(const u_Data
      #      &other)
      self._noteCreation(StateVariant.u_Data, lambda: Rituals.callFrom(
          'Qt3DRender',
          'ritual_ZN10Qt3DRender6Render12StateVariant6u_DataC1ERKS2_',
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
  __qt_class__ = 'Qt3DRender::Render::StateVariant'

  #  Qt's '~Qt3DRender::Render::StateVariant()'. Naming it makes this a value
  #  class: Python owns every C++ Qt3DRender::Render::StateVariant behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10Qt3DRender6Render12StateVariantD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::StateVariant, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  type = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @type.GET
  def _getType(self) -> Qt3DRender.Render.StateMask:
    """
    Reads Qt's data member 'Qt3DRender::Render::StateMask
    Qt3DRender::Render::StateVariant::type'.
    """
    #  reads the data member StateMask Qt3DRender::Render::StateVariant::type
    return Qt3DRender.Render.StateMask(self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12StateVariant4type',
    ))

  def constState(self) -> Optional[Qt3DRender.Render.RenderStateImpl]:
    """
    Calls Qt's 'const RenderStateImpl
    *Qt3DRender::Render::StateVariant::constState() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-statevariant.html#constState

    Returns
    -------

    Optional[Qt3DRender.Render.RenderStateImpl]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const RenderStateImpl *Qt3DRender::Render::StateVariant::constState()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12StateVariant10constStateEv',
    )
    return Qt3DRender.Render.RenderStateImpl._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @type.SET
  def _setType(self, value: Qt3DRender.Render.StateMask) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::StateMask
    Qt3DRender::Render::StateVariant::type'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.Render.StateMask):
      raise TypeException('type', value, Qt3DRender.Render.StateMask)
    #  writes the data member StateMask
    #      Qt3DRender::Render::StateVariant::type
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12StateVariant4type', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> StateVariant:
    """
    Gives a new Qt3DRender::Render::StateVariant made by Qt's copy
    constructor: a C++ Qt3DRender::Render::StateVariant of its own, which
    Python owns, holding what this one holds.
    """
    return StateVariant(self)

  def __deepcopy__(self, memo: dict) -> StateVariant:
    """As '__copy__': C++ copies a Qt3DRender::Render::StateVariant whole."""
    return StateVariant(self)

  @overload(THIS)
  def __eq__(self, other: StateVariant) -> bool:
    """
    Calls Qt's 'bool Qt3DRender::Render::StateVariant::operator==(const
    StateVariant &other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-statevariant.html#operator==

    Parameters
    ----------

    other : StateVariant
      Passed on as a value: Qt reads the C++
      Qt3DRender::Render::StateVariant, which stays Python's own.
    """
    #  bool Qt3DRender::Render::StateVariant::operator==(const StateVariant
    #      &other) const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12StateVarianteqERKS1_',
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

  @overload(THIS)
  def __ne__(self, other: StateVariant) -> bool:
    """
    Calls Qt's 'bool Qt3DRender::Render::StateVariant::operator!=(const
    StateVariant &other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-statevariant.html#operator!=

    Parameters
    ----------

    other : StateVariant
      Passed on as a value: Qt reads the C++
      Qt3DRender::Render::StateVariant, which stays Python's own.
    """
    #  bool Qt3DRender::Render::StateVariant::operator!=(const StateVariant
    #      &other) const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12StateVariantneERKS1_',
        self._valueOf(other),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::StateVariant::StateVariant()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-statevariant.html#StateVariant
    """
    #  Qt3DRender::Render::StateVariant::StateVariant()
    self._noteCreation(StateVariant, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender6Render12StateVariantC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: StateVariant) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::StateVariant::StateVariant(const
    Qt3DRender::Render::StateVariant &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-statevariant.html#StateVariant

    Parameters
    ----------

    other : StateVariant
      Passed on as a value: Qt reads the C++
      Qt3DRender::Render::StateVariant, which stays Python's own.
    """
    #  Qt3DRender::Render::StateVariant::StateVariant(const
    #      Qt3DRender::Render::StateVariant &other)
    self._noteCreation(StateVariant, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender6Render12StateVariantC1ERKS1_',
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

  def state(self) -> Optional[Qt3DRender.Render.RenderStateImpl]:
    """
    Calls Qt's 'RenderStateImpl *Qt3DRender::Render::StateVariant::state()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-statevariant.html#state

    Returns
    -------

    Optional[Qt3DRender.Render.RenderStateImpl]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  RenderStateImpl *Qt3DRender::Render::StateVariant::state()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render12StateVariant5stateEv',
    )
    return Qt3DRender.Render.RenderStateImpl._cuteAt(address)

  @staticmethod
  def createState(*__, **_) -> Never:
    """
    Qt's 'Qt3DRender::Render::StateVariant::createState': a template: a
    pattern and no single function.
    """
    raise NotImplementedError(
        "'Qt3DRender.Render.StateVariant.createState' has no cute function "
        "yet. Qt's 'Qt3DRender::Render::StateVariant::createState': a "
        "template: a pattern and no single function.")

  @staticmethod
  def fromValue(*__, **_) -> Never:
    """
    Qt's 'Qt3DRender::Render::StateVariant::fromValue': a template: a pattern
    and no single function.
    """
    raise NotImplementedError(
        "'Qt3DRender.Render.StateVariant.fromValue' has no cute function "
        "yet. Qt's 'Qt3DRender::Render::StateVariant::fromValue': a "
        "template: a pattern and no single function.")
