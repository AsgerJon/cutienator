"""
The ledger's P67: QtCharts and QtGraphs in one process. Each of the two
libraries of Qt defines a class 'QLineSeries', and about 490 names more
of the same spelling. Linux has one list of names for a whole process,
so the target file of the part opened second called the code of the
part opened first, and the program ended in a crash. Since 2026-12-13
a target file is opened so that it looks a name up in the Qt shared
object of its own part first; see 'Linux.getOpeningMode'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import subprocess
import sys
from typing import TYPE_CHECKING
from unittest import TestCase, main

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Tuple

#  A program that brings in both parts, in the order its argument says,
#  makes a QLineSeries of each and uses both. Each line it writes tells
#  of one series: the part of its cute class, its points, and whether
#  its class of Qt has the property 'pointLabelsFormat', which the
#  QXYSeries of QtCharts has and that of QtGraphs has not, and
#  'pointDelegate', which that of QtGraphs has and that of QtCharts has
#  not.
CHILD = """
import sys
from cutienator.QtWidgets import QApplication
try:
  app = QApplication(sys.argv[:1])
  if sys.argv[1] == 'charts':
    from cutienator.QtCharts import QLineSeries as First
    from cutienator.QtGraphs import QLineSeries as Second
  else:
    from cutienator.QtGraphs import QLineSeries as First
    from cutienator.QtCharts import QLineSeries as Second
  first, second = First(), Second()
  first._getUglySide()
  second._getUglySide()
except NotImplementedError as error:
  sys.stdout.write('NOT INSTALLED %s' % str(error)[:160])
  sys.exit(0)
for series in (first, second):
  series.append(1.0, 2.0)
  series.append(3.0, 4.0)
  meta = series.metaObject()
  sys.stdout.write('%s %d %s %s\\n' % (
      type(series).__module__.split('.')[1], series.count(),
      meta.indexOfProperty('pointLabelsFormat') >= 0,
      meta.indexOfProperty('pointDelegate') >= 0))
sys.stdout.flush()
"""


class TestLedgerP67TwoLibraries(TestCase):
  """Two parts of Qt that define classes of one name live in one
  process, each calling its own library."""

  def _check(self, first: str, second: str) -> None:
    """The program ends well, and each series is of its own library."""
    code, wrote, said = self._run(first)
    if wrote.startswith('NOT INSTALLED'):
      self.skipTest(wrote)
    self.assertEqual(code, 0, said[-800:])
    told = dict(
        QtCharts='QtCharts 2 True False', QtGraphs='QtGraphs 2 False True')
    self.assertEqual(
        wrote.split('\n')[:2], [told[first], told[second]], said[-400:])

  def test_charts_first(self) -> None:
    """QtCharts brought in first, then QtGraphs: the order that ended
    the program in a crash at the QLineSeries of QtGraphs."""
    self._check('QtCharts', 'QtGraphs')

  def test_graphs_first(self) -> None:
    """QtGraphs brought in first, then QtCharts."""
    self._check('QtGraphs', 'QtCharts')

  def _run(self, first: str) -> Tuple[int, str, str]:
    """Runs the program with the part named brought in first; gives the
    code it ended with, what it wrote and what it said."""
    env = dict(os.environ, QT_QPA_PLATFORM='offscreen')
    word = 'charts' if first == 'QtCharts' else 'graphs'
    done = subprocess.run(
        [sys.executable, '-X', 'faulthandler', '-B', '-c', CHILD, word],
        env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        timeout=180)
    return done.returncode, done.stdout.decode(), done.stderr.decode()


if __name__ == '__main__':
  main()
