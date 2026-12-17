"""
ShortNameMeta gives the names of an enum of Qt to the class that holds
the enum, where C++ has them as well.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.waitaminute import TypeException

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict


class ShortNameMeta:
  """
  Gives the names of an enum of Qt to the class that holds the enum.
  In C++ a name of an enum is a name of whatever the enum is written
  inside as well: 'Qt::AlignLeft' is the 'AlignLeft' of
  'Qt::AlignmentFlag', and 'QEvent::Timer' the 'Timer' of
  'QEvent::Type'. So it is here:

    Qt.AlignLeft is Qt.AlignmentFlag.AlignLeft      # True
    QEvent.Timer is QEvent.Type.Timer               # True

  You never use it by name. The metaclasses of the enum classes and of
  the flags classes are built on it, 'Cute' and 'MetaCuteFlags'.

  Terms
  -----

  - The owner is the class whose body writes the enum class, as 'QEvent'
    writes 'class Type(CuteNum)'.
  - A scoped enum is one C++ declares as 'enum class'. C++ keeps its
    names inside the enum, and so does Python: 'Qt.TimerId.Invalid' is
    not 'Qt.Invalid'.

  You provide
  -----------

  - 'scoped=True' on the class statement of a scoped enum:
    'class TimerId(CuteNum, scoped=True)'. An enum that does not say
    so gives its names to its owner.
  - 'invented=True' on the class statement of an enum whose name is
    cutienator's and not Qt's; see below.
  - "inside='Qt'" on the class statement of an enum Qt writes in a
    namespace and in no class: the namespace, as Qt writes it. Such an
    enum has a file of its own in the package of its namespace, as
    'cutienator/QtCore/Qt/_alignment_flag.py', so no class is around
    it to say where Qt has it; see 'getQtName'.

  An enum Qt gives no name
  ------------------------

  C++ lets a class hold an enum with no name of its own, as
  'enum { Type = 1, UserType = 65536 };' in QGraphicsItem. Its names
  are then names of the class alone, 'QGraphicsItem::UserType', and
  the enum is no type of C++. PySide6 gives such a name as a plain
  'int'. Here a name of an enum is never a plain number, so the enum
  gets a class as every other does, and a class needs a name. Qt has
  none to give, so cutienator invents one (decided 2026-12-13), and
  says so three times: 'invented=True' on the class statement,
  'isInvented()' on the class, and the comment over the class in its
  class file, which also says why that name was chosen.

    QGraphicsItem.Type is QGraphicsItem.ItemType.Type      # True
    QGraphicsItem.ItemType.isInvented()                    # True
    QListWidgetItem.ItemType.isInvented()                  # False: Qt's

  Qt's documentation and every program of C++ write the short name,
  'QGraphicsItem.UserType', which is the very same member. The
  invented name is found in no documentation of Qt: do not look for
  'QGraphicsItem::ItemType' there.

  What happens
  ------------

  Python tells every value of a class body the class it was bound in,
  through '__set_name__' of the class of that value. For an enum class
  that is its metaclass, and so this method. Where that class is the
  owner, it binds each name of the enum on it, to the very member or
  value the enum has there.

  What to expect
  --------------

  - An owner may bind one enum class at two names, as Qt names the
    combinations of a flags enum apart: 'Alignment = AlignmentFlag'.
    Its names are bound once.
  - A class that binds an enum class written elsewhere gets that one
    name and no other, as from 'using' in C++: after 'Policy =
    QSizePolicy.Policy' in the body of 'Panel' there is no
    'Panel.Fixed', and 'Panel' may have a 'Fixed' of its own.
  - A name the body of the owner binds to something else is refused
    with 'TypeError' as the owner is made. Before Python 3.12 that
    reaches the class statement inside a 'RuntimeError'. C++ has no
    two things of one name in one class either.
  - A class built on the owner has the names as it has every other
    name of the owner, and so has every object of it.
  - The 'NULL' of a flags class is a name of the owner only where Qt
    names it, as 'None'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isScoped(cls) -> bool:
    """
    Says whether C++ keeps the names of the enum inside the enum.

    Provided by you, as 'scoped=True' on the class statement. Only
    the class statement of the enum itself counts, not that of a class
    it is built on.

    Raises
    ------

    TypeException
      'scoped' is given and is no 'bool'.
    """
    keywords = cls.__dict__.get('__keyword_arguments__', None) or dict()
    scoped = keywords.get('scoped', False)
    if not isinstance(scoped, bool):
      raise TypeException('scoped', scoped, bool)
    return scoped

  def isInvented(cls) -> bool:
    """
    Says whether the name of the enum is cutienator's own: Qt writes
    the enum without a name, and cutienator gave its class one; see
    'An enum Qt gives no name' above.

    Provided by you, as 'invented=True' on the class statement. Only
    the class statement of the enum itself counts, not that of a class
    it is built on.

    Raises
    ------

    TypeException
      'invented' is given and is no 'bool'.
    """
    keywords = cls.__dict__.get('__keyword_arguments__', None) or dict()
    invented = keywords.get('invented', False)
    if not isinstance(invented, bool):
      raise TypeException('invented', invented, bool)
    return invented

  def getSpaceName(cls) -> str:
    """
    Gives the namespace Qt writes the enum in, as 'Qt' for
    'Qt::AlignmentFlag' and 'QV4::Heap' for an enum of that namespace;
    '' for an enum Qt writes in a class, or in no class and no
    namespace.

    Provided by you, as "inside='Qt'" on the class statement. Only the
    class statement of the enum itself counts, not that of a class it
    is built on.

    Raises
    ------

    TypeException
      'inside' is given and is no 'str'.
    """
    keywords = cls.__dict__.get('__keyword_arguments__', None) or dict()
    space = keywords.get('inside', '')
    if not isinstance(space, str):
      raise TypeException('inside', space, str)
    return space

  def getQtName(cls) -> str:
    """
    Gives the name Qt has for the enum, with dots for '::': for an enum
    of a namespace, its namespace and its own name, as
    'Qt.AlignmentFlag'; for any other, its qualified name, as
    'QEvent.Type', or 'QtMsgType' for one Qt writes in no class and no
    namespace. A class names an enum this way where it says what it is
    made of ('__implicit_from__'), and so does a map where it says
    what it holds.
    """
    space = cls.getSpaceName()
    if not space:
      return cls.__qualname__
    return '%s.%s' % (space.replace('::', '.'), cls.__name__)

  def isWrittenIn(cls, owner: type) -> bool:
    """
    Says whether the body of a class is where the enum class is written,
    and not only bound to a name, as by 'Policy = QSizePolicy.Policy'.

    Parameters
    ----------

    owner : type
      The class whose body binds the enum class.
    """
    if cls.__module__ != owner.__module__:
      return False
    return cls.__qualname__ == '%s.%s' % (owner.__qualname__, cls.__name__)

  def getShortNames(cls) -> Dict[str, Any]:
    """
    Gives each name Qt wrote in the enum with what the enum has at it,
    in the order written. Each metaclass built on this class says it
    for its own kind of enum.
    """
    raise NotImplementedError

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __set_name__(cls, owner: type, name: str) -> None:
    """
    Binds the names of the enum on the class whose body writes the
    enum. Python calls this as a class is made whose body binds the
    enum, whether it is that one or another; see 'isWrittenIn'. You
    never call it.

    Parameters
    ----------

    owner : type
      The class whose body binds the enum class.

    name : str
      The name the enum class is bound to there.

    Raises
    ------

    TypeError
      The owner holds something else at a name of the enum.
    """
    if cls.isScoped() or not cls.isWrittenIn(owner):
      return
    for shortName, value in cls.getShortNames().items():
      try:
        held = owner.__dict__[shortName]
      except KeyError:
        type.__setattr__(owner, shortName, value)
        continue
      if held is value:
        continue
      infoSpec = """'%s' holds the enum '%s' at '%s', and already holds
      something else at '%s', a name of that enum: %r."""
      info = infoSpec % (
          owner.__name__, cls.__name__, name, shortName, held,
      )
      raise TypeError(' '.join(info.split()))
