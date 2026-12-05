"""
QCState binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcpainterengineutils_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QCState to be private: it declares the class in a header it calls
#  private. cutienator does not care. Qt hands objects of the class out all
#  the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList
from . import QCanvasPainter


class QCState(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCState: a plain Python object standing in front of
  one C++ QCState.

  C++ hands a QCState around as a copy, so every C++ QCState behind a cute
  one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QCState yet. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QCState that Python can read are
  attributes, 27 in all: 'transform', 'brushTransform', 'font', 'clip',
  'fill', 'stroke', 'customFill', 'customStroke', 'strokeWidth', 'antialias',
  'miterLimit', 'alpha', 'brightness', 'contrast', 'saturation',
  'textLineHeight', 'textAntialias', 'compositeOperation', 'lineJoin',
  'lineCap', 'winding', 'textWrapMode', 'textAlignment', 'textBaseline',
  'textDirection', 'fillRule', 'blendEnable'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCState::~QCState()': the destructor: Python removes its C++
    QCState by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QCState is created at the first use, not by 'QCState(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCState back gives a copy the ritual made for Python,
    in a new cute QCState.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCState'

  #  Qt's '~QCState()'. Naming it makes this a value class: Python owns every
  #  C++ QCState behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN7QCStateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCState, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  transform = Field()
  brushTransform = Field()
  font = Field()
  clip = Field()
  fill = Field()
  stroke = Field()
  customFill = Field()
  customStroke = Field()
  strokeWidth = Field()
  antialias = Field()
  miterLimit = Field()
  alpha = Field()
  brightness = Field()
  contrast = Field()
  saturation = Field()
  textLineHeight = Field()
  textAntialias = Field()
  compositeOperation = Field()
  lineJoin = Field()
  lineCap = Field()
  winding = Field()
  textWrapMode = Field()
  textAlignment = Field()
  textBaseline = Field()
  textDirection = Field()
  fillRule = Field()
  blendEnable = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @transform.GET
  def _getTransform(self) -> QTransform:
    """
    Reads Qt's data member 'QTransform QCState::transform' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QCState. It keeps this object alive while it is held.
    """
    #  reads the data member QTransform QCState::transform
    address = self.uglySide.call('ritual_get_7QCState9transform')
    from ..QtGui import QTransform
    return QTransform._cuteInside(address, self)

  @brushTransform.GET
  def _getBrushTransform(self) -> QTransform:
    """
    Reads Qt's data member 'QTransform QCState::brushTransform' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QCState. It keeps this object alive while it is held.
    """
    #  reads the data member QTransform QCState::brushTransform
    address = self.uglySide.call('ritual_get_7QCState14brushTransform')
    from ..QtGui import QTransform
    return QTransform._cuteInside(address, self)

  @font.GET
  def _getFont(self) -> QFont:
    """
    Reads Qt's data member 'QFont QCState::font' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QCState. It keeps this object alive while it is held.
    """
    #  reads the data member QFont QCState::font
    address = self.uglySide.call('ritual_get_7QCState4font')
    from ..QtGui import QFont
    return QFont._cuteInside(address, self)

  @clip.GET
  def _getClip(self) -> QCClip:
    """
    Reads Qt's data member 'QCClip QCState::clip' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QCState. It keeps this object alive while it is held.
    """
    #  reads the data member QCClip QCState::clip
    address = self.uglySide.call('ritual_get_7QCState4clip')
    from . import QCClip
    return QCClip._cuteInside(address, self)

  @fill.GET
  def _getFill(self) -> QCPaint:
    """
    Reads Qt's data member 'QCPaint QCState::fill' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QCState. It keeps this object alive while it is held.
    """
    #  reads the data member QCPaint QCState::fill
    address = self.uglySide.call('ritual_get_7QCState4fill')
    from . import QCPaint
    return QCPaint._cuteInside(address, self)

  @stroke.GET
  def _getStroke(self) -> QCPaint:
    """
    Reads Qt's data member 'QCPaint QCState::stroke' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QCState. It keeps this object alive while it is held.
    """
    #  reads the data member QCPaint QCState::stroke
    address = self.uglySide.call('ritual_get_7QCState6stroke')
    from . import QCPaint
    return QCPaint._cuteInside(address, self)

  @customFill.GET
  def _getCustomFill(self) -> QCanvasBrush:
    """
    Reads Qt's data member 'QCanvasBrush QCState::customFill' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QCState. It keeps this object alive while it is held.
    """
    #  reads the data member QCanvasBrush QCState::customFill
    address = self.uglySide.call('ritual_get_7QCState10customFill')
    from . import QCanvasBrush
    return QCanvasBrush._cuteInside(address, self)

  @customStroke.GET
  def _getCustomStroke(self) -> QCanvasBrush:
    """
    Reads Qt's data member 'QCanvasBrush QCState::customStroke' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QCState. It keeps this object alive while it is held.
    """
    #  reads the data member QCanvasBrush QCState::customStroke
    address = self.uglySide.call('ritual_get_7QCState12customStroke')
    from . import QCanvasBrush
    return QCanvasBrush._cuteInside(address, self)

  @strokeWidth.GET
  def _getStrokeWidth(self) -> float:
    """
    Reads Qt's data member 'float QCState::strokeWidth'.
    """
    #  reads the data member float QCState::strokeWidth
    return self.uglySide.call('ritual_get_7QCState11strokeWidth')

  @antialias.GET
  def _getAntialias(self) -> float:
    """
    Reads Qt's data member 'float QCState::antialias'.
    """
    #  reads the data member float QCState::antialias
    return self.uglySide.call('ritual_get_7QCState9antialias')

  @miterLimit.GET
  def _getMiterLimit(self) -> float:
    """
    Reads Qt's data member 'float QCState::miterLimit'.
    """
    #  reads the data member float QCState::miterLimit
    return self.uglySide.call('ritual_get_7QCState10miterLimit')

  @alpha.GET
  def _getAlpha(self) -> float:
    """
    Reads Qt's data member 'float QCState::alpha'.
    """
    #  reads the data member float QCState::alpha
    return self.uglySide.call('ritual_get_7QCState5alpha')

  @brightness.GET
  def _getBrightness(self) -> float:
    """
    Reads Qt's data member 'float QCState::brightness'.
    """
    #  reads the data member float QCState::brightness
    return self.uglySide.call('ritual_get_7QCState10brightness')

  @contrast.GET
  def _getContrast(self) -> float:
    """
    Reads Qt's data member 'float QCState::contrast'.
    """
    #  reads the data member float QCState::contrast
    return self.uglySide.call('ritual_get_7QCState8contrast')

  @saturation.GET
  def _getSaturation(self) -> float:
    """
    Reads Qt's data member 'float QCState::saturation'.
    """
    #  reads the data member float QCState::saturation
    return self.uglySide.call('ritual_get_7QCState10saturation')

  @textLineHeight.GET
  def _getTextLineHeight(self) -> float:
    """
    Reads Qt's data member 'float QCState::textLineHeight'.
    """
    #  reads the data member float QCState::textLineHeight
    return self.uglySide.call('ritual_get_7QCState14textLineHeight')

  @textAntialias.GET
  def _getTextAntialias(self) -> float:
    """
    Reads Qt's data member 'float QCState::textAntialias'.
    """
    #  reads the data member float QCState::textAntialias
    return self.uglySide.call('ritual_get_7QCState13textAntialias')

  @compositeOperation.GET
  def _getCompositeOperation(self) -> QCanvasPainter.CompositeOperation:
    """
    Reads Qt's data member 'QCanvasPainter::CompositeOperation
    QCState::compositeOperation'.
    """
    #  reads the data member QCanvasPainter::CompositeOperation
    #      QCState::compositeOperation
    return QCanvasPainter.CompositeOperation(self.uglySide.call(
        'ritual_get_7QCState18compositeOperation',
    ))

  @lineJoin.GET
  def _getLineJoin(self) -> QCanvasPainter.LineJoin:
    """
    Reads Qt's data member 'QCanvasPainter::LineJoin QCState::lineJoin'.
    """
    #  reads the data member QCanvasPainter::LineJoin QCState::lineJoin
    return QCanvasPainter.LineJoin(self.uglySide.call(
        'ritual_get_7QCState8lineJoin',
    ))

  @lineCap.GET
  def _getLineCap(self) -> QCanvasPainter.LineCap:
    """
    Reads Qt's data member 'QCanvasPainter::LineCap QCState::lineCap'.
    """
    #  reads the data member QCanvasPainter::LineCap QCState::lineCap
    return QCanvasPainter.LineCap(self.uglySide.call(
        'ritual_get_7QCState7lineCap',
    ))

  @winding.GET
  def _getWinding(self) -> QCanvasPainter.PathWinding:
    """
    Reads Qt's data member 'QCanvasPainter::PathWinding QCState::winding'.
    """
    #  reads the data member QCanvasPainter::PathWinding QCState::winding
    return QCanvasPainter.PathWinding(self.uglySide.call(
        'ritual_get_7QCState7winding',
    ))

  @textWrapMode.GET
  def _getTextWrapMode(self) -> QCanvasPainter.WrapMode:
    """
    Reads Qt's data member 'QCanvasPainter::WrapMode QCState::textWrapMode'.
    """
    #  reads the data member QCanvasPainter::WrapMode QCState::textWrapMode
    return QCanvasPainter.WrapMode(self.uglySide.call(
        'ritual_get_7QCState12textWrapMode',
    ))

  @textAlignment.GET
  def _getTextAlignment(self) -> QCanvasPainter.TextAlign:
    """
    Reads Qt's data member 'QCanvasPainter::TextAlign
    QCState::textAlignment'.
    """
    #  reads the data member QCanvasPainter::TextAlign QCState::textAlignment
    return QCanvasPainter.TextAlign(self.uglySide.call(
        'ritual_get_7QCState13textAlignment',
    ))

  @textBaseline.GET
  def _getTextBaseline(self) -> QCanvasPainter.TextBaseline:
    """
    Reads Qt's data member 'QCanvasPainter::TextBaseline
    QCState::textBaseline'.
    """
    #  reads the data member QCanvasPainter::TextBaseline
    #      QCState::textBaseline
    return QCanvasPainter.TextBaseline(self.uglySide.call(
        'ritual_get_7QCState12textBaseline',
    ))

  @textDirection.GET
  def _getTextDirection(self) -> QCanvasPainter.TextDirection:
    """
    Reads Qt's data member 'QCanvasPainter::TextDirection
    QCState::textDirection'.
    """
    #  reads the data member QCanvasPainter::TextDirection
    #      QCState::textDirection
    return QCanvasPainter.TextDirection(self.uglySide.call(
        'ritual_get_7QCState13textDirection',
    ))

  @fillRule.GET
  def _getFillRule(self) -> QCanvasPainter.FillRule:
    """
    Reads Qt's data member 'QCanvasPainter::FillRule QCState::fillRule'.
    """
    #  reads the data member QCanvasPainter::FillRule QCState::fillRule
    return QCanvasPainter.FillRule(self.uglySide.call(
        'ritual_get_7QCState8fillRule',
    ))

  @blendEnable.GET
  def _getBlendEnable(self) -> bool:
    """
    Reads Qt's data member 'bool QCState::blendEnable'.
    """
    #  reads the data member bool QCState::blendEnable
    return self.uglySide.call('ritual_get_7QCState11blendEnable')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @transform.SET
  def _setTransform(self, value: QTransform) -> None:
    """
    Writes Qt's data member 'QTransform QCState::transform'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QTransform
    if not isinstance(value, QTransform):
      raise TypeException('transform', value, QTransform)
    #  writes the data member QTransform QCState::transform
    self.uglySide.call('ritual_set_7QCState9transform', self._valueOf(value))

  @brushTransform.SET
  def _setBrushTransform(self, value: QTransform) -> None:
    """
    Writes Qt's data member 'QTransform QCState::brushTransform'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QTransform
    if not isinstance(value, QTransform):
      raise TypeException('brushTransform', value, QTransform)
    #  writes the data member QTransform QCState::brushTransform
    self.uglySide.call(
        'ritual_set_7QCState14brushTransform', self._valueOf(value),
    )

  @font.SET
  def _setFont(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont QCState::font'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QFont
    if not isinstance(value, QFont):
      raise TypeException('font', value, QFont)
    #  writes the data member QFont QCState::font
    self.uglySide.call('ritual_set_7QCState4font', self._valueOf(value))

  @clip.SET
  def _setClip(self, value: QCClip) -> None:
    """
    Writes Qt's data member 'QCClip QCState::clip'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QCClip
    if not isinstance(value, QCClip):
      raise TypeException('clip', value, QCClip)
    #  writes the data member QCClip QCState::clip
    self.uglySide.call('ritual_set_7QCState4clip', self._valueOf(value))

  @fill.SET
  def _setFill(self, value: QCPaint) -> None:
    """
    Writes Qt's data member 'QCPaint QCState::fill'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QCPaint
    if not isinstance(value, QCPaint):
      raise TypeException('fill', value, QCPaint)
    #  writes the data member QCPaint QCState::fill
    self.uglySide.call('ritual_set_7QCState4fill', self._valueOf(value))

  @stroke.SET
  def _setStroke(self, value: QCPaint) -> None:
    """
    Writes Qt's data member 'QCPaint QCState::stroke'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QCPaint
    if not isinstance(value, QCPaint):
      raise TypeException('stroke', value, QCPaint)
    #  writes the data member QCPaint QCState::stroke
    self.uglySide.call('ritual_set_7QCState6stroke', self._valueOf(value))

  @customFill.SET
  def _setCustomFill(self, value: QCanvasBrush) -> None:
    """
    Writes Qt's data member 'QCanvasBrush QCState::customFill'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QCanvasBrush
    if not isinstance(value, QCanvasBrush):
      raise TypeException('customFill', value, QCanvasBrush)
    #  writes the data member QCanvasBrush QCState::customFill
    self.uglySide.call(
        'ritual_set_7QCState10customFill', self._valueOf(value),
    )

  @customStroke.SET
  def _setCustomStroke(self, value: QCanvasBrush) -> None:
    """
    Writes Qt's data member 'QCanvasBrush QCState::customStroke'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QCanvasBrush
    if not isinstance(value, QCanvasBrush):
      raise TypeException('customStroke', value, QCanvasBrush)
    #  writes the data member QCanvasBrush QCState::customStroke
    self.uglySide.call(
        'ritual_set_7QCState12customStroke', self._valueOf(value),
    )

  @strokeWidth.SET
  def _setStrokeWidth(self, value: float) -> None:
    """
    Writes Qt's data member 'float QCState::strokeWidth'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('strokeWidth', value, int, float)
    #  writes the data member float QCState::strokeWidth
    self.uglySide.call('ritual_set_7QCState11strokeWidth', value)

  @antialias.SET
  def _setAntialias(self, value: float) -> None:
    """
    Writes Qt's data member 'float QCState::antialias'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('antialias', value, int, float)
    #  writes the data member float QCState::antialias
    self.uglySide.call('ritual_set_7QCState9antialias', value)

  @miterLimit.SET
  def _setMiterLimit(self, value: float) -> None:
    """
    Writes Qt's data member 'float QCState::miterLimit'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('miterLimit', value, int, float)
    #  writes the data member float QCState::miterLimit
    self.uglySide.call('ritual_set_7QCState10miterLimit', value)

  @alpha.SET
  def _setAlpha(self, value: float) -> None:
    """
    Writes Qt's data member 'float QCState::alpha'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('alpha', value, int, float)
    #  writes the data member float QCState::alpha
    self.uglySide.call('ritual_set_7QCState5alpha', value)

  @brightness.SET
  def _setBrightness(self, value: float) -> None:
    """
    Writes Qt's data member 'float QCState::brightness'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('brightness', value, int, float)
    #  writes the data member float QCState::brightness
    self.uglySide.call('ritual_set_7QCState10brightness', value)

  @contrast.SET
  def _setContrast(self, value: float) -> None:
    """
    Writes Qt's data member 'float QCState::contrast'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('contrast', value, int, float)
    #  writes the data member float QCState::contrast
    self.uglySide.call('ritual_set_7QCState8contrast', value)

  @saturation.SET
  def _setSaturation(self, value: float) -> None:
    """
    Writes Qt's data member 'float QCState::saturation'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('saturation', value, int, float)
    #  writes the data member float QCState::saturation
    self.uglySide.call('ritual_set_7QCState10saturation', value)

  @textLineHeight.SET
  def _setTextLineHeight(self, value: float) -> None:
    """
    Writes Qt's data member 'float QCState::textLineHeight'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('textLineHeight', value, int, float)
    #  writes the data member float QCState::textLineHeight
    self.uglySide.call('ritual_set_7QCState14textLineHeight', value)

  @textAntialias.SET
  def _setTextAntialias(self, value: float) -> None:
    """
    Writes Qt's data member 'float QCState::textAntialias'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('textAntialias', value, int, float)
    #  writes the data member float QCState::textAntialias
    self.uglySide.call('ritual_set_7QCState13textAntialias', value)

  @compositeOperation.SET
  def _setCompositeOperation(
      self,
      value: QCanvasPainter.CompositeOperation,
  ) -> None:
    """
    Writes Qt's data member 'QCanvasPainter::CompositeOperation
    QCState::compositeOperation'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QCanvasPainter.CompositeOperation):
      raise TypeException(
          'compositeOperation', value, QCanvasPainter.CompositeOperation)
    #  writes the data member QCanvasPainter::CompositeOperation
    #      QCState::compositeOperation
    self.uglySide.call(
        'ritual_set_7QCState18compositeOperation', value.value,
    )

  @lineJoin.SET
  def _setLineJoin(self, value: QCanvasPainter.LineJoin) -> None:
    """
    Writes Qt's data member 'QCanvasPainter::LineJoin QCState::lineJoin'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QCanvasPainter.LineJoin):
      raise TypeException('lineJoin', value, QCanvasPainter.LineJoin)
    #  writes the data member QCanvasPainter::LineJoin QCState::lineJoin
    self.uglySide.call('ritual_set_7QCState8lineJoin', value.value)

  @lineCap.SET
  def _setLineCap(self, value: QCanvasPainter.LineCap) -> None:
    """
    Writes Qt's data member 'QCanvasPainter::LineCap QCState::lineCap'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QCanvasPainter.LineCap):
      raise TypeException('lineCap', value, QCanvasPainter.LineCap)
    #  writes the data member QCanvasPainter::LineCap QCState::lineCap
    self.uglySide.call('ritual_set_7QCState7lineCap', value.value)

  @winding.SET
  def _setWinding(self, value: QCanvasPainter.PathWinding) -> None:
    """
    Writes Qt's data member 'QCanvasPainter::PathWinding QCState::winding'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QCanvasPainter.PathWinding):
      raise TypeException('winding', value, QCanvasPainter.PathWinding)
    #  writes the data member QCanvasPainter::PathWinding QCState::winding
    self.uglySide.call('ritual_set_7QCState7winding', value.value)

  @textWrapMode.SET
  def _setTextWrapMode(self, value: QCanvasPainter.WrapMode) -> None:
    """
    Writes Qt's data member 'QCanvasPainter::WrapMode QCState::textWrapMode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QCanvasPainter.WrapMode):
      raise TypeException('textWrapMode', value, QCanvasPainter.WrapMode)
    #  writes the data member QCanvasPainter::WrapMode QCState::textWrapMode
    self.uglySide.call('ritual_set_7QCState12textWrapMode', value.value)

  @textAlignment.SET
  def _setTextAlignment(self, value: QCanvasPainter.TextAlign) -> None:
    """
    Writes Qt's data member 'QCanvasPainter::TextAlign
    QCState::textAlignment'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QCanvasPainter.TextAlign):
      raise TypeException('textAlignment', value, QCanvasPainter.TextAlign)
    #  writes the data member QCanvasPainter::TextAlign
    #      QCState::textAlignment
    self.uglySide.call('ritual_set_7QCState13textAlignment', value.value)

  @textBaseline.SET
  def _setTextBaseline(self, value: QCanvasPainter.TextBaseline) -> None:
    """
    Writes Qt's data member 'QCanvasPainter::TextBaseline
    QCState::textBaseline'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QCanvasPainter.TextBaseline):
      raise TypeException('textBaseline', value, QCanvasPainter.TextBaseline)
    #  writes the data member QCanvasPainter::TextBaseline
    #      QCState::textBaseline
    self.uglySide.call('ritual_set_7QCState12textBaseline', value.value)

  @textDirection.SET
  def _setTextDirection(self, value: QCanvasPainter.TextDirection) -> None:
    """
    Writes Qt's data member 'QCanvasPainter::TextDirection
    QCState::textDirection'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QCanvasPainter.TextDirection):
      raise TypeException(
          'textDirection', value, QCanvasPainter.TextDirection)
    #  writes the data member QCanvasPainter::TextDirection
    #      QCState::textDirection
    self.uglySide.call('ritual_set_7QCState13textDirection', value.value)

  @fillRule.SET
  def _setFillRule(self, value: QCanvasPainter.FillRule) -> None:
    """
    Writes Qt's data member 'QCanvasPainter::FillRule QCState::fillRule'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QCanvasPainter.FillRule):
      raise TypeException('fillRule', value, QCanvasPainter.FillRule)
    #  writes the data member QCanvasPainter::FillRule QCState::fillRule
    self.uglySide.call('ritual_set_7QCState8fillRule', value.value)

  @blendEnable.SET
  def _setBlendEnable(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QCState::blendEnable'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('blendEnable', value, bool)
    #  writes the data member bool QCState::blendEnable
    self.uglySide.call('ritual_set_7QCState11blendEnable', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QCState:
    """
    Gives a new QCState made by Qt's copy constructor: a C++ QCState of its
    own, which Python owns, holding what this one holds.
    """
    return QCState(self)

  def __deepcopy__(self, memo: dict) -> QCState:
    """As '__copy__': C++ copies a QCState whole."""
    return QCState(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QCState::QCState()', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcstate.html#QCState
    """
    #  QCState::QCState()
    self._noteCreation(QCState, lambda: Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZN7QCStateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QCState) -> None:
    """
    Notes what was given, for Qt's 'QCState::QCState(const QCState &other)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcstate.html#QCState

    Parameters
    ----------

    other : QCState
      Passed on as a value: Qt reads the C++ QCState, which stays Python's
      own.
    """
    #  QCState::QCState(const QCState &other)
    self._noteCreation(QCState, lambda: Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZN7QCStateC1ERKS_', self._valueOf(other),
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


#  Qt's 'QList<QCState>': the list of QCState, which 'QList[QCState]' gives.
#  It is made here, so that there is one as soon as there can be a QCState.
QList.createSpecialization(
    QCState, 'value',
    make='ritual_list_make_QCState',
    add='ritual_list_add_QCState',
    size='ritual_list_size_QCState',
    at='ritual_list_at_QCState',
    drop='ritual_list_drop_QCState',
)
