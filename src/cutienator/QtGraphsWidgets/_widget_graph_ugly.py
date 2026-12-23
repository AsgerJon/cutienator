"""
WidgetGraphUgly is the Ugly of a graph of QtGraphsWidgets: it asks nothing of
one that is shown in no widget.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-23, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. No class of Qt.
from __future__ import annotations

import re
from typing import TYPE_CHECKING

from ..occult import Ugly

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict


class WidgetGraphUgly(Ugly):
  """
  Stands for one Q3DBarsWidgetItem, Q3DScatterWidgetItem or
  Q3DSurfaceWidgetItem.

  Qt makes the graph itself, which every function of the item reads or
  writes, as 'setWidget' is given the QQuickWidget it is shown in. Before,
  and once that widget is gone or shows something else, there is none, and
  each of these functions ended the program. Here each raises 'RuntimeError'
  before anything reaches C++; the signals, 'widget' and 'setWidget' go on.

    bars = Q3DBarsWidgetItem()
    bars.setWidget(view)
    bars.addSeries(series)

  A cute class says in '__ugly_class__' that its objects are stood for by
  one of these; see 'CuteMixin._createUgly'. Written by hand on 2026-12-23
  (the ledger's P247).
  """

  #  Class Variables
  #  How the name of a ritual has the function of one of the classes, and how
  #  long its name is, which stands before it.
  __graph_words__ = re.compile(
      r'ritual_(?:own_)?ZNK?\d+Q3D[A-Z][a-z]+WidgetItem(\d+)(\w+)')
  #  The functions that ask nothing of the graph, beside the signals, which
  #  end with 'Changed' but for these seven.
  __always_there__ = (
      'metaObject', 'tr', 'widget', 'setWidget', 'event', 'eventFilter',
      'tapped', 'doubleTapped', 'longPressed', 'dragged', 'wheel', 'pinch',
      'mouseMove')
  #  The function each ritual run so far needs the graph for, by the name of
  #  the ritual, and '' where it needs none.
  __graph_uses__ = dict()  # type: Dict[str, str]

  @classmethod
  def _useOf(cls, ritualName: str) -> str:
    """Finds what the ritual needs the graph for, and notes it."""
    found, use = cls.__graph_words__.match(ritualName), ''
    if found is not None:
      use = found.group(2)[:int(found.group(1))]
      if use in cls.__always_there__ or use.endswith('Changed'):
        use = ''
    cls.__graph_uses__[ritualName] = use
    return use

  def call(self, ritualName: str, *args: Any) -> Any:
    """
    Runs one ritual on the item, as 'Ugly.call'.

    Raises
    ------

    RuntimeError
      The item has no graph, and the function needs it. Or as 'Ugly.call'
      raises it.
    """
    use = WidgetGraphUgly.__graph_uses__.get(ritualName, None)
    if use is None:
      use = WidgetGraphUgly._useOf(ritualName)
    if use and not Ugly.call(self, 'ritual_cute_widget_graph_is_there'):
      infoSpec = """'%s' needs the graph, which is there from 'setWidget'
      on, and for as long as that QQuickWidget lives and shows it."""
      raise RuntimeError(' '.join((infoSpec % use).split()))
    return Ugly.call(self, ritualName, *args)
