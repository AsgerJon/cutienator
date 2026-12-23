"""
ShapeUgly is the Ugly of a ready made shape of Qt3DExtras: it asks nothing of
one whose parts were taken from it.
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


class ShapeUgly(Ugly):
  """
  Stands for one mesh of Qt3DExtras, as QConeMesh, or for one of its
  geometry views, as QConeGeometryView.

  A QConeMesh asks its view for all it says, and that a QConeGeometry, and
  Qt takes them for these two without a look. A program may give the mesh
  another view, or none, and the view another geometry, or remove either:
  the next 'rings()' then ended the program. Here it raises 'RuntimeError'
  before anything reaches C++. What the classes have from others, and their
  signals, goes on.

    mesh = QConeMesh()
    mesh.setView(None)
    mesh.rings()  # RuntimeError

  A cute class says in '__ugly_class__' that its objects are stood for by
  one of these; see 'CuteMixin._createUgly'. Written by hand on 2026-12-23
  (the ledger's P247).
  """

  #  Class Variables
  #  How the name of a ritual has the function of one of the classes, and how
  #  long its name is, which stands before it.
  __shape_words__ = re.compile(
      r'ritual_ZNK?10Qt3DExtras\d+Q[A-Z][A-Za-z]+?(?:Mesh|GeometryView)'
      r'(\d+)(\w+)')
  #  What each ritual run so far needs the parts for, by the name of the
  #  ritual, and '' where it needs none.
  __shape_uses__ = dict()  # type: Dict[str, str]

  @classmethod
  def _useOf(cls, ritualName: str) -> str:
    """Finds what the ritual needs the parts for, and notes it."""
    found, use = cls.__shape_words__.match(ritualName), ''
    if found is not None:
      use = found.group(2)[:int(found.group(1))]
      if use in ('metaObject', 'tr') or use.endswith('Changed'):
        use = ''
    cls.__shape_uses__[ritualName] = use
    return use

  def call(self, ritualName: str, *args: Any) -> Any:
    """
    Runs one ritual on the shape, as 'Ugly.call'.

    Raises
    ------

    RuntimeError
      The shape has lost the part the function asks. Or as 'Ugly.call'
      raises it.
    """
    use = ShapeUgly.__shape_uses__.get(ritualName, None)
    if use is None:
      use = ShapeUgly._useOf(ritualName)
    if use and not Ugly.call(self, 'ritual_cute_shape_is_whole'):
      infoSpec = """'%s' asks the view or the geometry the shape was made
      with, which was removed, or another put in its place: 'setView' and
      'setGeometry' of a shape take only one of its own class."""
      raise RuntimeError(' '.join((infoSpec % use).split()))
    return Ugly.call(self, ritualName, *args)
