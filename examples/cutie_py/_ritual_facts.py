"""RitualFacts gathers what is known of a ritual: its sigil, where it is
defined, the function of Qt it calls, and how it stands on each system
by the scrolls of the four horsemen."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import html
import json
import os
from typing import TYPE_CHECKING

from ._scroll_reader import ScrollReader

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Optional

  from ._ritual_finder import RitualFinder

  Facts = Dict[str, Any]


class RitualFacts:
  """
  What is known of one ritual, each part whose sigil files list it a
  dict of its own, from 'collect':

  'name'; 'part', as 'QtCore'; 'sigilFile' and 'sigilLine', where the
  sigil file lists it; 'sigil', its types, what it gives first, as
  ['bool', 'address']; 'ritualFile', the full path of the file that
  defines it, None where none is beside the sigil file, and 'relative',
  that path from the ritual folder, as 'QtCoreRituals/q_timer.cpp', as
  the scrolls name it; 'line' and 'column' of its name there, None where
  the file does not define it; 'signature', the function of Qt it
  calls; 'fences', the lines '#if' it lies inside; 'states', how it
  stands on each system, see 'ScrollReader.findStates'; 'here', how it
  stands on this machine, see 'ScrollReader.findLocalState'.

  'writeTip' gives them as the rich text of a tip, 'writeMarks' as a
  mark for each system, for a row.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def readSigil(sigilFile: str, name: str) -> List[str]:
    """Gives the types of a ritual a sigil file lists, what it gives
    first; none where the file does not list it."""
    with open(sigilFile, encoding='utf-8') as file:
      sigils = json.load(file).get('sigils') or {}
    return list(sigils.get(name) or ())

  @classmethod
  def collect(cls, finder: RitualFinder, scrolls: Optional[ScrollReader],
              name: str, part: Optional[str] = None) -> List[Facts]:
    """Gives what is known of a ritual, see the class: for each part
    whose sigil files list it, those of the part given first; none where
    no sigil file lists it."""
    found = []
    for sigilPart, sigilFile, sigilLine in finder.findSigils(name, part):
      ritualFile = finder.findRitualFile(sigilFile)
      defined = None if ritualFile is None else finder.findRitual(
          ritualFile, name)
      relative = None if ritualFile is None else os.path.relpath(
          ritualFile, finder.getRitualFolder()).replace(os.sep, '/')
      if scrolls is None:
        states = [(key, title, 'unknown', 'No scrolls are found.')
                  for key, title in ScrollReader.SYSTEMS]
      else:
        states = scrolls.findStates(sigilPart, relative or '', name)
      here = ScrollReader.findLocalState(
          finder.getOccultFolder(), sigilPart, relative or '', name)
      found.append({
          'name': name, 'part': sigilPart, 'sigilFile': sigilFile,
          'sigilLine': sigilLine, 'sigil': cls.readSigil(sigilFile, name),
          'ritualFile': ritualFile, 'relative': relative,
          'line': None if defined is None else defined['line'],
          'column': None if defined is None else defined['column'],
          'signature': '' if defined is None else defined['signature'],
          'fences': [] if defined is None else defined['fences'],
          'states': states, 'here': here})
    return found

  @classmethod
  def writeMarks(cls, facts: Facts) -> str:
    """Gives a mark for each system, in the order of the scrolls, as
    'Linux ✓  macOS ✓  Intel ✗  Windows –'."""
    words = []
    for key, _, state, _ in facts['states']:
      words.append('%s %s' % (cls.SHORT[key], cls.MARKS[state]))
    return '  '.join(words)

  @classmethod
  def _writeState(cls, title: str, state: str, why: str) -> str:
    """Gives one row of the table of systems in a tip."""
    return ('<tr><td>%s</td><td style="color:%s">%s %s</td>'
            '<td>%s</td></tr>' % (
                html.escape(title, False), cls.COLORS[state],
                cls.MARKS[state], html.escape(state, False),
                html.escape(why, False)))

  @classmethod
  def writeTip(cls, found: List[Facts], name: str) -> str:
    """Gives the rich text of the tip of a ritual: what it calls, its
    sigil, and how it stands on each system."""
    if not found:
      return ('<b>%s</b><br>No sigil file lists this ritual.' % (
          html.escape(name, False)))
    out = []
    for facts in found:
      head = facts['signature'] or name
      out.append('<b>%s</b><br><small>%s</small>' % (
          html.escape(head, False), html.escape(name, False)))
      sigil = facts['sigil']
      if sigil:
        out.append('Sigil: gives <i>%s</i>, takes <i>%s</i>' % (
            html.escape(sigil[0], False), html.escape(', '.join(
                sigil[1:]) or 'nothing', False)))
      where = facts['relative'] or os.path.basename(facts['sigilFile'])
      if facts['line'] is None:
        out.append('%s, <span style="color:%s">not defined in %s</span>'
                   % (facts['part'], cls.COLORS['left out'], html.escape(
                       where, False)))
      else:
        out.append('%s, %s:%d' % (
            facts['part'], html.escape(where, False), facts['line']))
      for fence in facts['fences']:
        out.append('<code>%s</code>' % html.escape(fence, False))
      rows = [cls._writeState(title, state, why)
              for _, title, state, why in facts['states']]
      rows.append(cls._writeState('This machine', *facts['here']))
      out.append('<table cellspacing="4">%s</table>' % ''.join(rows))
    return '<br>'.join(out)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  MARKS = {'offered': '✓', 'left out': '✗', 'absent': '–', 'unknown': '?'}
  COLORS = {'offered': '#88c878', 'left out': '#ee6262',
            'absent': '#9a9a9a', 'unknown': '#e5c07b'}
  SHORT = {'linux': 'Linux', 'mac': 'macOS', 'intel-mac': 'Intel',
           'windows': 'Windows'}

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables
