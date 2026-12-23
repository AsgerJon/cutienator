"""
The 'cutienator.QtDataVisualization' package provides the cute classes
of the part of Qt named QtDataVisualization, under the name PySide6 has
for it.

  from cutienator.QtDataVisualization import QBarDataItem

A class is brought in the first time it is asked for, with the files it
needs and no others. So bringing in the package costs nothing, and a
program pays for the classes it uses.

'qDefaultSurfaceFormat', a function of Qt that belongs to no class, is
written by hand on 2026-12-22, in a file of its own, and brought in as a
class is. So are named here, by hand on the same day, Qt's 'QBarDataRow',
'QBarDataArray', 'QSurfaceDataRow' and 'QSurfaceDataArray', lists the files
of QBarDataItem and QSurfaceDataItem complete.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import importlib
from typing import TYPE_CHECKING

__all__ = (
    'QBarDataItem',
    'QAbstract3DAxis',
    'QCategory3DAxis',
    'QValue3DAxisFormatter',
    'QValue3DAxis',
    'Q3DTheme',
    'QLogValue3DAxisFormatter',
    'Q3DObject',
    'QCustom3DItem',
    'QScatterDataItem',
    'QSurfaceDataItem',
    'Q3DCamera',
    'Q3DLight',
    'QCustom3DLabel',
    'QCustom3DVolume',
    'Q3DScene',
    'QAbstract3DInputHandler',
    'Q3DInputHandler',
    'QTouch3DInputHandler',
    'QAbstract3DSeries',
    'QAbstract3DGraph',
    'QAbstractDataProxy',
    'QBar3DSeries',
    'QBarDataProxy',
    'QScatter3DSeries',
    'QScatterDataProxy',
    'QSurface3DSeries',
    'QSurfaceDataProxy',
    'Q3DBars',
    'Q3DScatter',
    'Q3DSurface',
    'QHeightMapSurfaceDataProxy',
    'QItemModelBarDataProxy',
    'QItemModelScatterDataProxy',
    'QItemModelSurfaceDataProxy',
    'QScatterDataArray',
    'QBarDataRow',
    'QBarDataArray',
    'QSurfaceDataRow',
    'QSurfaceDataArray',
    'qDefaultSurfaceFormat',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ._q_bar_data_item import QBarDataItem
  from ._q_abstract3_d_axis import QAbstract3DAxis
  from ._q_category3_d_axis import QCategory3DAxis
  from ._q_value3_d_axis_formatter import QValue3DAxisFormatter
  from ._q_value3_d_axis import QValue3DAxis
  from ._q3_d_theme import Q3DTheme
  from ._q_log_value3_d_axis_formatter import QLogValue3DAxisFormatter
  from ._q3_d_object import Q3DObject
  from ._q_custom3_d_item import QCustom3DItem
  from ._q_scatter_data_item import QScatterDataItem
  from ._q_surface_data_item import QSurfaceDataItem
  from ._q3_d_camera import Q3DCamera
  from ._q3_d_light import Q3DLight
  from ._q_custom3_d_label import QCustom3DLabel
  from ._q_custom3_d_volume import QCustom3DVolume
  from ._q3_d_scene import Q3DScene
  from ._q_abstract3_d_input_handler import QAbstract3DInputHandler
  from ._q3_d_input_handler import Q3DInputHandler
  from ._q_touch3_d_input_handler import QTouch3DInputHandler
  from ._q_abstract3_d_series import QAbstract3DSeries
  from ._q_abstract3_d_graph import QAbstract3DGraph
  from ._q_abstract_data_proxy import QAbstractDataProxy
  from ._q_bar3_d_series import QBar3DSeries
  from ._q_bar_data_proxy import QBarDataProxy
  from ._q_scatter3_d_series import QScatter3DSeries
  from ._q_scatter_data_proxy import QScatterDataProxy
  from ._q_surface3_d_series import QSurface3DSeries
  from ._q_surface_data_proxy import QSurfaceDataProxy
  from ._q3_d_bars import Q3DBars
  from ._q3_d_scatter import Q3DScatter
  from ._q3_d_surface import Q3DSurface
  from ._q_height_map_surface_data_proxy import QHeightMapSurfaceDataProxy
  from ._q_item_model_bar_data_proxy import QItemModelBarDataProxy
  from ._q_item_model_scatter_data_proxy import QItemModelScatterDataProxy
  from ._q_item_model_surface_data_proxy import QItemModelSurfaceDataProxy
  from ._q_scatter_data_item import QScatterDataArray
  from ._q_bar_data_item import QBarDataRow
  from ._q_bar_data_item import QBarDataArray
  from ._q_surface_data_item import QSurfaceDataRow
  from ._q_surface_data_item import QSurfaceDataArray
  from ._q_default_surface_format import qDefaultSurfaceFormat
else:
  #  The namespace of Qt this package stands for, as Qt writes it; '' for a
  #  part of Qt that has no namespace of its own name.
  __qt_space__ = ''
  #  Where each class is: the file that is brought in the first time the
  #  class is asked for.
  __class_files__ = {
      'QBarDataItem': '_q_bar_data_item',
      'QAbstract3DAxis': '_q_abstract3_d_axis',
      'QCategory3DAxis': '_q_category3_d_axis',
      'QValue3DAxisFormatter': '_q_value3_d_axis_formatter',
      'QValue3DAxis': '_q_value3_d_axis',
      'Q3DTheme': '_q3_d_theme',
      'QLogValue3DAxisFormatter': '_q_log_value3_d_axis_formatter',
      'Q3DObject': '_q3_d_object',
      'QCustom3DItem': '_q_custom3_d_item',
      'QScatterDataItem': '_q_scatter_data_item',
      'QSurfaceDataItem': '_q_surface_data_item',
      'Q3DCamera': '_q3_d_camera',
      'Q3DLight': '_q3_d_light',
      'QCustom3DLabel': '_q_custom3_d_label',
      'QCustom3DVolume': '_q_custom3_d_volume',
      'Q3DScene': '_q3_d_scene',
      'QAbstract3DInputHandler': '_q_abstract3_d_input_handler',
      'Q3DInputHandler': '_q3_d_input_handler',
      'QTouch3DInputHandler': '_q_touch3_d_input_handler',
      'QAbstract3DSeries': '_q_abstract3_d_series',
      'QAbstract3DGraph': '_q_abstract3_d_graph',
      'QAbstractDataProxy': '_q_abstract_data_proxy',
      'QBar3DSeries': '_q_bar3_d_series',
      'QBarDataProxy': '_q_bar_data_proxy',
      'QScatter3DSeries': '_q_scatter3_d_series',
      'QScatterDataProxy': '_q_scatter_data_proxy',
      'QSurface3DSeries': '_q_surface3_d_series',
      'QSurfaceDataProxy': '_q_surface_data_proxy',
      'Q3DBars': '_q3_d_bars',
      'Q3DScatter': '_q3_d_scatter',
      'Q3DSurface': '_q3_d_surface',
      'QHeightMapSurfaceDataProxy': '_q_height_map_surface_data_proxy',
      'QItemModelBarDataProxy': '_q_item_model_bar_data_proxy',
      'QItemModelScatterDataProxy': '_q_item_model_scatter_data_proxy',
      'QItemModelSurfaceDataProxy': '_q_item_model_surface_data_proxy',
      'QScatterDataArray': '_q_scatter_data_item',
      'QBarDataRow': '_q_bar_data_item',
      'QBarDataArray': '_q_bar_data_item',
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
  __space_packages__ = ()
  #  The same namespace in the other parts of Qt that write in it: a name
  #  this package does not hold is asked of theirs.
  __also_in__ = ()
  #  The name each class of the package goes by where it is not the name of
  #  its class statement, by its file and its qualified name, as a 'WAIT'
  #  names it; see 'MetaCute.getLateName'.
  __late_names__ = {
      ('_q3_d_scene', 'Q3DScene'): 'QtDataVisualization:Q3DScene',
      ('_q_abstract3_d_axis',
       'QAbstract3DAxis'):
          'QtDataVisualization:QAbstract3DAxis',
      ('_q_abstract3_d_series',
       'QAbstract3DSeries'):
          'QtDataVisualization:QAbstract3DSeries',
      ('_q_abstract_data_proxy',
       'QAbstractDataProxy'):
          'QtDataVisualization:QAbstractDataProxy',
      ('_q_bar3_d_series',
       'QBar3DSeries'):
          'QtDataVisualization:QBar3DSeries',
      ('_q_bar_data_item',
       'QBarDataItem'):
          'QtDataVisualization:QBarDataItem',
      ('_q_bar_data_proxy',
       'QBarDataProxy'):
          'QtDataVisualization:QBarDataProxy',
      ('_q_category3_d_axis',
       'QCategory3DAxis'):
          'QtDataVisualization:QCategory3DAxis',
      ('_q_custom3_d_item',
       'QCustom3DItem'):
          'QtDataVisualization:QCustom3DItem',
      ('_q_custom3_d_label',
       'QCustom3DLabel'):
          'QtDataVisualization:QCustom3DLabel',
      ('_q_custom3_d_volume',
       'QCustom3DVolume'):
          'QtDataVisualization:QCustom3DVolume',
      ('_q_height_map_surface_data_proxy',
       'QHeightMapSurfaceDataProxy'):
          'QtDataVisualization:QHeightMapSurfaceDataProxy',
      ('_q_item_model_bar_data_proxy',
       'QItemModelBarDataProxy'):
          'QtDataVisualization:QItemModelBarDataProxy',
      ('_q_item_model_scatter_data_proxy',
       'QItemModelScatterDataProxy'):
          'QtDataVisualization:QItemModelScatterDataProxy',
      ('_q_item_model_surface_data_proxy',
       'QItemModelSurfaceDataProxy'):
          'QtDataVisualization:QItemModelSurfaceDataProxy',
      ('_q_log_value3_d_axis_formatter',
       'QLogValue3DAxisFormatter'):
          'QtDataVisualization:QLogValue3DAxisFormatter',
      ('_q_scatter3_d_series',
       'QScatter3DSeries'):
          'QtDataVisualization:QScatter3DSeries',
      ('_q_scatter_data_item',
       'QScatterDataItem'):
          'QtDataVisualization:QScatterDataItem',
      ('_q_scatter_data_proxy',
       'QScatterDataProxy'):
          'QtDataVisualization:QScatterDataProxy',
      ('_q_surface3_d_series',
       'QSurface3DSeries'):
          'QtDataVisualization:QSurface3DSeries',
      ('_q_surface_data_item',
       'QSurfaceDataItem'):
          'QtDataVisualization:QSurfaceDataItem',
      ('_q_surface_data_proxy',
       'QSurfaceDataProxy'):
          'QtDataVisualization:QSurfaceDataProxy',
      ('_q_value3_d_axis',
       'QValue3DAxis'):
          'QtDataVisualization:QValue3DAxis',
      ('_q_value3_d_axis_formatter',
       'QValue3DAxisFormatter'):
          'QtDataVisualization:QValue3DAxisFormatter',
  }


  def __getattr__(name: str) -> Any:
    """
    Brings in a name of this package the first time it is asked for, as by
    'from cutienator.QtDataVisualization import QBarDataItem'. Python calls
    this for a name the package does not hold yet. A class is brought in with
    its file, which brings in the files that class needs and no others. A
    namespace is a package of its own. A member of an enumerating class is
    taken from that class: C++ has it as a name of the package itself. What
    this gives is kept here for the next time.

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
