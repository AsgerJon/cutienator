"""ClassInfo gives a class of a program the class infos of Qt."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.waitaminute import TypeException

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, Mapping, Optional


class ClassInfo:
  """
  The decorator giving a class of a program class infos, as Qt's
  'Q_CLASSINFO' gives a class of C++, written as PySide6 writes it:

    @ClassInfo({'D-Bus Interface': 'org.example.Notes'})
    class Notes(QObject):
      ...

  or '@ClassInfo(**{...})', or '@ClassInfo(author="me")' for names that
  are names of Python. It holds the infos and hands them to
  'MetaCute.setClassInfo', which keeps them and makes the method list of
  the class again with them; the class is given back as it is.
  'Notes.getClassInfo()' gives them.

  What to expect
  --------------

  - A name or value that is not text, or a first argument that is no
    dict, raises worktoy's TypeException where the decorator is written.
  - Over a class whose metaclass is not 'MetaCute', TypeException.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Private Variables
  #  The class infos to give, by name.
  __info_map__ = None  # type: Optional[Dict[str, str]]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, *args: Mapping[str, str], **kwargs: str) -> None:
    """
    Takes the class infos: a dict, the names given as keywords, or both.

    Raises
    ------

    TypeError
      More than one argument is given by place.

    TypeException
      The argument given by place is no dict, or a name or value is not
      text.
    """
    if len(args) > 1:
      infoSpec = """'ClassInfo' takes one dict of class infos and names
      given as keywords, not %d arguments by place."""
      raise TypeError(' '.join((infoSpec % len(args)).split()))
    if args and not isinstance(args[0], dict):
      raise TypeException('info', args[0], dict)
    info = {**(args[0] if args else {}), **kwargs}
    for key, value in info.items():
      if not isinstance(key, str):
        raise TypeException('name', key, str)
      if not isinstance(value, str):
        raise TypeException(key, value, str)
    self.__info_map__ = info

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __call__(self, cls: Any) -> Any:
    """
    Hands the class infos to 'MetaCute.setClassInfo' of the class, and
    gives the class back.

    Raises
    ------

    TypeException
      The class is not made by 'MetaCute'.

    TypeError
      The class is one of Qt.
    """
    from ._meta_cute import MetaCute
    if not isinstance(cls, MetaCute):
      raise TypeException('cls', cls, MetaCute)
    cls.setClassInfo(self.__info_map__ or {})
    return cls
