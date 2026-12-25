"""
TestKeptViews reads the views of Qt after what they look into was changed, or
has gone: in C++ that reads memory that is not there any more. By hand, on
what Charon found on 2026-12-25 (the ledger's P312).
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import os
import subprocess
import sys
from typing import TYPE_CHECKING
from unittest import SkipTest

from worktoy.work_test import BaseTest

from cutienator.QtCore import QAnyStringView, QByteArray, QByteArrayView
from cutienator.QtCore import QChar, QCryptographicHash, QLatin1String
from cutienator.QtCore import QList, QRegularExpression, QString
from cutienator.QtCore import QStringView, QVariant
from cutienator.occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any

TEXT = 'Hello World, a longer text that no small room of memory holds'


class TestKeptViews(BaseTest):
  """A view keeps what it reads."""

  @staticmethod
  def _read(view: Any) -> str:
    """Gives the text of a view, once memory let go of was used again."""
    gc.collect()
    others = [QByteArray(b'x' * size) for size in range(20, 200, 3)]
    others.extend(QString('y' * size) for size in range(10, 100, 3))
    if isinstance(view, QByteArrayView):
      return bytes(view).decode()
    return view if isinstance(view, str) else view.toString()

  def test_maker_that_goes(self) -> None:
    """The view is the only one that holds what it was made of."""
    data = TEXT.encode()
    for made, maker in (
        ('QByteArray', lambda: QByteArray(data)),
        ('QByteArrayView', lambda: QByteArrayView(QByteArray(data))),
        ('QLatin1String', lambda: QLatin1String(QByteArray(data))),
        ('QString', lambda: QString(TEXT)), ('str', lambda: str(TEXT))):
      for kind in (QByteArrayView, QAnyStringView, QLatin1String,
                   QStringView):
        with self.subTest(made=made, kind=kind.__name__):
          try:
            view = kind(maker())
          except TypeError:
            #  C++ makes none of it either.
            continue
          self.assertEqual(self._read(view), TEXT)
          self.assertEqual(self._read(kind(view)), TEXT)
          self.assertEqual(self._read(kind(maker()).first(20)), TEXT[:20])

  def test_maker_that_changes(self) -> None:
    """A QByteArray that grows moves its bytes; the view has the old ones."""
    for kind in (QByteArrayView, QAnyStringView, QLatin1String):
      with self.subTest(kind=kind.__name__):
        data = QByteArray(TEXT.encode())
        view = kind(data)
        data.append(QByteArray(b'z' * 4000))
        self.assertEqual(self._read(view), TEXT)
        self.assertEqual(data.size(), len(TEXT) + 4000)

  def test_views_in_a_list(self) -> None:
    """A list of views keeps what each looks into, however it got there, and
    so does each view read out of it, and a copy of the list."""
    texts = [TEXT, TEXT[::-1]]
    held = QList[QStringView](texts)
    self.assertEqual([self._read(each) for each in held], texts)
    held.append(QStringView(TEXT + '1'))
    held.insert(0, QStringView(TEXT + '2'))
    held[1] = QStringView(TEXT + '3')
    texts = [TEXT + '2', TEXT + '3', TEXT[::-1], TEXT + '1']
    self.assertEqual([self._read(each) for each in held], texts)
    copy, both, one = QList[QStringView](held), held + held, held[3]
    del held
    self.assertEqual([self._read(each) for each in copy], texts)
    self.assertEqual([self._read(each) for each in both], texts * 2)
    self.assertEqual(self._read(one), texts[3])

  def test_pieces_of_a_view(self) -> None:
    """The pieces 'split' gives outlive the view they are of."""
    for sep in (' ', QChar(' '), QRegularExpression(' ')):
      with self.subTest(sep=sep):
        pieces = QStringView(''.join(TEXT)).split(sep)
        self.assertEqual(
            [self._read(each) for each in pieces], TEXT.split(' '))

  def test_view_in_a_variant(self) -> None:
    """A QVariant holds the text or the bytes themselves."""
    for view, wanted in (
        (QStringView(TEXT), TEXT), (QAnyStringView(TEXT), TEXT),
        (QLatin1String(TEXT), TEXT),
        (QByteArrayView(TEXT.encode()), QByteArray(TEXT.encode()))):
      with self.subTest(view=type(view).__name__):
        held = QVariant(view)
        del view
        gc.collect()
        self.assertEqual(held.value(), wanted)
        self.assertEqual(held, QVariant(wanted))

  def test_result_of_a_hash(self) -> None:
    """What 'resultView' gives stays the result it was."""
    made = QCryptographicHash(QCryptographicHash.Algorithm.Sha256)
    made.addData(QByteArrayView(b'abc'))
    view, wanted = made.resultView(), bytes(made.result())
    made.addData(QByteArrayView(b'def'))
    self.assertNotEqual(bytes(made.result()), wanted)
    del made
    gc.collect()
    self.assertEqual(bytes(view), wanted)
    self.assertEqual(len(wanted), 32)

  def test_match_of_a_text_that_goes(self) -> None:
    """What 'matchView' and 'globalMatchView' give reads the text later on
    (the ledger's P315). In a program of its own, which overwrites memory as
    it is let go of: only there is the text gone for certain."""
    lines = [
        'from cutienator.QtCore import QRegularExpression',
        "one, text = QRegularExpression('(needle) (in)'), 'abcdefgh' * 9",
        "match = one.matchView(text + ' needle in it')",
        "matches = one.globalMatchView(text + ' needle in it')",
        "last = one.globalMatchView(text + ' needle in it').next()",
        'for each in (match, matches.next(), last):',
        '  print(*each.capturedTexts(), sep=",")']
    done = subprocess.run(
        [sys.executable, '-c', '\n'.join(lines)], timeout=60,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=dict(
            os.environ, PYTHONPATH=os.pathsep.join(sys.path),
            PYTHONMALLOC='malloc', MALLOC_PERTURB_='165',
            GLIBC_TUNABLES='glibc.malloc.tcache_count=0',
            PYTHONIOENCODING='utf-8'))
    self.assertEqual(
        done.stdout.decode('utf-8').split(),
        ['needle', 'in,needle,in'] * 3, done.stderr.decode('utf-8'))

  def test_header_that_goes(self) -> None:
    """The value and the name of a header outlive the headers."""
    if 'QtNetwork' not in Rituals.getInstalledParts():
      raise SkipTest('QtNetwork is not installed here')
    from cutienator.QtNetwork import QHttpHeaders
    headers = QHttpHeaders()
    headers.append('x-own', TEXT)
    kept = [headers.value('x-own'), headers.valueAt(0), headers.nameAt(0)]
    self.assertTrue(headers.value('x-none').isNull())
    headers.removeAll('x-own')
    del headers
    self.assertEqual([self._read(each) for each in kept], [
        TEXT, TEXT, 'x-own'])
