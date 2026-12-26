"""MakingExpert finds how an object of a class of Qt is made: by which
constructor, and with what."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import importlib
import os
import re
from typing import TYPE_CHECKING

import cutienator
from . import ClassFileExpert, SampleExpert

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, FrozenSet, List, Optional, Set, Tuple

  Pair = Tuple[str, str]
  Pairs = Tuple[Pair, ...]


class MakingExpert:
  """
  Finds how an object of a class of Qt is made, as Python writes it and as
  C++ does, by reading the constructors in the class file of the class:

    expert = MakingExpert()
    expert.setHomes('QtCharts', 'QtCore', 'QtGui', 'QtWidgets')
    expert.findMakings(QBarSet)
    #  (("QBarSet('Hello World')", 'QBarSet(QString("Hello World"))'), ...)

  An object with a parent, as any built on QObject, is made with as few
  arguments as may be, and one that is a value with as many: so it holds
  something. A class no object is made of has a stand-in: the nearest class
  built on it that a program can make one of.

  Lists, and the other types that hold one of these, are written here too.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def findKinds(cuteClass: type, module: Any, calls: List[Dict[str, Any]],
                *homes: str) -> Dict[str, Tuple[str, type]]:
    """Gives the enumerating classes the hints of a class file name, by the
    hint: how a program writes each, and the class. 'homes' are the packages
    the class stands on, whose classes a hint may name as well."""
    from cutienator import QtCore
    from cutienator.cute import CuteFlags, CuteNum
    out = dict()
    places = [importlib.import_module('cutienator.%s' % home)
              for home in homes]
    for hint in {each for call in calls
                 for each in (*call['hints'], call['given'])}:
      words = MakingExpert.stripOptional(hint).split('.')
      for root, text in ((cuteClass, cuteClass.__name__), (module, ''),
                         (QtCore, ''), *((each, '') for each in places)):
        found = root
        for word in words:
          found = getattr(found, word, None) if word.isidentifier() else None
        if isinstance(found, type) and issubclass(
            found, (CuteNum, CuteFlags)):
          out[hint] = '.'.join(filter(None, (text, *words))), found
          break
    return out

  @staticmethod
  def stripOptional(hint: str) -> str:
    """Gives a hint without the word that says it may be None."""
    return re.sub(r'^Optional\[(.*)\]$', r'\1', hint)

  @staticmethod
  def shortenHint(hint: str) -> str:
    """Gives a hint without the names of packages, as a test writes it that
    brings the classes in: 'QList[QEntity]' of 'QList[Qt3DCore.QEntity]'."""
    folder = os.path.dirname(cutienator.__file__)
    return re.sub(r'(?<![\w.])(Qt\w+)\.(?=[A-Z])', lambda found: (
        '' if os.path.isdir(os.path.join(folder, found.group(1)))
        else found.group()), hint)

  @staticmethod
  def isAbstract(cuteClass: type) -> bool:
    """Says whether a class has functions a program has to write first."""
    try:
      return bool(type.__getattribute__(
          cuteClass, '__missing_implementations__'))
    except AttributeError:
      return False

  @staticmethod
  def isObjectClass(cuteClass: type) -> bool:
    """Says whether a class is built on QObject."""
    from cutienator.QtCore import QObject
    return issubclass(cuteClass, QObject)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  What a list of C++ goes by another name for.
  __list_names__ = {
      'QVariantList': 'QVariant', 'QByteArrayList': 'QByteArray',
      'QModelIndexList': 'QModelIndex', 'QObjectList': 'QObject *'}
  #  Classes whose objects are of use only where something else is at work:
  #  a device that is drawn on, or one that is read.
  __left_names__ = frozenset((
      'QPainter', 'QDebug', 'QDataStream', 'QTextStream', 'QStyleOption',
      'QCoreApplication', 'QGuiApplication', 'QApplication',
      'QSharedData', 'QMessageLogger', 'QObjectCleanupHandler'))

  #  Private Variables
  __home_names__ = ('QtCore',)  # type: Tuple[str, ...]
  __left_classes__ = None  # type: Optional[FrozenSet[str]]
  __found_makings__ = None  # type: Optional[Dict[Any, Pairs]]
  __being_made__ = None  # type: Optional[Set[type]]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getLeftClasses(self) -> FrozenSet[str]:
    """Gives the class files 'meant_so.txt' leaves to the hand as a whole,
    or whose objects are made by Qt alone: none is made of such a class."""
    if self.__left_classes__ is None:
      path = os.path.join(
          os.path.dirname(os.path.abspath(__file__)), 'meant_so.txt')
      with open(path, encoding='utf-8') as file:
        self.__left_classes__ = frozenset(
            line.split(' | ')[0].strip() for line in file
            if line.split(' | ')[1:2] in (['*'], ['objects']))
    return self.__left_classes__

  def _getModules(self) -> List[Any]:
    """Gives the packages the names of a test are brought in from, in the
    order they are looked up."""
    return [importlib.import_module('cutienator.%s' % home)
            for home in self.__home_names__]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setHomes(self, *names: str) -> None:
    """Takes the names of the packages the test may bring classes in from:
    first that of the class that is tested."""
    self.__home_names__ = (*dict.fromkeys(names),)
    self.__found_makings__ = None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def findCuteClass(self, written: str) -> Optional[type]:
    """
    Gives the cute class of a class of C++, or None where there is none, or
    where the test would get another one by its name.

    Parameters
    ----------

    written : str
      The name in C++, as 'QBarSet' or 'Qt3DCore::QEntity'; what lies in the
      namespace of the class that is tested may leave that away.
    """
    name = written.rpartition('::')[2]
    if not name.isidentifier():
      return None
    for module in self._getModules():
      found = getattr(module, name, None)
      if found is None:
        continue
      qtClass = vars(found).get('__qt_class__', None) if isinstance(
          found, type) else None
      if qtClass is None or not '::'.join(('', qtClass)).endswith(
          '::%s' % written):
        return None
      return found
    return None

  def isMade(self, cuteClass: type) -> bool:
    """Says whether Charon makes objects of a class: none of one that is
    left to the hand, that has functions to be written, or whose objects are
    of use only where something else is at work."""
    if any(each.__name__ in self.__left_names__
           for each in cuteClass.__mro__):
      return False
    path = '%s.py' % '/'.join(cuteClass.__module__.split('.')[1:])
    return not (path in self.getLeftClasses() or cuteClass.isEldritch()
                or self.isAbstract(cuteClass))

  def findMakings(self, cuteClass: type, isRich: bool = False) -> Pairs:
    """
    Gives two ways to make an object of a class, or an empty tuple.

    Parameters
    ----------

    cuteClass : type
      The cute class.

    isRich : bool
      Whether it is made by the constructor that takes the most, rather than
      by the one that takes the fewest.
    """
    if self.__found_makings__ is None:
      self.__found_makings__, self.__being_made__ = {}, set()
    key = cuteClass, isRich
    if key in self.__found_makings__:
      return self.__found_makings__[key]
    if cuteClass in self.__being_made__ or not self.isMade(cuteClass):
      return ()
    self.__being_made__.add(cuteClass)
    try:
      found = self._findConstructors(cuteClass, isRich)
    finally:
      self.__being_made__.discard(cuteClass)
    chosen = ()  # type: Pairs
    if found:
      pick = max if isRich else min
      chosen = pick(found, key=lambda each: each[0])[1]
    self.__found_makings__[key] = chosen
    return chosen

  def _findConstructors(self, cuteClass: type,
                        isRich: bool) -> List[Tuple[int, Pairs]]:
    """Gives each constructor Charon has all arguments for: how many it is
    handed, and two objects made by it."""
    reader = ClassFileExpert()
    reader.setClassFile(importlib.import_module(
        cuteClass.__module__).__file__)
    calls = reader.getCalls()
    module = importlib.import_module(
        cuteClass.__module__.rpartition('.')[0])
    qtClass = vars(cuteClass)['__qt_class__']
    samples = SampleExpert()
    samples.setClassScope(qtClass, self.findKinds(cuteClass, module, calls))
    out = []
    for call in calls:
      if call['name'] != '__init__' or call['starred'] or (
          len(call['hints']) != len(call['parameters'])):
        continue
      if any(SampleExpert.findPlain(each[0]) in (qtClass, cuteClass.__name__)
             for each in call['parameters']):
        #  One that copies another object.
        continue
      count = len(call['parameters']) if isRich else call['fewest']
      found = []
      for turn in (0, 1):
        used, texts = dict(), []  # type: Dict[str, int], List[Pair]
        for (written, _, _), hint in zip(
            call['parameters'][:count], call['hints']):
          at = used.get(written, 0)
          used[written] = at + 1
          pair = self._findArgument(samples, written, hint, at + turn)
          if pair is None:
            break
          texts.append(pair)
        if len(texts) == count:
          found.append(('%s(%s)' % (cuteClass.__name__, ', '.join(
              each[0] for each in texts)), '%s(%s)' % (qtClass, ', '.join(
                  each[1] for each in texts))))
      if len(found) == 2:
        out.append((count, (*found,)))
    return out

  def _findArgument(self, samples: SampleExpert, written: str, hint: str,
                    turn: int) -> Optional[Pair]:
    """Gives what a constructor is handed for one argument, or None."""
    plain = SampleExpert.findPlain(written)
    if written.rstrip().endswith('&') and not written.startswith('const '):
      return None
    if plain.endswith('*') and written != 'const char *':
      cuteClass = self.findCuteClass(plain.rstrip('* '))
      if cuteClass is None or not self.isObjectClass(cuteClass):
        return None
      made = self.findMakings(cuteClass)
      return (made[turn % 2][0], 'new %s' % made[turn % 2][1]) if made else (
          None)
    found = samples.findSamples(
        'const char *' if written == 'const char *' else plain, hint)
    return found[turn % len(found)] if found else None

  def findStandIns(self, cuteClass: type) -> Pairs:
    """Gives two objects that stand for a class no object is made of: of the
    nearest class built on it that a program can make one of."""
    found = []
    for at, module in enumerate(self._getModules()):
      for name in getattr(module, '__all__', ()):
        each = getattr(module, name, None)
        if isinstance(each, type) and each is not cuteClass and issubclass(
            each, cuteClass) and vars(each).get('__qt_class__', None):
          found.append((at, len(each.__mro__), name, each))
    for _, _, name, each in sorted(found, key=lambda row: row[:3]):
      if self.findCuteClass(vars(each)['__qt_class__']) is each:
        made = self.findMakings(each)
        if made:
          return made
    return ()

  def findValues(self, samples: SampleExpert, plain: str,
                 hint: str) -> Pairs:
    """
    Gives two values for a type SampleExpert has no words for, or an empty
    tuple: a list or a map of what there are words for, a time, or an object
    made by the constructor that takes the most.

    Parameters
    ----------

    samples : SampleExpert
      The one that knows the class that is tested.

    plain : str
      The type of C++, without what says how it is handed over.

    hint : str
      The hint of the argument in Python.
    """
    hint = self.shortenHint(self.stripOptional(hint))
    found = re.match(r'std::chrono::\w+$', plain)
    if found is not None and hint == 'int':
      return (*((each, '%s(%s)' % (plain, each)) for each in ('2', '3')),)
    found = re.match(r'std::optional<(.*)>$', plain)
    if found is not None:
      return (*((python, '%s(%s)' % (plain, cpp)) for python, cpp in (
          self._findEither(samples, found.group(1).strip(), hint))),)
    if hint.startswith('QList['):
      return self._findLists(samples, plain, hint)
    if re.match(r'Q(Map|Hash)\[', hint) is not None:
      return self._findMaps(samples, plain, hint)
    cuteClass = self.findCuteClass(plain)
    if cuteClass is None or self.isObjectClass(cuteClass):
      return ()
    #  The constructor that takes the most may be for Qt's own use.
    return (*self.findMakings(cuteClass, True)[:1],
            *self.findMakings(cuteClass)[1:])

  def _findEither(self, samples: SampleExpert, plain: str,
                  hint: str) -> Pairs:
    """Gives the words SampleExpert has for a type, or what is made here."""
    return samples.findSamples(plain, hint) or self.findValues(
        samples, plain, hint)

  def _findLists(self, samples: SampleExpert, plain: str,
                 hint: str) -> Pairs:
    """Gives two lists, long enough for every number Charon hands over where
    their items are short. A list of addresses has a new object for each."""
    inner = hint[6:-1].strip('\'"')
    found = re.match(r'(?:QList|QVector)<(.*)>$', plain)
    if found is not None:
      item = found.group(1).strip()
    else:
      item = self.__list_names__.get(plain, inner.replace(
          '[', '<').replace(']', '>'))
    if item.endswith('*'):
      cuteClass = self.findCuteClass(item.rstrip('* '))
      if cuteClass is None:
        return ()
      items = (*((python, 'new %s' % cpp) for python, cpp in (
          self.findMakings(cuteClass) or self.findStandIns(cuteClass))),)
      count = len(items)
    else:
      items = self._findEither(samples, item, inner)
      count = 8 if items and len(items[0][0]) < 14 else 3
    if not items:
      return ()
    out = []
    for turn in (0, 1):
      rows = [items[(at + turn) % len(items)] for at in range(count)]
      out.append(('%s([%s])' % (hint, ', '.join(each[0] for each in rows)),
                  '%s{%s}' % (plain, ', '.join(each[1] for each in rows))))
    return (*out,)

  def _findMaps(self, samples: SampleExpert, plain: str,
                hint: str) -> Pairs:
    """Gives two maps, each of two keys."""
    inner = ClassFileExpert.splitList(hint.partition('[')[2][:-1])
    found = re.match(r'(?:QMap|QHash)<(.*)>$', plain)
    if found is not None:
      types = ClassFileExpert.splitList(found.group(1))
    elif plain in ('QVariantMap', 'QVariantHash'):
      types = ['QString', 'QVariant']
    else:
      return ()
    if len(types) != 2 or len(inner) != 2:
      return ()
    keys, values = (
        self._findEither(samples, each, name.strip('\'"'))
        for each, name in zip(types, inner))
    if len(keys) < 2 or not values:
      return ()
    out = []
    for turn in (0, 1):
      rows = [(keys[at], values[(at + turn) % len(values)])
              for at in (0, 1)]
      out.append((
          '%s({%s})' % (hint, ', '.join(
              #  Bytes are the key of a dictionary, a QByteArray is none.
              '%s: %s' % (re.sub(r'^QByteArray\((.*)\)$', r'\1', key[0]),
                          value[0]) for key, value in rows)),
          '%s{%s}' % (plain, ', '.join(
              '{%s, %s}' % (key[1], value[1]) for key, value in rows))))
    return (*out,)
