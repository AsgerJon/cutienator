"""
The 'cutienator.QtCharts' package provides the cute classes of the part
of Qt named QtCharts, under the name PySide6 has for it.

  from cutienator.QtCharts import QBarSet, QBoxSet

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
    'QBarSet',
    'QBoxSet',
    'QCandlestickSet',
    'QPieSlice',
    'QAbstractAxis',
    'QChart',
    'QAbstractSeries',
    'QLegend',
    'QBarCategoryAxis',
    'QBoxPlotSeries',
    'QCandlestickSeries',
    'QChartView',
    'QColorAxis',
    'QDateTimeAxis',
    'QLegendMarker',
    'QLogValueAxis',
    'QPieSeries',
    'QPolarChart',
    'QValueAxis',
    'QXYSeries',
    'QAbstractBarSeries',
    'QBoxPlotLegendMarker',
    'QBoxPlotModelMapper',
    'QCandlestickLegendMarker',
    'QCandlestickModelMapper',
    'QCategoryAxis',
    'QLineSeries',
    'QPieLegendMarker',
    'QPieModelMapper',
    'QScatterSeries',
    'QXYLegendMarker',
    'QXYModelMapper',
    'QAreaSeries',
    'QBarLegendMarker',
    'QBarModelMapper',
    'QBarSeries',
    'QHBoxPlotModelMapper',
    'QHCandlestickModelMapper',
    'QHPieModelMapper',
    'QHXYModelMapper',
    'QHorizontalBarSeries',
    'QHorizontalPercentBarSeries',
    'QHorizontalStackedBarSeries',
    'QPercentBarSeries',
    'QSplineSeries',
    'QStackedBarSeries',
    'QVBoxPlotModelMapper',
    'QVCandlestickModelMapper',
    'QVPieModelMapper',
    'QVXYModelMapper',
    'QAreaLegendMarker',
    'QHBarModelMapper',
    'QVBarModelMapper',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ._q_bar_set import QBarSet
  from ._q_box_set import QBoxSet
  from ._q_candlestick_set import QCandlestickSet
  from ._q_pie_slice import QPieSlice
  from ._q_abstract_axis import QAbstractAxis
  from ._q_chart import QChart
  from ._q_abstract_series import QAbstractSeries
  from ._q_legend import QLegend
  from ._q_bar_category_axis import QBarCategoryAxis
  from ._q_box_plot_series import QBoxPlotSeries
  from ._q_candlestick_series import QCandlestickSeries
  from ._q_chart_view import QChartView
  from ._q_color_axis import QColorAxis
  from ._q_date_time_axis import QDateTimeAxis
  from ._q_legend_marker import QLegendMarker
  from ._q_log_value_axis import QLogValueAxis
  from ._q_pie_series import QPieSeries
  from ._q_polar_chart import QPolarChart
  from ._q_value_axis import QValueAxis
  from ._q_x_y_series import QXYSeries
  from ._q_abstract_bar_series import QAbstractBarSeries
  from ._q_box_plot_legend_marker import QBoxPlotLegendMarker
  from ._q_box_plot_model_mapper import QBoxPlotModelMapper
  from ._q_candlestick_legend_marker import QCandlestickLegendMarker
  from ._q_candlestick_model_mapper import QCandlestickModelMapper
  from ._q_category_axis import QCategoryAxis
  from ._q_line_series import QLineSeries
  from ._q_pie_legend_marker import QPieLegendMarker
  from ._q_pie_model_mapper import QPieModelMapper
  from ._q_scatter_series import QScatterSeries
  from ._q_x_y_legend_marker import QXYLegendMarker
  from ._q_x_y_model_mapper import QXYModelMapper
  from ._q_area_series import QAreaSeries
  from ._q_bar_legend_marker import QBarLegendMarker
  from ._q_bar_model_mapper import QBarModelMapper
  from ._q_bar_series import QBarSeries
  from ._q_h_box_plot_model_mapper import QHBoxPlotModelMapper
  from ._q_h_candlestick_model_mapper import QHCandlestickModelMapper
  from ._q_h_pie_model_mapper import QHPieModelMapper
  from ._q_h_x_y_model_mapper import QHXYModelMapper
  from ._q_horizontal_bar_series import QHorizontalBarSeries
  from ._q_horizontal_percent_bar_series import QHorizontalPercentBarSeries
  from ._q_horizontal_stacked_bar_series import QHorizontalStackedBarSeries
  from ._q_percent_bar_series import QPercentBarSeries
  from ._q_spline_series import QSplineSeries
  from ._q_stacked_bar_series import QStackedBarSeries
  from ._q_v_box_plot_model_mapper import QVBoxPlotModelMapper
  from ._q_v_candlestick_model_mapper import QVCandlestickModelMapper
  from ._q_v_pie_model_mapper import QVPieModelMapper
  from ._q_v_x_y_model_mapper import QVXYModelMapper
  from ._q_area_legend_marker import QAreaLegendMarker
  from ._q_h_bar_model_mapper import QHBarModelMapper
  from ._q_v_bar_model_mapper import QVBarModelMapper
else:
  #  The namespace of Qt this package stands for, as Qt writes it; '' for a
  #  part of Qt that has no namespace of its own name.
  __qt_space__ = ''
  #  Where each class is: the file that is brought in the first time the
  #  class is asked for.
  __class_files__ = {
      'QBarSet': '_q_bar_set',
      'QBoxSet': '_q_box_set',
      'QCandlestickSet': '_q_candlestick_set',
      'QPieSlice': '_q_pie_slice',
      'QAbstractAxis': '_q_abstract_axis',
      'QChart': '_q_chart',
      'QAbstractSeries': '_q_abstract_series',
      'QLegend': '_q_legend',
      'QBarCategoryAxis': '_q_bar_category_axis',
      'QBoxPlotSeries': '_q_box_plot_series',
      'QCandlestickSeries': '_q_candlestick_series',
      'QChartView': '_q_chart_view',
      'QColorAxis': '_q_color_axis',
      'QDateTimeAxis': '_q_date_time_axis',
      'QLegendMarker': '_q_legend_marker',
      'QLogValueAxis': '_q_log_value_axis',
      'QPieSeries': '_q_pie_series',
      'QPolarChart': '_q_polar_chart',
      'QValueAxis': '_q_value_axis',
      'QXYSeries': '_q_x_y_series',
      'QAbstractBarSeries': '_q_abstract_bar_series',
      'QBoxPlotLegendMarker': '_q_box_plot_legend_marker',
      'QBoxPlotModelMapper': '_q_box_plot_model_mapper',
      'QCandlestickLegendMarker': '_q_candlestick_legend_marker',
      'QCandlestickModelMapper': '_q_candlestick_model_mapper',
      'QCategoryAxis': '_q_category_axis',
      'QLineSeries': '_q_line_series',
      'QPieLegendMarker': '_q_pie_legend_marker',
      'QPieModelMapper': '_q_pie_model_mapper',
      'QScatterSeries': '_q_scatter_series',
      'QXYLegendMarker': '_q_x_y_legend_marker',
      'QXYModelMapper': '_q_x_y_model_mapper',
      'QAreaSeries': '_q_area_series',
      'QBarLegendMarker': '_q_bar_legend_marker',
      'QBarModelMapper': '_q_bar_model_mapper',
      'QBarSeries': '_q_bar_series',
      'QHBoxPlotModelMapper': '_q_h_box_plot_model_mapper',
      'QHCandlestickModelMapper': '_q_h_candlestick_model_mapper',
      'QHPieModelMapper': '_q_h_pie_model_mapper',
      'QHXYModelMapper': '_q_h_x_y_model_mapper',
      'QHorizontalBarSeries': '_q_horizontal_bar_series',
      'QHorizontalPercentBarSeries': '_q_horizontal_percent_bar_series',
      'QHorizontalStackedBarSeries': '_q_horizontal_stacked_bar_series',
      'QPercentBarSeries': '_q_percent_bar_series',
      'QSplineSeries': '_q_spline_series',
      'QStackedBarSeries': '_q_stacked_bar_series',
      'QVBoxPlotModelMapper': '_q_v_box_plot_model_mapper',
      'QVCandlestickModelMapper': '_q_v_candlestick_model_mapper',
      'QVPieModelMapper': '_q_v_pie_model_mapper',
      'QVXYModelMapper': '_q_v_x_y_model_mapper',
      'QAreaLegendMarker': '_q_area_legend_marker',
      'QHBarModelMapper': '_q_h_bar_model_mapper',
      'QVBarModelMapper': '_q_v_bar_model_mapper',
  }
  #  Where each enumerating class is, the same way, and each name Qt has for
  #  the combinations of one.
  __enumerating_files__ = {}
  #  The enumerating class of each member that C++ has as a name of this
  #  package itself, as 'Qt::AlignLeft' is the 'AlignLeft' of
  #  'Qt::AlignmentFlag'.
  __member_classes__ = {}
  #  The namespaces right inside this package, each a package of its own.
  __space_packages__ = ()
  #  The same namespace in the other parts of Qt that write in it: a name
  #  this package does not hold is asked of theirs.
  __also_in__ = ()
  #  The name each class of the package goes by where it is not the name of
  #  its class statement, by its file and its qualified name, as a 'WAIT'
  #  names it; see 'MetaCute.getLateName'.
  __late_names__ = {
      ('_q_abstract_axis', 'QAbstractAxis'): 'QtCharts:QAbstractAxis',
      ('_q_abstract_series', 'QAbstractSeries'): 'QtCharts:QAbstractSeries',
      ('_q_area_series', 'QAreaSeries'): 'QtCharts:QAreaSeries',
      ('_q_bar_category_axis',
       'QBarCategoryAxis'):
          'QtCharts:QBarCategoryAxis',
      ('_q_bar_model_mapper', 'QBarModelMapper'): 'QtCharts:QBarModelMapper',
      ('_q_bar_series', 'QBarSeries'): 'QtCharts:QBarSeries',
      ('_q_bar_set', 'QBarSet'): 'QtCharts:QBarSet',
      ('_q_date_time_axis', 'QDateTimeAxis'): 'QtCharts:QDateTimeAxis',
      ('_q_line_series', 'QLineSeries'): 'QtCharts:QLineSeries',
      ('_q_log_value_axis', 'QLogValueAxis'): 'QtCharts:QLogValueAxis',
      ('_q_pie_model_mapper', 'QPieModelMapper'): 'QtCharts:QPieModelMapper',
      ('_q_pie_series', 'QPieSeries'): 'QtCharts:QPieSeries',
      ('_q_pie_slice', 'QPieSlice'): 'QtCharts:QPieSlice',
      ('_q_scatter_series', 'QScatterSeries'): 'QtCharts:QScatterSeries',
      ('_q_spline_series', 'QSplineSeries'): 'QtCharts:QSplineSeries',
      ('_q_value_axis', 'QValueAxis'): 'QtCharts:QValueAxis',
      ('_q_x_y_model_mapper', 'QXYModelMapper'): 'QtCharts:QXYModelMapper',
      ('_q_x_y_series', 'QXYSeries'): 'QtCharts:QXYSeries',
  }


  def __getattr__(name: str) -> Any:
    """
    Brings in a name of this package the first time it is asked for, as by
    'from cutienator.QtCharts import QBarSet'. Python calls this for a name
    the package does not hold yet. A class is brought in with its file, which
    brings in the files that class needs and no others. A namespace is a
    package of its own. A member of an enumerating class is taken from that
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
