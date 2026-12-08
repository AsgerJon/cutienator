"""
The 'cutienator.QtCanvasPainter' package provides the cute classes of
the part of Qt named QtCanvasPainter, under the name PySide6 has for it.

  from cutienator.QtCanvasPainter import QCCachedPath, QCCachedPathFillProperties

A class is brought in the first time it is asked for, with the files it
needs and no others. So bringing in the package costs nothing, and a
program pays for the classes it uses.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import importlib
from typing import TYPE_CHECKING

__all__ = (
    'QCanvasGradientStop',
    'QCanvasBrush',
    'QCanvasImage',
    'QCanvasOffscreenCanvas',
    'QCanvasGradient',
    'QCanvasBoxGradient',
    'QCanvasConicalGradient',
    'QCanvasLinearGradient',
    'QCanvasRadialGradient',
    'QCanvasBoxShadow',
    'QCanvasPainter',
    'QCanvasPath',
    'QCanvasPainterFactory',
    'QCanvasRhiPaintDriver',
    'QCanvasCustomBrush',
    'QCanvasGridPattern',
    'QCanvasImagePattern',
    'QCanvasPainterItem',
    'QCanvasPainterItemRenderer',
    'QCanvasPainterWidget',
    'QCanvasGradientStops',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ._q_canvas_gradient_stop import QCanvasGradientStop
  from ._q_canvas_brush import QCanvasBrush
  from ._q_canvas_image import QCanvasImage
  from ._q_canvas_offscreen_canvas import QCanvasOffscreenCanvas
  from ._q_canvas_gradient import QCanvasGradient
  from ._q_canvas_box_gradient import QCanvasBoxGradient
  from ._q_canvas_conical_gradient import QCanvasConicalGradient
  from ._q_canvas_linear_gradient import QCanvasLinearGradient
  from ._q_canvas_radial_gradient import QCanvasRadialGradient
  from ._q_canvas_box_shadow import QCanvasBoxShadow
  from ._q_canvas_painter import QCanvasPainter
  from ._q_canvas_path import QCanvasPath
  from ._q_canvas_painter_factory import QCanvasPainterFactory
  from ._q_canvas_rhi_paint_driver import QCanvasRhiPaintDriver
  from ._q_canvas_custom_brush import QCanvasCustomBrush
  from ._q_canvas_grid_pattern import QCanvasGridPattern
  from ._q_canvas_image_pattern import QCanvasImagePattern
  from ._q_canvas_painter_item import QCanvasPainterItem
  from ._q_canvas_painter_item_renderer import QCanvasPainterItemRenderer
  from ._q_canvas_painter_widget import QCanvasPainterWidget
  from ._q_canvas_gradient_stop import QCanvasGradientStops
else:
  #  Where each class is: the file that is brought in the first
  #  time the class is asked for.
  __class_files__ = {
      'QCanvasGradientStop': '_q_canvas_gradient_stop',
      'QCanvasBrush': '_q_canvas_brush',
      'QCanvasImage': '_q_canvas_image',
      'QCanvasOffscreenCanvas': '_q_canvas_offscreen_canvas',
      'QCanvasGradient': '_q_canvas_gradient',
      'QCanvasBoxGradient': '_q_canvas_box_gradient',
      'QCanvasConicalGradient': '_q_canvas_conical_gradient',
      'QCanvasLinearGradient': '_q_canvas_linear_gradient',
      'QCanvasRadialGradient': '_q_canvas_radial_gradient',
      'QCanvasBoxShadow': '_q_canvas_box_shadow',
      'QCanvasPainter': '_q_canvas_painter',
      'QCanvasPath': '_q_canvas_path',
      'QCanvasPainterFactory': '_q_canvas_painter_factory',
      'QCanvasRhiPaintDriver': '_q_canvas_rhi_paint_driver',
      'QCanvasCustomBrush': '_q_canvas_custom_brush',
      'QCanvasGridPattern': '_q_canvas_grid_pattern',
      'QCanvasImagePattern': '_q_canvas_image_pattern',
      'QCanvasPainterItem': '_q_canvas_painter_item',
      'QCanvasPainterItemRenderer': '_q_canvas_painter_item_renderer',
      'QCanvasPainterWidget': '_q_canvas_painter_widget',
      'QCanvasGradientStops': '_q_canvas_gradient_stop',
  }
  #  The name each class of the part goes by where it is not the
  #  name of its class statement, by its file and its qualified
  #  name, as a 'WAIT' names it; see 'MetaCute.getLateName'.
  __late_names__ = {
  }


  def __getattr__(name: str) -> Any:
    """
    Brings in a class of this part the first time it is asked for,
    as by 'from cutienator.QtCanvasPainter import QCanvasGradientStops'. Python calls
    this for a name the package does not hold yet. The file of the
    class is brought in, which brings in the files that class needs
    and no others, and the class is kept here for the next time.

    Raises
    ------

    AttributeError
      The part has no class of that name.
    """
    try:
      fileName = __class_files__[name]
    except KeyError:
      infoSpec = """module '%s' has no attribute '%s'"""
      raise AttributeError(infoSpec % (__name__, name)) from None
    module = importlib.import_module('.%s' % fileName, __name__)
    value = getattr(module, name)
    globals()[name] = value
    return value


  def __dir__() -> List[str]:
    """Names every class of the part, brought in or not."""
    return [*__all__]
