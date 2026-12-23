"""
QStringList is Qt's list of text.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from functools import cmp_to_key
from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import WAIT
from . import Qt, QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from . import QRegularExpression
else:
  QRegularExpression = WAIT['QRegularExpression']


class QStringList(QList):
  """
  Qt's QStringList, its own name for 'QList<QString>': a list of text.
  'QList[str]' is this class.

    names = QStringList(['a', 'b'])
    names.append('c')
    len(names), names[0]
    names.join(', '), names.filter('a'), names.sort()

  This file is written by hand, as the file of 'QList' is. Text is a
  plain 'str' in cutienator and no cute class, so no class file ends
  with the making of this specialization, as the file of QUrl ends with the
  making of 'QList[QUrl]'. Its rituals are written by hand as well, in
  'q_string_list.cpp' among the ritual files of QtCore.

  What to expect
  --------------

  Everything 'QList' says. An element that is no 'str' is refused with
  'TypeError'. 'QStringList('abc')' is a list of that one text, as in C++,
  and not of its letters.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QStringList'
  #  A list of this specialization holds text, which crosses as text does.
  __element_name__ = 'str'
  __element_class__ = str
  __element_crossing__ = 'text'
  #  The rituals of the list.
  __list_rituals__ = dict(
      make='ritual_list_make_QString',
      add='ritual_list_add_QString',
      size='ritual_list_size_QString',
      at='ritual_list_at_QString',
      drop='ritual_list_drop_QString',
  )
  #  Python owns its lists, and this ritual removes one.
  __delete_ritual__ = 'ritual_list_drop_QString'

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  def __init__(self, text: str) -> None:
    """Makes a list of one text, as Qt's 'QStringList(const QString
    &str)'."""
    self._makeOf([text])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def join(self, separator: str) -> str:
    """Gives the texts as one, with another between them, as Qt's 'QString
    QStringList::join(const QString &separator) const'."""
    return str(separator).join(self)

  @overload(str)
  @overload(str, Qt.CaseSensitivity)
  def contains(
      self,
      text: str,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> bool:
    """Says whether a text is in the list, as Qt's 'bool
    QStringList::contains(const QString &str, Qt::CaseSensitivity cs =
    Qt::CaseSensitive) const'."""
    if cs == Qt.CaseSensitivity.CaseSensitive:
      return text in self
    from . import QString
    return any(not QString.compare(one, text, cs) for one in self)

  @overload(str)
  @overload(str, Qt.CaseSensitivity)
  def filter(
      self,
      text: str,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> QStringList:
    """Gives a new list of those that have a text in them, as Qt's
    'QStringList QStringList::filter(const QString &str, Qt::CaseSensitivity
    cs = Qt::CaseSensitive) const'."""
    from . import QString
    return QStringList([
        one for one in self if QString(one).contains(text, cs)])

  @overload(QRegularExpression)
  def filter(self, re: QRegularExpression) -> QStringList:
    """Gives a new list of those in which a pattern is found, as Qt's
    'QStringList QStringList::filter(const QRegularExpression &re)
    const'."""
    return QStringList([one for one in self if re.match(one).hasMatch()])

  @overload(QRegularExpression)
  @overload(QRegularExpression, int)
  def indexOf(self, re: QRegularExpression, start: int = 0) -> int:
    """Gives the place of the first text a pattern fits from its start to its
    end, or -1, as Qt's 'qsizetype QStringList::indexOf(const
    QRegularExpression &re, qsizetype from = 0) const'."""
    if start < 0:
      start = max(start + self.size(), 0)
    return min((place for place in self._placesMatching(re)
                if place >= start), default=-1)

  @overload(QRegularExpression)
  @overload(QRegularExpression, int)
  def lastIndexOf(self, re: QRegularExpression, start: int = -1) -> int:
    """Gives the place of the last text a pattern fits from its start to its
    end, or -1, as Qt's 'qsizetype QStringList::lastIndexOf(const
    QRegularExpression &re, qsizetype from = -1) const'."""
    if start < 0:
      start += self.size()
    return max((place for place in self._placesMatching(re)
                if place <= start), default=-1)

  def _placesMatching(self, re: QRegularExpression) -> list:
    """Gives the place of each text a pattern fits from its start to its
    end."""
    from . import QRegularExpression
    whole = QRegularExpression(
        QRegularExpression.anchoredPattern(re.pattern()),
        re.patternOptions())
    return [place for place, one in enumerate(self)
            if whole.match(one).hasMatch()]

  @overload()
  @overload(Qt.CaseSensitivity)
  def sort(
      self,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
      *,
      key: Any = None,
      reverse: bool = False,
  ) -> None:
    """Puts the texts in the order of their letters, as Qt's 'void
    QStringList::sort(Qt::CaseSensitivity cs = Qt::CaseSensitive)'; with
    'key' or 'reverse' as a list of Python does, see 'QList.sort'."""
    from . import QString
    if key is not None or reverse:
      return QList.sort(self, key=key, reverse=reverse)
    self[:] = sorted(self, key=cmp_to_key(
        lambda one, other: QString.compare(one, other, cs)))

  def removeDuplicates(self) -> int:
    """Takes out every text that is there already, so that the first of each
    stays, and gives how many there were, as Qt's 'qsizetype
    QStringList::removeDuplicates()'."""
    texts = [*self]
    self[:] = [*dict.fromkeys(texts)]
    return len(texts) - self.size()

  @overload(str, str)
  @overload(str, str, Qt.CaseSensitivity)
  def replaceInStrings(
      self,
      before: str,
      after: str,
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> QStringList:
    """Puts one text in the place of another in every text, and gives the
    list, as Qt's 'QStringList &QStringList::replaceInStrings(const QString
    &before, const QString &after, Qt::CaseSensitivity cs =
    Qt::CaseSensitive)'."""
    from . import QString
    self[:] = [str(QString(one).replace(before, after, cs)) for one in self]
    return self

  @overload(QRegularExpression, str)
  def replaceInStrings(
      self,
      re: QRegularExpression,
      after: str,
  ) -> QStringList:
    """Puts a text in the place of all that a pattern finds in every text,
    and gives the list, as Qt's 'QStringList
    &QStringList::replaceInStrings(const QRegularExpression &re, const
    QString &after)'."""
    from . import QString
    self[:] = [str(QString(one).replace(re, after)) for one in self]
    return self


QList.collect(QStringList)


#  Qt's 'QList<QStringList>': the list of lists of text, which
#  'QList[QStringList]' gives. Its rituals are QtCore's, written by hand
#  ('q_list_of_lists.cpp').
QList.createSpecialization(
    QStringList, 'list',
    make='ritual_list_make_QList_QString',
    add='ritual_list_add_QList_QString',
    size='ritual_list_size_QList_QString',
    at='ritual_list_at_QList_QString',
    drop='ritual_list_drop_QList_QString',
)
