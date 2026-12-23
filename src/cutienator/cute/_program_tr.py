"""
ProgramTr stands at 'tr' of each class of a program that is built on a class
of Qt with a 'tr', and looks for a translation in the context of the class.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import re
from types import MethodType
from typing import TYPE_CHECKING

from worktoy.dispatch import Dispatcher

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Iterator, Optional, Tuple


class ProgramTr:
  """
  ProgramTr stands at 'tr' of each class of a program built on a class of Qt
  that has a 'tr':

    class Menu(QMenu):

      def __init__(self) -> None:
        super().__init__()
        self.addAction(self.tr('Open'))

  A context is the name a text to be translated is kept under in a
  translation file. In C++ it is the name of the class: 'Q_OBJECT' writes a
  'tr' of its own into every class, which asks for the text under that name.
  Qt's 'lupdate' reads a program of Python the same way, and writes down
  'Open' above in the context 'Menu', the name of the class whose body the
  call stands in, without the classes or the package around it. The 'tr'
  a class of Python inherits from Qt asks in the context of the class of Qt,
  'QMenu', and never finds it.

  What to expect
  --------------

  - 'self.tr(text)' and 'Menu.tr(text)' ask for the text in the context of
    the class of the object, then in that of each class it is built on, in
    the order Python looks for a method: a call written in a class is found
    also where the object is of one built on it. Classes of Qt come last,
    each under the name Qt has for it. The first translation found is given.
    Qt does not tell one that is the text itself from none, so the contexts
    after it are asked then as well.
  - Where there is none, the text comes back as Qt gives it: itself, with the
    number in the place of '%n'.
  - 'QObject.tr' and that of every other class of Qt are Qt's own, as in C++:
    they ask in the one context of their class, and so does 'super().tr' in
    a class built on a class of Qt.
  - A class of a program that writes a 'tr' itself keeps it, and so does one
    built on a class that does.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def settleClass(newClass: type) -> None:
    """
    Puts a 'ProgramTr' at 'tr' of a class of a program as 'MetaCute' makes
    it, where the 'tr' it inherits is one of Qt. worktoy has given the class
    a function of the overloads it inherits there by then, which is replaced.

    Of two classes of the program it is built on, the first may write no 'tr'
    and the second one: the 'ProgramTr' of the first stands before that one,
    and does not count as written, so the class gets the one written. One
    written with '@overload' is among those worktoy gathered already.

    The 'tr' of a QMetaObject is no static function, and asks in the context
    of the class it describes: a class built on QMetaObject is left alone.
    """
    if '__qt_class__' in vars(newClass):
      return
    isHidden = False
    for holder in newClass.__mro__:
      if 'tr' not in vars(holder):
        continue
      held = vars(holder)['tr']
      if isinstance(held, ProgramTr):
        isHidden = True
        continue
      if '__qt_class__' in vars(holder):
        if vars(holder)['__qt_class__'] != 'QMetaObject':
          type.__setattr__(newClass, 'tr', ProgramTr())
        return
      if isinstance(held, Dispatcher) and not (
          holder.getNamespace().hasOverloads('tr')):
        continue
      if isHidden and not isinstance(held, Dispatcher):
        type.__setattr__(newClass, 'tr', held)
      return

  @staticmethod
  def _untranslated(text: str, n: int) -> str:
    """
    Gives a text as Qt gives it where no translator has it: the number in the
    place of each '%n', and in the place of each '%Ln' as the language of the
    program writes it, as Qt's 'replacePercentN' does; the text itself where
    the number is below 0, as one from 2 ** 31 on is for Qt: a ritual takes
    it for a C++ 'int' by its bits.
    """
    if not 0 <= n < 2 ** 31 or '%' not in text:
      return text
    from ..QtCore import QString

    def number(found: Any) -> str:
      """Gives the number for one mark."""
      return QString('%L1').arg(n) if found.group(1) else str(n)

    return re.sub('%(L?)n', number, text)

  @staticmethod
  def _contextsOf(owner: type) -> Iterator[Tuple[str, Optional[type]]]:
    """
    Gives each context a class has its texts in, in the order they are asked:
    of a class of Qt that has a 'tr' the name Qt has for it, with the class
    itself, and of a class of the program its name, with None.
    """
    for one in owner.__mro__:
      held = vars(one)
      if '__qt_class__' in held:
        if 'tr' in held:
          yield held['__qt_class__'], one
      elif one.__module__.partition('.')[0] not in (
          'cutienator', 'worktoy', 'builtins'):
        yield one.__name__, None

  @staticmethod
  def _translate(
      owner: type,
      s: Optional[str],
      c: Optional[str] = None,
      n: int = -1,
  ) -> str:
    """
    Gives the translation of a text for a class of a program; see
    'ProgramTr'.

    Parameters
    ----------

    owner : type
      The class.

    s : Optional[str]
      The text. None is no text, for which Qt gives an empty one.

    c : Optional[str]
      What tells this text from the same one with another meaning. May be
      left out, as in Qt: it is then None.

    n : int
      How many of something the text is about, for '%n' in it and the form of
      the word; -1 for none. May be left out, as in Qt: it is then -1.

    Raises
    ------

    DispatchException
      The 'tr' of Qt takes no such arguments.
    """
    from ..QtCore import QCoreApplication
    contexts = [*ProgramTr._contextsOf(owner)]
    ofQt = next(one for name, one in contexts if one is not None)
    #  Qt's own first, which refuses what no 'tr' takes.
    given = ofQt.tr(s, c, n)
    if s is None:
      return given
    if not isinstance(s, str):
      #  Bytes, which Qt's 'tr' takes as the text they are in UTF-8.
      from . import CuteSpace
      s = CuteSpace._textOf(s)
    plain = ProgramTr._untranslated(s, int(n))
    for name, one in contexts:
      found = given if one is ofQt else QCoreApplication.translate(
          name, s, c, n)
      if found != plain:
        return found
    return given

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DUNDER METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __get__(self, instance: Any, owner: type) -> Callable:
    """Gives 'tr' for the class it is read from, or for that of the object:
    both are called alike, as the static 'tr' of C++ is."""
    return MethodType(ProgramTr._translate, owner)
