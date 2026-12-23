"""
The 'cutienator.QtGraphs' package provides the cute classes of the part
of Qt named QtGraphs, under the name PySide6 has for it.

  from cutienator.QtGraphs import QBarDataItem

A class is brought in the first time it is asked for, with the files it
needs and no others. So bringing in the package costs nothing, and a
program pays for the classes it uses.

'qDefaultSurfaceFormat', a function of Qt that belongs to no class, is
written by hand on 2026-12-22, in a file of its own, and brought in as a
class is.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import importlib
from typing import TYPE_CHECKING

__all__ = (
    'QBarDataItem',
    'QGraphsThemeDirtyBitField',
    'Q3DScene',
    'QAbstract3DAxis',
    'QBarSet',
    'QLegendData',
    'QCategory3DAxis',
    'QPieSlice',
    'QValue3DAxis',
    'QValue3DAxisFormatter',
    'QLogValue3DAxisFormatter',
    'QScatterDataItem',
    'QSurfaceDataItem',
    'QCustom3DItem',
    'QCustom3DLabel',
    'QCustom3DVolume',
    'QGraphsLine',
    'QGraphsTheme',
    'QAbstract3DSeries',
    'QAbstractDataProxy',
    'QBar3DSeries',
    'QBarDataProxy',
    'QScatter3DSeries',
    'QScatterDataProxy',
    'QSurface3DSeries',
    'QSurfaceDataProxy',
    'QHeightMapSurfaceDataProxy',
    'QItemModelBarDataProxy',
    'QItemModelScatterDataProxy',
    'QItemModelSurfaceDataProxy',
    'QSpline3DSeries',
    'QAbstractAxis',
    'QAbstractSeries',
    'QCustomSeries',
    'QCustomSeriesCanvasRenderer',
    'QCustomSeriesData',
    'QXYSeries',
    'QBarCategoryAxis',
    'QDateTimeAxis',
    'QLineSeries',
    'QLogValueAxis',
    'QPieSeries',
    'QValueAxis',
    'QXYModelMapper',
    'QPieModelMapper',
    'QScatterSeries',
    'QAreaSeries',
    'QBarSeries',
    'QGraphsView',
    'QSplineSeries',
    'QBarModelMapper',
    'QBarDataRow',
    'QBarDataArray',
    'QScatterDataArray',
    'QSurfaceDataRow',
    'QSurfaceDataArray',
    'qDefaultSurfaceFormat',
    'QtGraphs3D',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ._q_bar_data_item import QBarDataItem
  from ._q_graphs_theme_dirty_bit_field import QGraphsThemeDirtyBitField
  from ._q3_d_scene import Q3DScene
  from ._q_abstract3_d_axis import QAbstract3DAxis
  from ._q_bar_set import QBarSet
  from ._q_legend_data import QLegendData
  from ._q_category3_d_axis import QCategory3DAxis
  from ._q_pie_slice import QPieSlice
  from ._q_value3_d_axis import QValue3DAxis
  from ._q_value3_d_axis_formatter import QValue3DAxisFormatter
  from ._q_log_value3_d_axis_formatter import QLogValue3DAxisFormatter
  from ._q_scatter_data_item import QScatterDataItem
  from ._q_surface_data_item import QSurfaceDataItem
  from ._q_custom3_d_item import QCustom3DItem
  from ._q_custom3_d_label import QCustom3DLabel
  from ._q_custom3_d_volume import QCustom3DVolume
  from ._q_graphs_line import QGraphsLine
  from ._q_graphs_theme import QGraphsTheme
  from ._q_abstract3_d_series import QAbstract3DSeries
  from ._q_abstract_data_proxy import QAbstractDataProxy
  from ._q_bar3_d_series import QBar3DSeries
  from ._q_bar_data_proxy import QBarDataProxy
  from ._q_scatter3_d_series import QScatter3DSeries
  from ._q_scatter_data_proxy import QScatterDataProxy
  from ._q_surface3_d_series import QSurface3DSeries
  from ._q_surface_data_proxy import QSurfaceDataProxy
  from ._q_height_map_surface_data_proxy import QHeightMapSurfaceDataProxy
  from ._q_item_model_bar_data_proxy import QItemModelBarDataProxy
  from ._q_item_model_scatter_data_proxy import QItemModelScatterDataProxy
  from ._q_item_model_surface_data_proxy import QItemModelSurfaceDataProxy
  from ._q_spline3_d_series import QSpline3DSeries
  from ._q_abstract_axis import QAbstractAxis
  from ._q_abstract_series import QAbstractSeries
  from ._q_custom_series import QCustomSeries
  from ._q_custom_series_canvas_renderer import QCustomSeriesCanvasRenderer
  from ._q_custom_series_data import QCustomSeriesData
  from ._q_x_y_series import QXYSeries
  from ._q_bar_category_axis import QBarCategoryAxis
  from ._q_date_time_axis import QDateTimeAxis
  from ._q_line_series import QLineSeries
  from ._q_log_value_axis import QLogValueAxis
  from ._q_pie_series import QPieSeries
  from ._q_value_axis import QValueAxis
  from ._q_x_y_model_mapper import QXYModelMapper
  from ._q_pie_model_mapper import QPieModelMapper
  from ._q_scatter_series import QScatterSeries
  from ._q_area_series import QAreaSeries
  from ._q_bar_series import QBarSeries
  from ._q_graphs_view import QGraphsView
  from ._q_spline_series import QSplineSeries
  from ._q_bar_model_mapper import QBarModelMapper
  from ._q_bar_data_item import QBarDataRow
  from ._q_bar_data_item import QBarDataArray
  from ._q_scatter_data_item import QScatterDataArray
  from ._q_surface_data_item import QSurfaceDataRow
  from ._q_surface_data_item import QSurfaceDataArray
  from . import QtGraphs3D
  from ._q_default_surface_format import qDefaultSurfaceFormat
else:
  #  The namespace of Qt this package stands for, as Qt writes it; '' for a
  #  part of Qt that has no namespace of its own name.
  __qt_space__ = ''
  #  Where each class is: the file that is brought in the first time the
  #  class is asked for.
  __class_files__ = {
      'QBarDataItem': '_q_bar_data_item',
      'QGraphsThemeDirtyBitField': '_q_graphs_theme_dirty_bit_field',
      'Q3DScene': '_q3_d_scene',
      'QAbstract3DAxis': '_q_abstract3_d_axis',
      'QBarSet': '_q_bar_set',
      'QLegendData': '_q_legend_data',
      'QCategory3DAxis': '_q_category3_d_axis',
      'QPieSlice': '_q_pie_slice',
      'QValue3DAxis': '_q_value3_d_axis',
      'QValue3DAxisFormatter': '_q_value3_d_axis_formatter',
      'QLogValue3DAxisFormatter': '_q_log_value3_d_axis_formatter',
      'QScatterDataItem': '_q_scatter_data_item',
      'QSurfaceDataItem': '_q_surface_data_item',
      'QCustom3DItem': '_q_custom3_d_item',
      'QCustom3DLabel': '_q_custom3_d_label',
      'QCustom3DVolume': '_q_custom3_d_volume',
      'QGraphsLine': '_q_graphs_line',
      'QGraphsTheme': '_q_graphs_theme',
      'QAbstract3DSeries': '_q_abstract3_d_series',
      'QAbstractDataProxy': '_q_abstract_data_proxy',
      'QBar3DSeries': '_q_bar3_d_series',
      'QBarDataProxy': '_q_bar_data_proxy',
      'QScatter3DSeries': '_q_scatter3_d_series',
      'QScatterDataProxy': '_q_scatter_data_proxy',
      'QSurface3DSeries': '_q_surface3_d_series',
      'QSurfaceDataProxy': '_q_surface_data_proxy',
      'QHeightMapSurfaceDataProxy': '_q_height_map_surface_data_proxy',
      'QItemModelBarDataProxy': '_q_item_model_bar_data_proxy',
      'QItemModelScatterDataProxy': '_q_item_model_scatter_data_proxy',
      'QItemModelSurfaceDataProxy': '_q_item_model_surface_data_proxy',
      'QSpline3DSeries': '_q_spline3_d_series',
      'QAbstractAxis': '_q_abstract_axis',
      'QAbstractSeries': '_q_abstract_series',
      'QCustomSeries': '_q_custom_series',
      'QCustomSeriesCanvasRenderer': '_q_custom_series_canvas_renderer',
      'QCustomSeriesData': '_q_custom_series_data',
      'QXYSeries': '_q_x_y_series',
      'QBarCategoryAxis': '_q_bar_category_axis',
      'QDateTimeAxis': '_q_date_time_axis',
      'QLineSeries': '_q_line_series',
      'QLogValueAxis': '_q_log_value_axis',
      'QPieSeries': '_q_pie_series',
      'QValueAxis': '_q_value_axis',
      'QXYModelMapper': '_q_x_y_model_mapper',
      'QPieModelMapper': '_q_pie_model_mapper',
      'QScatterSeries': '_q_scatter_series',
      'QAreaSeries': '_q_area_series',
      'QBarSeries': '_q_bar_series',
      'QGraphsView': '_q_graphs_view',
      'QSplineSeries': '_q_spline_series',
      'QBarModelMapper': '_q_bar_model_mapper',
      'QBarDataRow': '_q_bar_data_item',
      'QBarDataArray': '_q_bar_data_item',
      'QScatterDataArray': '_q_scatter_data_item',
      'QSurfaceDataRow': '_q_surface_data_item',
      'QSurfaceDataArray': '_q_surface_data_item',
      'qDefaultSurfaceFormat': '_q_default_surface_format',
  }
  #  Where each enumerating class is, the same way, and each name Qt has for
  #  the combinations of one.
  __enumerating_files__ = {}
  #  The enumerating class of each member that C++ has as a name of this
  #  package itself, as 'Qt::AlignLeft' is the 'AlignLeft' of
  #  'Qt::AlignmentFlag'.
  __member_classes__ = {}
  #  The namespaces right inside this package, each a package of its own.
  __space_packages__ = (
      'QtGraphs3D',
  )
  #  The same namespace in the other parts of Qt that write in it: a name
  #  this package does not hold is asked of theirs.
  __also_in__ = ()
  #  The name each class of the package goes by where it is not the name of
  #  its class statement, by its file and its qualified name, as a 'WAIT'
  #  names it; see 'MetaCute.getLateName'.
  __late_names__ = {
      ('_q3_d_scene', 'Q3DScene'): 'QtGraphs:Q3DScene',
      ('_q_abstract3_d_axis', 'QAbstract3DAxis'): 'QtGraphs:QAbstract3DAxis',
      ('_q_abstract3_d_series',
       'QAbstract3DSeries'):
          'QtGraphs:QAbstract3DSeries',
      ('_q_abstract_axis', 'QAbstractAxis'): 'QtGraphs:QAbstractAxis',
      ('_q_abstract_data_proxy',
       'QAbstractDataProxy'):
          'QtGraphs:QAbstractDataProxy',
      ('_q_abstract_series', 'QAbstractSeries'): 'QtGraphs:QAbstractSeries',
      ('_q_area_series', 'QAreaSeries'): 'QtGraphs:QAreaSeries',
      ('_q_bar3_d_series', 'QBar3DSeries'): 'QtGraphs:QBar3DSeries',
      ('_q_bar_category_axis',
       'QBarCategoryAxis'):
          'QtGraphs:QBarCategoryAxis',
      ('_q_bar_data_item', 'QBarDataItem'): 'QtGraphs:QBarDataItem',
      ('_q_bar_data_proxy', 'QBarDataProxy'): 'QtGraphs:QBarDataProxy',
      ('_q_bar_model_mapper', 'QBarModelMapper'): 'QtGraphs:QBarModelMapper',
      ('_q_bar_series', 'QBarSeries'): 'QtGraphs:QBarSeries',
      ('_q_bar_set', 'QBarSet'): 'QtGraphs:QBarSet',
      ('_q_category3_d_axis', 'QCategory3DAxis'): 'QtGraphs:QCategory3DAxis',
      ('_q_custom3_d_item', 'QCustom3DItem'): 'QtGraphs:QCustom3DItem',
      ('_q_custom3_d_label', 'QCustom3DLabel'): 'QtGraphs:QCustom3DLabel',
      ('_q_custom3_d_volume', 'QCustom3DVolume'): 'QtGraphs:QCustom3DVolume',
      ('_q_date_time_axis', 'QDateTimeAxis'): 'QtGraphs:QDateTimeAxis',
      ('_q_height_map_surface_data_proxy',
       'QHeightMapSurfaceDataProxy'):
          'QtGraphs:QHeightMapSurfaceDataProxy',
      ('_q_item_model_bar_data_proxy',
       'QItemModelBarDataProxy'):
          'QtGraphs:QItemModelBarDataProxy',
      ('_q_item_model_scatter_data_proxy',
       'QItemModelScatterDataProxy'):
          'QtGraphs:QItemModelScatterDataProxy',
      ('_q_item_model_surface_data_proxy',
       'QItemModelSurfaceDataProxy'):
          'QtGraphs:QItemModelSurfaceDataProxy',
      ('_q_line_series', 'QLineSeries'): 'QtGraphs:QLineSeries',
      ('_q_log_value3_d_axis_formatter',
       'QLogValue3DAxisFormatter'):
          'QtGraphs:QLogValue3DAxisFormatter',
      ('_q_log_value_axis', 'QLogValueAxis'): 'QtGraphs:QLogValueAxis',
      ('_q_pie_model_mapper', 'QPieModelMapper'): 'QtGraphs:QPieModelMapper',
      ('_q_pie_series', 'QPieSeries'): 'QtGraphs:QPieSeries',
      ('_q_pie_slice', 'QPieSlice'): 'QtGraphs:QPieSlice',
      ('_q_scatter3_d_series',
       'QScatter3DSeries'):
          'QtGraphs:QScatter3DSeries',
      ('_q_scatter_data_item',
       'QScatterDataItem'):
          'QtGraphs:QScatterDataItem',
      ('_q_scatter_data_proxy',
       'QScatterDataProxy'):
          'QtGraphs:QScatterDataProxy',
      ('_q_scatter_series', 'QScatterSeries'): 'QtGraphs:QScatterSeries',
      ('_q_spline_series', 'QSplineSeries'): 'QtGraphs:QSplineSeries',
      ('_q_surface3_d_series',
       'QSurface3DSeries'):
          'QtGraphs:QSurface3DSeries',
      ('_q_surface_data_item',
       'QSurfaceDataItem'):
          'QtGraphs:QSurfaceDataItem',
      ('_q_surface_data_proxy',
       'QSurfaceDataProxy'):
          'QtGraphs:QSurfaceDataProxy',
      ('_q_value3_d_axis', 'QValue3DAxis'): 'QtGraphs:QValue3DAxis',
      ('_q_value3_d_axis_formatter',
       'QValue3DAxisFormatter'):
          'QtGraphs:QValue3DAxisFormatter',
      ('_q_value_axis', 'QValueAxis'): 'QtGraphs:QValueAxis',
      ('_q_x_y_model_mapper', 'QXYModelMapper'): 'QtGraphs:QXYModelMapper',
      ('_q_x_y_series', 'QXYSeries'): 'QtGraphs:QXYSeries',
  }


  def __getattr__(name: str) -> Any:
    """
    Brings in a name of this package the first time it is asked for, as by
    'from cutienator.QtGraphs import QBarDataItem'. Python calls this for a
    name the package does not hold yet. A class is brought in with its file,
    which brings in the files that class needs and no others. A namespace is
    a package of its own. A member of an enumerating class is taken from that
    class: C++ has it as a name of the package itself. What this gives is
    kept here for the next time.

    Raises
    ------

    AttributeError
      The package has nothing of that name.
    """
    if name in __space_packages__:
      value = importlib.import_module('.%s' % name, __name__)
    elif name in __class_files__:
      fileName = __class_files__[name]
      module = importlib.import_module('.%s' % fileName, __name__)
      value = getattr(module, name)
    elif name in __enumerating_files__:
      fileName = __enumerating_files__[name]
      module = importlib.import_module('.%s' % fileName, __name__)
      value = getattr(module, name)
    elif name in __member_classes__:
      value = getattr(__getattr__(__member_classes__[name]), name)
    else:
      #  The same namespace in another part may hold it.
      for other in __also_in__:
        space = importlib.import_module(other, __name__)
        if name in space.__dir__():
          value = getattr(space, name)
          break
      else:
        infoSpec = """module '%s' has no attribute '%s'"""
        raise AttributeError(infoSpec % (__name__, name)) from None
    globals()[name] = value
    return value


  def __dir__() -> List[str]:
    """Names everything of the package, brought in or not."""
    return [*__all__]
