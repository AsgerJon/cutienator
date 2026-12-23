"""
CuteArray stands for an array of C++ objects that lies inside another
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-22, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. No class of Qt.
from __future__ import annotations

import operator
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Iterator, Union


class CuteArray:
  """
  Stands for an array of C++ objects that lies inside another object, where a
  function of Qt gives the address of the first of them, as
  'QSGGeometry::vertexDataAsPoint2D':

    vertices = geometry.vertexDataAsPoint2D()
    vertices[1].set(3.0, 4.0)        # as in C++
    len(vertices)                    # geometry.vertexCount()

  Each element is read in place: a change made through it is a change of the
  array. Nothing is copied, and nothing is kept: how many there are and where
  they are is asked anew each time, so an array that has grown since, or has
  moved, is read as it is now.

  A place the array does not have is refused with 'IndexError'; a negative
  one is counted from the end, as in a list of Python. An element cannot be
  put in the place of another, as nothing is stored here: write its members.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  __slots__ = ('__count_call__', '__place_call__')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __len__(self) -> int:
    """Gives how many elements there are now."""
    return self.__count_call__()

  def __getitem__(self, index: Union[int, slice]) -> Any:
    """Gives the element at a place, in place; or for a piece, as
    'vertices[1:3]', a list of them. TypeError for what is no place, and
    IndexError for one the array does not have."""
    if isinstance(index, slice):
      return [self[place] for place in range(*index.indices(len(self)))]
    return self.__place_call__(operator.index(index))

  def __iter__(self) -> Iterator:
    """Gives the elements, the first first."""
    place = 0
    while place < len(self):
      yield self[place]
      place += 1

  def __repr__(self) -> str:
    """Says how many elements there are."""
    return '<%s of %d>' % (type(self).__name__, len(self))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(
      self,
      count: Callable[[], int],
      place: Callable[[int], Any],
  ) -> None:
    """
    Notes how the array is asked.

    Parameters
    ----------

    count : Callable[[], int]
      Gives how many elements there are now.

    place : Callable[[int], Any]
      Gives the element at a place, which it looks at: it raises
      'IndexError' where there is none, and counts a negative one from the
      end. Being a method of the cute object the array lies in, it keeps
      that alive.
    """
    self.__count_call__ = count
    self.__place_call__ = place
