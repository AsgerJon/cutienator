"""Regression tests for the experts group of the core review of
2026-12-12: findings 27, 44, 74, 75, 88, 89, 92, 93, 99, 100, 101 and
the RetakeExpert half of finding 6. Each runs an expert on a generator
made for the test, with no header folder, no tree and no compiler."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import textwrap
from typing import TYPE_CHECKING
from unittest import TestCase, main

#  The repository, and its 'bin', where the tooling lives, beside 'src'.
REPOSITORY = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BIN = os.path.join(REPOSITORY, 'bin')
if BIN not in sys.path:
  sys.path.insert(0, BIN)

from dev_tooling.ritual_experts import (  # noqa: E402
  CallExpert, ConditionExpert, CopyExpert, CuteClassExpert, EnumExpert,
  HeldValueExpert, MetaExpert, ProbeExpert, RetakeExpert,
  RitualFileExpert, SmartPointerExpert, ValueExpert)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Optional, Tuple

  Record = Dict[str, Any]


def _hire(expert: Any, generator: Any) -> Any:
  """Gives the expert working for the generator made for the test."""
  expert.__ritual_generator__ = generator
  return expert


class _Tables:
  """A generator knowing a few types, for the type experts."""

  def __init__(self, **tables: Any) -> None:
    """Keeps the tables and the second names."""
    self.aliases = tables.pop('followed', dict())
    self.className = tables.pop('className', 'QFoo')
    base = dict(enums=frozenset(), enumTypes=dict(), aliases=dict(),
                classes=frozenset(), copyable=frozenset())
    base.update(tables)
    self.tables = base

  def _getTypeTables(self) -> Dict[str, Any]:
    """Gives the tables."""
    return self.tables

  def _followAliases(self, cppType: str) -> str:
    """Follows the second names of the test."""
    return self.aliases.get(cppType, cppType)

  def getClassName(self) -> str:
    """Gives the class."""
    return self.className


class TestEnumByReference(TestCase):
  """Finding 27: an enum taken or given as 'const E &'."""

  def setUp(self) -> None:
    """An enum of QLocale kept as an 'unsigned short'."""
    generator = _Tables(
      enums=frozenset({'QLocale::Language'}),
      enumTypes={'QLocale::Language': ('ushort', 'unsigned short')},
      followed={'ushort': 'unsigned short'})
    self.expert = _hire(EnumExpert(), generator)

  def test_claims_read_only_reference(self) -> None:
    """'const E &' and 'const E' are the enum's; 'E &' and 'E *' not."""
    claims = self.expert.claims
    self.assertTrue(claims('QLocale::Language', 'QLocale::Language'))
    ref = 'const QLocale::Language &'
    self.assertTrue(claims(ref, ref))
    self.assertTrue(
      claims('const QLocale::Language', 'const QLocale::Language'))
    self.assertFalse(claims('QLocale::Language &', 'QLocale::Language &'))
    self.assertFalse(claims('QLocale::Language *', 'QLocale::Language *'))

  def test_ritual_takes_and_gives_the_enum_itself(self) -> None:
    """The ritual takes and gives the enum, never a reference."""
    ref = 'const QLocale::Language &'
    passing = self.expert.findPassing(ref, ref)
    self.assertEqual(passing['kind'], 'enum')
    self.assertEqual(passing['word'], 'unsigned short')
    self.assertEqual(passing['enumName'], 'QLocale::Language')
    self.assertEqual(
      self.expert.writeTaken('language', ref, passing),
      ('QLocale::Language', 'language', ()))
    self.assertEqual(
      self.expert.writeTaken('language', 'QLocale::Language', passing),
      ('QLocale::Language', 'language', ()))
    self.assertEqual(
      self.expert.writeGiven(ref, passing),
      ('QLocale::Language', 'return ', ');', ()))
    self.assertEqual(
      self.expert.writeGiven('QLocale::Language', passing),
      ('QLocale::Language', 'return ', ');', ()))

  def test_cute_class_hands_over_the_bare_enum(self) -> None:
    """A Cute++ class hands Python the enum's name without 'const &',
    and refuses to give a reference back."""
    ref = 'const QLocale::Language &'
    passing = self.expert.findPassing(ref, ref)
    handed = self.expert.handOver('language', ref, passing)
    self.assertEqual(handed[2], ('int', 'enum', 'QLocale::Language'))
    self.assertIsNone(self.expert.handBack(ref, passing))
    back = self.expert.handBack('QLocale::Language', passing)
    self.assertEqual(
      back[2], 'static_cast<QLocale::Language>(cuteGiven)')


class TestSmartPointerSecondName(TestCase):
  """Finding 27, its last part: a second name of a shared pointer taken
  as 'const X &'."""

  def test_claims_second_name_by_reference(self) -> None:
    """'const Qt3DCore::QAspectJobPtr &' is a shared pointer."""
    generator = _Tables(
      classes=frozenset({'Qt3DCore::QAspectJob'}),
      followed={'Qt3DCore::QAspectJobPtr':
                'QSharedPointer<Qt3DCore::QAspectJob>'},
      className='Qt3DCore::QAspectManager')
    expert = _hire(SmartPointerExpert(), generator)
    ref = 'const Qt3DCore::QAspectJobPtr &'
    self.assertTrue(expert.claims(ref, ref))
    passing = expert.findPassing(ref, ref)
    self.assertEqual(passing['how'], 'shared')
    self.assertEqual(passing['inner'], 'Qt3DCore::QAspectJob')
    self.assertTrue(passing['reference'])
    self.assertEqual(
      passing['tag'],
      'Qt3DCore_QAspectManager__qsp_Qt3DCore_QAspectJob')
    self.assertFalse(expert.claims(
      'Qt3DCore::QAspectJobPtr &', 'Qt3DCore::QAspectJobPtr &'))


class TestValueHandBack(TestCase):
  """Finding 93: a virtual function giving 'const QSize &'."""

  def test_reference_is_refused(self) -> None:
    """No reference to a value Python made for the call goes back."""
    expert = _hire(ValueExpert(), _Tables())
    giving = dict(kind='value', word='address', className='QSize')
    self.assertIsNone(expert.handBack('const QSize &', giving))
    self.assertIsNotNone(expert.handBack('QSize', giving))
    text = dict(kind='text', word='text', className='QString')
    self.assertIsNone(expert.handBack('const QString &', text))
    self.assertIsNotNone(expert.handBack('QString', text))


class TestInvokableLines(TestCase):
  """Finding 92: the line after a whole 'Q_INVOKABLE' declaration."""

  def test_only_a_lone_mark_marks_the_next_line(self) -> None:
    """'void b();' after 'Q_INVOKABLE void a();' is no invokable."""
    text = textwrap.dedent("""\
      class Foo : public QObject
      {
        Q_OBJECT
      public:
        Q_INVOKABLE void a();
        void b();
        Q_INVOKABLE
        void c();
        Q_REVISION(6, 5) Q_INVOKABLE
        void d();
        void e();
      };
      """)
    with tempfile.TemporaryDirectory() as folder:
      path = os.path.join(folder, 'foo.h')
      with open(path, 'w') as file:
        file.write(text)
      found = MetaExpert._getInvokableLines(path)
    self.assertIn(5, found)
    self.assertNotIn(6, found)
    self.assertIn(8, found)
    self.assertIn(10, found)
    self.assertNotIn(11, found)


def _ritualText(name: str, conditions: Tuple[str, ...] = (),
                body: str = '  self->a();') -> str:
  """Gives the text of one ritual, as RitualGenerator writes it."""
  bare = '\n'.join((
    '//  void QFoo::%s()' % name,
    'extern "C" Q_DECL_EXPORT',
    'void %s(QFoo *self) {' % name,
    body,
    '}'))
  return ConditionExpert.wrapInConditions(bare, conditions)


class TestFindRitualAt(TestCase):
  """Finding 89: a line of a ritual's own '#if' lines."""

  def test_lines_of_a_ritual_are_its_own(self) -> None:
    """Each line from the first '#if' over a ritual to the last
    '#endif' under it is the ritual's."""
    long = 'QT_CONFIG(%s) && QT_CONFIG(%s)' % ('a' * 30, 'b' * 30)
    blocks = [
      '//  Written by dev_tooling.RitualGenerator.\n#include <QtFoo/qfoo.h>',
      _ritualText('ritual_A'),
      _ritualText('ritual_B', ('QT_CONFIG(x)', long)),
    ]
    lines = '\n\n'.join(blocks).split('\n')
    at = RitualFileExpert.findRitualAt
    number = lines.index('#if QT_CONFIG(x)') + 1
    self.assertEqual(at(lines, number), 'ritual_B')
    self.assertEqual(at(lines, number + 1), 'ritual_B')
    self.assertEqual(at(lines, number + 2), 'ritual_B')
    self.assertEqual(at(lines, len(lines)), 'ritual_B')
    head = lines.index('void ritual_A(QFoo *self) {') + 1
    self.assertEqual(at(lines, head - 2), 'ritual_A')
    self.assertEqual(at(lines, head + 2), 'ritual_A')
    self.assertEqual(at(lines, 2), '')
    self.assertEqual(at(lines, 0), '')
    self.assertEqual(at(lines, number - 1), '')


class TestCoreOf(TestCase):
  """Finding 101: a long condition broken onto a second line."""

  def test_continuation_lines_go(self) -> None:
    """The ritual's own text has no piece of its '#if' line left."""
    long = '!defined(QT_RESTRICTED_CAST_FROM_ASCII) && %s' % (
      '!defined(QT_NO_CAST_FROM_ASCII_AT_ALL_IN_THIS_PART_OF_QT)')
    text = _ritualText('ritual_A', (long, 'QT_CONFIG(x)'))
    self.assertIn('\\\n', text)
    self.assertEqual(RetakeExpert.coreOf(text), _ritualText('ritual_A'))


class TestByHandMarks(TestCase):
  """Finding 74: the marks of work by hand."""

  def test_heading_broken_between_by_and_hand(self) -> None:
    """'Edited by' at the end of a line and 'hand' at the next."""
    text = (
      '//  Written by dev_tooling.RitualGenerator. Changes are lost. '
      'Edited by\n'
      '//  hand on 2026-12-06, at the end of the file.\n'
      '#include <QtCore/qbytearray.h>\n')
    self.assertTrue(RetakeExpert.isByHand(text))
    self.assertFalse(RetakeExpert.isByHand(
      '//  Written by dev_tooling.RitualGenerator.\n#include <a.h>\n'))

  def test_shipped_files_broken_so(self) -> None:
    """The two shipped files whose heading breaks so."""
    folder = os.path.join(
      REPOSITORY, 'src', 'cutienator', 'occult', 'rituals',
      'QtCoreRituals')
    for stem in ('q_byte_array', 'q_date_time'):
      with open(os.path.join(folder, '%s.cpp' % stem)) as file:
        self.assertTrue(RetakeExpert.isByHand(file.read()), stem)

  def test_read_by_hand_forms(self) -> None:
    """One file to a line, several joined by commas, and a class
    named in words."""
    lines = [
      '# a comment',
      '',
      'QtCore QString q_string EDITED added by hand',
      'QtGui QT_FT_Span_ q_t__f_t__span_ LEFT_OUT a plain C struct',
      'QtWay QA, QB, QC qa, qb, qc, their sigil files EDITED by hand',
      'QtCore QList/QSet/QMap of numbers and text q_list_of_numbers '
      'EDITED 2026-12-06: and q_set_of_text',
    ]
    with tempfile.TemporaryDirectory() as folder:
      path = os.path.join(folder, 'by_hand.txt')
      with open(path, 'w') as file:
        file.write('\n'.join(lines) + '\n')
      found = RetakeExpert.readByHand(path)
    self.assertEqual(found, {
      ('QtCore', 'q_string'): 'EDITED',
      ('QtGui', 'q_t__f_t__span_'): 'LEFT_OUT',
      ('QtWay', 'qa'): 'EDITED', ('QtWay', 'qb'): 'EDITED',
      ('QtWay', 'qc'): 'EDITED',
      ('QtCore', 'q_list_of_numbers'): 'EDITED',
    })

  def test_read_by_hand_refuses_a_line_it_cannot_read(self) -> None:
    """A line with no word EDITED or LEFT_OUT raises."""
    with tempfile.TemporaryDirectory() as folder:
      path = os.path.join(folder, 'by_hand.txt')
      with open(path, 'w') as file:
        file.write('QtCore QString q_string KEPT by hand\n')
      with self.assertRaises(ValueError):
        RetakeExpert.readByHand(path)

  def test_shipped_by_hand_list(self) -> None:
    """The shipped list reads with no stray key."""
    found = RetakeExpert.readByHand(os.path.join(
      REPOSITORY, 'bin', 'dev_tooling', 'by_hand.txt'))
    self.assertNotIn(('QtCore', 'of'), found)
    self.assertNotIn(('QtWaylandCompositor', 'QWaylandTextInputV3,'),
                     found)
    self.assertEqual(
      found[('QtWaylandCompositor', 'q_wayland_input_method_control')],
      'EDITED')
    self.assertEqual(found[('QtCore', 'q_list_of_numbers')], 'EDITED')
    self.assertTrue(all(
      word in ('EDITED', 'LEFT_OUT') for word in found.values()))


class TestRetakeDocstrings(TestCase):
  """Finding 75: what RetakeExpert says it does."""

  def test_did_values_and_removals_are_named(self) -> None:
    """'anew' is named, and the removals are not denied."""
    words = ' '.join(RetakeExpert.retake.__doc__.split())
    self.assertIn("'anew'", words)
    self.assertIn("'drifted'", words)
    whole = ' '.join(RetakeExpert.__doc__.split())
    self.assertNotIn('It never removes anything', whole)
    self.assertIn('ritual_own_', whole)


class _Plain:
  """Anything with the methods given to it."""

  def __init__(self, **methods: Any) -> None:
    """Keeps each method."""
    for name, method in methods.items():
      setattr(self, name, method)


class _RetakeGenerator:
  """A generator of one class, for RetakeExpert."""

  def __init__(self, written: List[Record], keys: List[str] = (),
               cuteBlock: str = '') -> None:
    """Keeps the rituals and the Cute++ class it would write."""
    self.written = (*written,)
    probe = _Plain(findShippedHead=lambda: None,
                   probeText=lambda text: ({}, {}, set()))
    cute = _Plain(
      hasCuteClass=lambda: bool(keys),
      getOverridable=lambda: [dict(key=key) for key in keys],
      writeCuteClass=lambda: cuteBlock, writeOwnClass=lambda owned: '')
    copy = _Plain(getSourceText=lambda: '', getRefusedAsWritten=lambda: '')
    conditions = _Plain(getFileConditions=lambda: ())
    self.experts = {
      ProbeExpert: probe, CuteClassExpert: cute, CopyExpert: copy,
      ConditionExpert: conditions}

  def getExpert(self, cls: type) -> Any:
    """Gives the expert of the test."""
    return self.experts[cls]

  def getFileStem(self) -> str:
    """The stem."""
    return 'q_foo'

  def getPartName(self) -> str:
    """The part."""
    return 'QtFoo'

  def getClassName(self) -> str:
    """The class."""
    return 'QFoo'

  def getCuteClassName(self) -> str:
    """The Cute++ class."""
    return 'CuteQFoo'

  def getWritten(self) -> Tuple[Record, ...]:
    """The rituals."""
    return self.written

  def getClosedRituals(self) -> Tuple[str, ...]:
    """No ritual is out of the public API."""
    return ()

  def getSigils(self) -> Dict[str, List[str]]:
    """The sigil of each ritual."""
    return {plan['ritualName']: plan['sigil'] for plan in self.written}


def _sigilText(sigils: Dict[str, List[str]]) -> str:
  """Gives a sigil file as RitualGenerator writes one."""
  entries = ',\n'.join(
    '    %s: [%s]' % (json.dumps(name), ', '.join(
      json.dumps(word) for word in words))
    for name, words in sigils.items())
  return '{\n  "about": [],\n  "sigils": {\n%s\n  }\n}\n' % entries


def _plan(name: str, kind: str, body: str, takes: str,
          sigil: List[str], passing: Optional[Record] = None,
          comment: str = '') -> Record:
  """Gives the plan of one ritual."""
  text = '\n'.join((
    '//  void QFoo::%s()%s' % (name, comment),
    'extern "C" Q_DECL_EXPORT',
    'void %s(QFoo *self, %s) {' % (name, takes),
    body,
    '}'))
  arguments = []
  if passing is not None:
    arguments.append(dict(name='a', written=passing.pop('written'),
                          passing=passing))
  return dict(ritualName=name, kind=kind, text=text, bare=text,
              arguments=arguments, giving=dict(kind='nothing'),
              sigil=sigil)


class TestRetake(TestCase):
  """Findings 6 (RetakeExpert's half), 27 and 88."""

  def _retake(self, shipped: str, sigils: Dict[str, List[str]],
              generator: _RetakeGenerator,
              byHand: Dict[Tuple[str, str], str]) -> Tuple[Record, str]:
    """Retakes the shipped file in a folder of its own."""
    with tempfile.TemporaryDirectory() as folder:
      with open(os.path.join(folder, 'q_foo.cpp'), 'w') as file:
        file.write(shipped)
      with open(os.path.join(folder, 'q_foo.json'), 'w') as file:
        file.write(_sigilText(sigils))
      expert = _hire(RetakeExpert(), generator)
      done = expert.retake(folder, byHand)
      with open(os.path.join(folder, 'q_foo.cpp')) as file:
        return done, file.read()

  def test_smart_pointer_ritual_written_anew(self) -> None:
    """A shipped ritual taking a shared pointer as the held value did,
    with no guard for no address, is written as SmartPointerExpert
    writes it now, in a file edited by hand."""
    old = _plan('ritual_attach', 'method', '  self->attach(*a);',
                'const std::shared_ptr<QBar> *a',
                ['nothing', 'address', 'address'])
    new = _plan('ritual_attach', 'method',
                '  self->attach(a ? *a : std::shared_ptr<QBar>());',
                'const std::shared_ptr<QBar> *a',
                ['nothing', 'address', 'address'],
                dict(kind='smart', written='std::shared_ptr<QBar>'))
    shipped = '//  Edited by hand.\n#include <QtFoo/qfoo.h>\n\n%s\n' % (
      old['text'],)
    done, after = self._retake(
      shipped, {'ritual_attach': old['sigil']},
      _RetakeGenerator([new]), {('QtFoo', 'q_foo'): 'EDITED'})
    self.assertEqual(done['did'], 'changed')
    self.assertIn('ritual_attach', done['anew'])
    self.assertIn('a ? *a : std::shared_ptr<QBar>()', after)

  def test_smart_pointer_ritual_by_hand_stays(self) -> None:
    """One whose own comment says a hand wrote it stays, named under
    'drifted'."""
    old = _plan('ritual_attach', 'method', '  self->attach(*a);',
                'const std::shared_ptr<QBar> *a',
                ['nothing', 'address', 'address'],
                comment='\n//  Rewritten by hand on 2026-12-12.')
    new = _plan('ritual_attach', 'method',
                '  self->attach(a ? *a : std::shared_ptr<QBar>());',
                'const std::shared_ptr<QBar> *a',
                ['nothing', 'address', 'address'],
                dict(kind='smart', written='std::shared_ptr<QBar>'))
    shipped = '//  Edited by hand.\n#include <QtFoo/qfoo.h>\n\n%s\n' % (
      old['text'],)
    done, after = self._retake(
      shipped, {'ritual_attach': old['sigil']},
      _RetakeGenerator([new]), {('QtFoo', 'q_foo'): 'EDITED'})
    self.assertEqual(after, shipped)
    self.assertEqual(done['drifted'], ['ritual_attach'])

  def test_enum_by_reference_written_anew(self) -> None:
    """A ritual taking 'const E &', which took its address before
    EnumExpert took it as the number, is written anew with its
    sigil."""
    old = _plan('ritual_lang', 'method', '  self->lang(*a);',
                'const QFoo::E *a', ['nothing', 'address', 'address'])
    new = _plan('ritual_lang', 'method', '  self->lang(a);',
                'QFoo::E a', ['nothing', 'address', 'int'],
                dict(kind='enum', word='int', written='const QFoo::E &'))
    shipped = '//  Edited by hand.\n#include <QtFoo/qfoo.h>\n\n%s\n' % (
      old['text'],)
    with tempfile.TemporaryDirectory() as folder:
      with open(os.path.join(folder, 'q_foo.cpp'), 'w') as file:
        file.write(shipped)
      with open(os.path.join(folder, 'q_foo.json'), 'w') as file:
        file.write(_sigilText({'ritual_lang': old['sigil']}))
      expert = _hire(RetakeExpert(), _RetakeGenerator([new]))
      done = expert.retake(folder, {('QtFoo', 'q_foo'): 'EDITED'})
      with open(os.path.join(folder, 'q_foo.json')) as file:
        sigils = json.load(file)['sigils']
    self.assertEqual(done['did'], 'changed')
    self.assertEqual(sigils['ritual_lang'], ['nothing', 'address', 'int'])

  def test_ritual_by_hand_as_written_now_is_not_drifted(self) -> None:
    """One a hand rewrote to RitualGenerator's code stays, named
    nowhere."""
    old = _plan('ritual_attach', 'method',
                '  self->attach(a ? *a : std::shared_ptr<QBar>());',
                'const std::shared_ptr<QBar> *a',
                ['nothing', 'address', 'address'],
                comment='\n//  Rewritten by hand on 2026-12-12.')
    new = _plan('ritual_attach', 'method',
                '  self->attach(a ? *a : std::shared_ptr<QBar>());',
                'const std::shared_ptr<QBar> *a',
                ['nothing', 'address', 'address'],
                dict(kind='smart', written='std::shared_ptr<QBar>'))
    shipped = '//  Edited by hand.\n#include <QtFoo/qfoo.h>\n\n%s\n' % (
      old['text'],)
    done, after = self._retake(
      shipped, {'ritual_attach': old['sigil']},
      _RetakeGenerator([new]), {('QtFoo', 'q_foo'): 'EDITED'})
    self.assertEqual(after, shipped)
    self.assertEqual(done['did'], 'same')
    self.assertNotIn('drifted', done)

  def test_sigil_drift_is_named(self) -> None:
    """A ritual whose sigil RitualGenerator writes otherwise now, of
    no kind written anew, stays and is named under 'drifted'."""
    old = _plan('ritual_n', 'method', '  self->n(a);', 'int a',
                ['nothing', 'address', 'int'])
    new = _plan('ritual_n', 'method', '  self->n(a);', 'long long a',
                ['nothing', 'address', 'long long'],
                dict(kind='number', word='long long', written='qint64'))
    shipped = '//  Edited by hand.\n#include <QtFoo/qfoo.h>\n\n%s\n' % (
      old['text'],)
    done, after = self._retake(
      shipped, {'ritual_n': old['sigil']}, _RetakeGenerator([new]),
      {('QtFoo', 'q_foo'): 'EDITED'})
    self.assertEqual(after, shipped)
    self.assertEqual(done['drifted'], ['ritual_n'])

  def test_cute_class_of_a_hand_file_stays(self) -> None:
    """Finding 88: the Cute++ class of a file edited by hand is not
    written anew when it would take more functions over."""
    opening = '//  A QFoo that Python can take functions over in.'

    def block(keys: List[str], extra: str) -> str:
      """The Cute++ class taking over the functions of the keys."""
      lines = [opening, 'class CuteQFoo : public QFoo {', 'public:']
      for key in keys:
        lines.append('  if (!std::strcmp(key, "%s")) return true;' % key)
      lines.append(extra)
      lines.append('};')
      return '\n'.join(lines)

    ritual = _plan('ritual_n', 'method', '  self->n(a);', 'int a',
                   ['nothing', 'address', 'int'])
    shipped = '%s\n\n%s\n\n%s\n' % (
      '//  Edited by hand.\n#include <QtFoo/qfoo.h>',
      block(['k1'], '  //  HAND FIX'), ritual['text'])
    generator = _RetakeGenerator(
      [ritual], keys=['k1', 'k2'], cuteBlock=block(['k1', 'k2'], ''))
    done, after = self._retake(
      shipped, {'ritual_n': ritual['sigil']}, generator,
      {('QtFoo', 'q_foo'): 'EDITED'})
    self.assertIn('HAND FIX', after)
    self.assertEqual(after, shipped)
    self.assertEqual(done['did'], 'kept')
    self.assertEqual(done['keysLeft'], ['k2'])
    self.assertNotIn('keys', done)


def _smartPlan(function: str, name: str, takes: List[Tuple[str, str]],
               gives: str, opening: str, called: str,
               handed: str) -> Record:
  """Gives the plan of a ritual as RitualGenerator writes it, its text
  by RitualFileExpert."""
  plan = dict(ritualName=name, function=function, takes=takes,
              gives=gives, kind='method', giving=dict(kind='nothing'),
              arguments=[dict(name=takes[-1][0], written='',
                              passing=dict(kind='smart'))])
  body = RitualFileExpert.writeBody(opening, called, [handed], ');')
  plan['bare'] = RitualFileExpert().writeRitual(plan, body)
  plan['text'] = plan['bare']
  return plan


class TestRetakeShipped(TestCase):
  """Finding 6, RetakeExpert's half, on the shipped files."""

  def _shipped(self, part: str, stem: str) -> str:
    """The text of a shipped ritual file."""
    path = os.path.join(REPOSITORY, 'src', 'cutienator', 'occult',
                        'rituals', '%sRituals' % part, '%s.cpp' % stem)
    with open(path) as file:
      return file.read()

  def test_rituals_rewritten_by_hand_stay_unnamed(self) -> None:
    """The rituals of 'addDependency' and 'setRootEntity', rewritten by
    hand on 2026-12-12 as SmartPointerExpert writes them, stay, and
    are not named as drifted: their code is RitualGenerator's."""
    job = 'Qt3DCore::QAspectJob'
    weak = 'QWeakPointer<%s>' % job
    plan = _smartPlan(
      'void Qt3DCore::QAspectJob::addDependency(QWeakPointer<QAspectJob> '
      'dependency)',
      'ritual_ZN8Qt3DCore10QAspectJob13addDependencyE12QWeakPointerIS0_E',
      [('self', '%s *' % job),
       ('dependency', 'const QSharedPointer<%s> *' % job)],
      'void', '', 'self->addDependency',
      'dependency ? %s(*dependency) : %s()' % (weak, weak))
    text = self._shipped('Qt3DCore', 'qt3_d_core__q_aspect_job')
    name, path = plan['ritualName'], 'q_aspect_job.cpp'
    self.assertFalse(RetakeExpert.isSameRitual(
      text, name, plan['bare'], path))
    self.assertTrue(RetakeExpert.isRitualByHand(text, name, path))
    self.assertTrue(RetakeExpert.isSameCode(text, name, plan['bare'], path))
    entity = 'QSharedPointer<Qt3DCore::QEntity>'
    plan = _smartPlan(
      'void Qt3DCore::QAspectEngine::setRootEntity(QEntityPtr root)',
      'ritual_ZN8Qt3DCore13QAspectEngine13setRootEntityE14QSharedPointer'
      'INS_7QEntityEE',
      [('self', 'Qt3DCore::QAspectEngine *'),
       ('root', 'const %s *' % entity)],
      'void', '', 'self->setRootEntity',
      'root ? *root : %s()' % entity)
    text = self._shipped('Qt3DCore', 'qt3_d_core__q_aspect_engine')
    name = plan['ritualName']
    self.assertTrue(RetakeExpert.isRitualByHand(text, name, path))
    self.assertTrue(RetakeExpert.isSameCode(text, name, plan['bare'], path))

  def test_unguarded_ritual_gets_the_guard(self) -> None:
    """The ritual of 'attachChannel', which reads through the address
    with no guard (finding 28), is no hand's and is written anew."""
    channel = 'std::shared_ptr<QAbstractGrpcChannel>'
    plan = _smartPlan(
      'bool QGrpcClientBase::attachChannel(%s channel)' % channel,
      'ritual_ZN15QGrpcClientBase13attachChannelESt10shared_ptrI20'
      'QAbstractGrpcChannelE',
      [('self', 'QGrpcClientBase *'), ('channel', 'const %s *' % channel)],
      'bool', 'return ', 'self->attachChannel',
      'channel ? *channel : %s()' % channel)
    text = self._shipped('QtGrpc', 'q_grpc_client_base')
    name, path = plan['ritualName'], 'q_grpc_client_base.cpp'
    self.assertTrue(RetakeExpert.usesNewKind(plan))
    self.assertFalse(RetakeExpert.isSameRitual(
      text, name, plan['bare'], path))
    self.assertFalse(RetakeExpert.isRitualByHand(text, name, path))
    after = RetakeExpert.replaceRitual(text, name, plan['bare'], path)
    self.assertIn(
      'return self->attachChannel( channel ? *channel : %s());' % channel,
      ' '.join(after.split()))
    self.assertNotIn('attachChannel(*channel)', after)
    self.assertEqual(after.replace(plan['bare'], ''),
                     text.replace(text[slice(*RetakeExpert.findRitual(
                       text, name, path))], ''))


class _ProbeGenerator:
  """A generator whose ritual file is the rituals, for ProbeExpert and
  CopyExpert."""

  def __init__(self, count: int, head: str = '',
               marked: bool = False) -> None:
    """Keeps a ritual for each number."""
    self.head = head or '//  Head.\n#include <QtFoo/qfoo.h>'
    self.plans = [
      dict(ritualName='ritual_r%d' % index, kind='method',
           function='void QFoo::r%d()' % index, conditions=(),
           text=_ritualText('ritual_r%d' % index))
      for index in range(count)]
    self.dropped = _Plain(forgetDrops=lambda written: None,
                          forgetHelpers=lambda written: None)
    call = _Plain(isMarkedForExport=lambda name: marked)
    self.reach = [call, None, None]
    self.experts = {HeldValueExpert: self.dropped,
                    SmartPointerExpert: self.dropped, CallExpert: call}
    self.source = _Plain(getSourceFolder=lambda: '/nowhere')
    self.tree = _Plain(getSourceReader=lambda: self.source)
    self.reader = _Plain(hasPrivate=lambda: False)

  def getWritten(self) -> Tuple[Record, ...]:
    """Settled already."""
    return (*self.plans,)

  def getRitualTextOf(self, written: List[Record],
                      unwritten: List[Tuple[str, str]]) -> str:
    """The head, then each ritual."""
    return '\n\n'.join((self.head, *(p['text'] for p in written))) + '\n'

  def getExpert(self, cls: type) -> Any:
    """Gives the expert of the test."""
    return self.experts[cls]

  def getClassName(self) -> str:
    """The class."""
    return 'QFoo'

  def getPartName(self) -> str:
    """The part."""
    return 'QtFoo'

  def getFileStem(self) -> str:
    """The stem."""
    return 'q_foo'

  def getDependencyTree(self) -> Any:
    """A tree with a source reader."""
    return self.tree

  def _readRecord(self, className: str) -> Record:
    """A class with no member."""
    return dict(inner=[])

  def getReachExperts(self) -> List[Any]:
    """CallExpert, MetaExpert, CopyExpert."""
    return self.reach

  def getHeaderReader(self) -> Any:
    """A part with no private headers."""
    return self.reader


def _refusing(lineOf: Any) -> Any:
  """Gives a probe refusing the line 'lineOf' finds in the text."""

  def probeText(text: str) -> Tuple[Dict[int, str], Dict, set]:
    """Refuses the line, while there is one."""
    number = lineOf(text.split('\n'))
    if number is None:
      return {}, {}, set()
    return {number: 'error here'}, {}, set()

  return probeText


class TestProbeSettle(TestCase):
  """Findings 44 and 99, ProbeExpert's part."""

  def test_error_in_own_code_drops_no_ritual(self) -> None:
    """An error in the Cute++ class drops nothing as code the compiler
    writes itself, and is kept for the tester."""
    head = '\n'.join((
      '//  Head.', '#include <QtFoo/qfoo.h>', '',
      'class CuteQFoo : public QFoo {', '  QBar bar() override {',
      '    return QBar();', '  }', '};'))
    generator = _ProbeGenerator(3, head)
    generator.plans.append(dict(
      ritualName='ritual_copy', kind='constructor', madeByCompiler=True,
      arguments=[dict()], function='QFoo::QFoo(const QFoo &)',
      conditions=(), text=_ritualText('ritual_copy')))
    probe = _hire(ProbeExpert(), generator)
    probe.probeText = _refusing(
      lambda lines: lines.index('    return QBar();') + 1)
    written, unwritten = [*generator.plans], []
    probe.settle(written, unwritten)
    self.assertEqual(len(written), 4)
    self.assertEqual(unwritten, [])
    self.assertIn('error here', probe.getRefusedAsWritten())

  def test_error_in_a_header_drops_what_the_compiler_writes(self) -> None:
    """An error the compiler notes at a line pulling a header in takes
    out what the compiler writes itself, as before."""
    generator = _ProbeGenerator(2)
    generator.plans.append(dict(
      ritualName='ritual_copy', kind='constructor', madeByCompiler=True,
      arguments=[dict()], function='QFoo::QFoo(const QFoo &)',
      conditions=(), text=_ritualText('ritual_copy')))
    probe = _hire(ProbeExpert(), generator)
    probe.probeText = _refusing(
      lambda lines: 2 if any('ritual_copy' in one for one in lines)
      else None)
    written, unwritten = [*generator.plans], []
    probe.settle(written, unwritten)
    self.assertEqual(
      [p['ritualName'] for p in written], ['ritual_r0', 'ritual_r1'])
    self.assertEqual(len(unwritten), 1)
    self.assertEqual(probe.getRefusedAsWritten(), '')

  def test_rounds_run_out_loudly(self) -> None:
    """Refusals left when the rounds run out raise."""
    generator = _ProbeGenerator(30)
    probe = _hire(ProbeExpert(), generator)

    def first(lines: List[str]) -> Optional[int]:
      """The head line of the first ritual."""
      for number, line in enumerate(lines, 1):
        if line.startswith('void ritual_'):
          return number
      return None

    probe.probeText = _refusing(first)
    written, unwritten = [*generator.plans], []
    with self.assertRaises(RuntimeError):
      probe.settle(written, unwritten)


class TestCopySettle(TestCase):
  """Finding 99, CopyExpert's part."""

  def _copy(self, generator: _ProbeGenerator, lineOf: Any) -> Any:
    """Gives CopyExpert and ProbeExpert working for the generator."""
    probe = _hire(ProbeExpert(), generator)
    probe.probeText = _refusing(lineOf)
    copy = _hire(CopyExpert(), generator)
    generator.experts[ProbeExpert] = probe
    generator.reach[2] = copy
    return copy

  def test_rounds_run_out_loudly(self) -> None:
    """Refusals left when the 60 rounds run out raise."""
    generator = _ProbeGenerator(70)

    def first(lines: List[str]) -> Optional[int]:
      """The head line of the first ritual."""
      for number, line in enumerate(lines, 1):
        if line.startswith('void ritual_'):
          return number
      return None

    copy = self._copy(generator, first)
    written, unwritten = [*generator.plans], []
    with self.assertRaises(RuntimeError):
      copy.settle(written, unwritten)

  def test_refused_text_kept_is_recorded(self) -> None:
    """The file kept as written though the compiler refuses it says
    so."""
    generator = _ProbeGenerator(2, marked=True)
    generator.plans.append(dict(
      ritualName='ritual_copy', kind='constructor', madeByCompiler=True,
      arguments=[dict()], function='QFoo::QFoo(const QFoo &)',
      conditions=(), text=_ritualText('ritual_copy')))
    copy = self._copy(generator, lambda lines: 1)
    written, unwritten = [*generator.plans], []
    copy.settle(written, unwritten)
    self.assertEqual(len(written), 3)
    self.assertIn('error here', copy.getRefusedAsWritten())


class TestLicenseOrder(TestCase):
  """Finding 100: the order of the licenses of code taken."""

  def test_order_is_that_of_the_code(self) -> None:
    """The licenses come in the order of the files of the code, in any
    process."""
    script = textwrap.dedent("""\
      import os, sys
      folder, tooling = sys.argv[1:3]
      sys.path.insert(0, tooling)
      from dev_tooling.ritual_experts import CopyExpert
      taken = []
      for index, name in enumerate('abcdef'):
        path = os.path.join(folder, '%s.cpp' % name)
        with open(path, 'w') as file:
          file.write('// SPDX-License-Identifier: License-%s\\n' % name)
          file.write('void %s() {}\\n' % name)
        taken.append((name, dict(path=path, line=2, includes=[],
                                 text='void %s() {}' % name,
                                 function=True)))
      tree = type('T', (), dict(getSourceReader=lambda self: type(
          'S', (), dict(getSourceFolder=lambda self: folder))()))()
      generator = type('G', (), dict(
          getDependencyTree=lambda self: tree))()
      copy = CopyExpert()
      copy.__ritual_generator__ = generator
      copy._keepSource(taken, set(), '//  ' + '-' * 71)
      text = copy.getSourceText()
      print(','.join(
          line.split('License-')[1] for line in text.split('\\n')
          if 'License-' in line))
      """)
    env = dict(os.environ)
    seen = set()
    with tempfile.TemporaryDirectory() as folder:
      for seed in range(8):
        env['PYTHONHASHSEED'] = str(seed)
        done = subprocess.run(
          [sys.executable, '-B', '-c', script, folder, BIN], env=env,
          stdout=subprocess.PIPE, stderr=subprocess.PIPE,
          universal_newlines=True)
        self.assertEqual(done.returncode, 0, done.stderr)
        seen.add(done.stdout.strip())
    self.assertEqual(seen, {'a,b,c,d,e,f'})


class TestRepairEnumConst(TestCase):
  """Repair of 2026-12-12, finding 27's nit: an enum given back as
  'const E', by value."""

  def test_hand_back_names_the_bare_enum(self) -> None:
    """The sigil's third word is the enum's name, as handOver's is."""
    generator = _Tables(
      enums=frozenset({'QLocale::Language'}),
      enumTypes={'QLocale::Language': ('ushort', 'unsigned short')},
      followed={'ushort': 'unsigned short'})
    expert = _hire(EnumExpert(), generator)
    written = 'const QLocale::Language'
    passing = expert.findPassing(written, written)
    back = expert.handBack(written, passing)
    self.assertEqual(back[1], ('int', 'enum', 'QLocale::Language'))
    self.assertEqual(
      back[2], 'static_cast<QLocale::Language>(cuteGiven)')
    handed = expert.handOver('language', written, passing)
    self.assertEqual(handed[2][2], back[1][2])


class TestRepairRitualGeneratorDocstrings(TestCase):
  """Repair of 2026-12-12, finding 75's leftover: what RitualGenerator
  says of 'retake'."""

  def test_retake_touches_files_and_names_anew(self) -> None:
    """The class does not say only 'write' touches a file, and
    'retake' names every 'did'."""
    from dev_tooling import RitualGenerator
    whole = ' '.join(RitualGenerator.__doc__.split())
    self.assertNotIn("Only 'write' touches a file", whole)
    self.assertIn("'retake'", whole)
    said = ' '.join(RitualGenerator.retake.__doc__.split())
    for did in ('new', 'anew', 'changed', 'same', 'kept', 'skipped'):
      self.assertIn("'%s'" % did, said)
    self.assertIn("'keysLeft'", said)
    self.assertIn("'drifted'", said)


class TestRepairKeysLeft(TestCase):
  """Repair of 2026-12-12, finding 75's nit: the take keys a Cute++
  class of a file edited by hand does not get are 'keysLeft', never
  'keys', which names keys taken over."""

  opening = '//  A QFoo that Python can take functions over in.'

  def _block(self, keys: List[str], extra: str) -> str:
    """The Cute++ class taking over the functions of the keys."""
    lines = [self.opening, 'class CuteQFoo : public QFoo {', 'public:']
    for key in keys:
      lines.append('  if (!std::strcmp(key, "%s")) return true;' % key)
    lines.append(extra)
    lines.append('};')
    return '\n'.join(lines)

  def _retake(self, plans: List[Record], shipped: str,
              sigils: Dict[str, List[str]]) -> Tuple[Record, str]:
    """Retakes the shipped file edited by hand."""
    generator = _RetakeGenerator(
      plans, keys=['k1', 'k2'], cuteBlock=self._block(['k1', 'k2'], ''))
    with tempfile.TemporaryDirectory() as folder:
      with open(os.path.join(folder, 'q_foo.cpp'), 'w') as file:
        file.write(shipped)
      with open(os.path.join(folder, 'q_foo.json'), 'w') as file:
        file.write(_sigilText(sigils))
      expert = _hire(RetakeExpert(), generator)
      #  No header folder here: the list ritual of the test needs no
      #  line pulling a file in.
      expert._findIncludes = lambda text, added: []
      done = expert.retake(folder, {('QtFoo', 'q_foo'): 'EDITED'})
      with open(os.path.join(folder, 'q_foo.cpp')) as file:
        return done, file.read()

  def test_kept(self) -> None:
    """Nothing else to bring: 'kept', the keys under 'keysLeft'."""
    ritual = _plan('ritual_n', 'method', '  self->n(a);', 'int a',
                   ['nothing', 'address', 'int'])
    shipped = '%s\n\n%s\n\n%s\n' % (
      '//  Edited by hand.\n#include <QtFoo/qfoo.h>',
      self._block(['k1'], '  //  HAND FIX'), ritual['text'])
    done, after = self._retake(
      [ritual], shipped, {'ritual_n': ritual['sigil']})
    self.assertEqual(after, shipped)
    self.assertEqual(done['did'], 'kept')
    self.assertEqual(done['keysLeft'], ['k2'])
    self.assertNotIn('keys', done)

  def test_changed(self) -> None:
    """A list ritual brought in: 'changed', with no key under 'keys'
    and the hand's Cute++ class whole."""
    ritual = _plan('ritual_n', 'method', '  self->n(a);', 'int a',
                   ['nothing', 'address', 'int'])
    listed = _plan('ritual_list_make', 'list', '  return;', 'int a',
                   ['nothing', 'address', 'int'])
    listed['needs'] = ()
    shipped = '%s\n\n%s\n\n%s\n' % (
      '//  Edited by hand.\n#include <QtFoo/qfoo.h>',
      self._block(['k1'], '  //  HAND FIX'), ritual['text'])
    done, after = self._retake(
      [ritual, listed], shipped, {'ritual_n': ritual['sigil']})
    self.assertEqual(done['did'], 'changed')
    self.assertEqual(done['keys'], [])
    self.assertEqual(done['keysLeft'], ['k2'])
    self.assertEqual(done['added'], ['ritual_list_make'])
    self.assertIn('HAND FIX', after)
    self.assertIn(shipped.rstrip('\n'), after)


class TestRepairRitualByHandInBody(TestCase):
  """Repair of 2026-12-12, finding 6's nit: a note 'by hand' inside
  the body of a ritual."""

  def test_note_in_the_body_counts(self) -> None:
    """An indented comment saying 'by hand' marks the ritual."""
    text = '\n'.join((
      '#include <QtFoo/qfoo.h>', '',
      '//  void QFoo::a()', 'extern "C" Q_DECL_EXPORT',
      'void ritual_a(QFoo *self) {',
      '  //  The root, written by hand on 2026-12-10.',
      '  self->a();', '}', '',
      '//  void QFoo::b()', 'extern "C" Q_DECL_EXPORT',
      'void ritual_b(QFoo *self) {', '  self->b();', '}', ''))
    self.assertTrue(RetakeExpert.isRitualByHand(text, 'ritual_a', 'f'))
    self.assertFalse(RetakeExpert.isRitualByHand(text, 'ritual_b', 'f'))

  def test_shipped_notes_in_bodies(self) -> None:
    """The shipped rituals the verifier named, whose note is in the
    body."""
    folder = os.path.join(
      REPOSITORY, 'src', 'cutienator', 'occult', 'rituals')
    for part, stem, function in (
        ('Qt3DRender', 'qt3_d_render__q_texture_image', 'dataGenerator'),
        ('Qt3DRender', 'qt3_d_render__q_painted_texture_image',
         'dataGenerator'),
        ('QtGrpc', 'q_grpc_http2_channel', 'serializer')):
      path = os.path.join(folder, '%sRituals' % part, '%s.cpp' % stem)
      with open(path) as file:
        text = file.read()
      with open(path[:-4] + '.json') as file:
        names = [
          name for name in json.load(file)['sigils']
          if function in name]
      self.assertTrue(names, stem)
      self.assertTrue(any(
        RetakeExpert.isRitualByHand(text, name, path) for name in names),
        stem)


class TestRepairFindRitualAtTypeLine(TestCase):
  """Repair of 2026-12-12, finding 89's nit: a ritual written by hand
  with the type it gives on a line of its own."""

  def test_every_line_is_its_own(self) -> None:
    """Comment, 'extern' line, type line, name line and body."""
    lines = [
      '#include <QtCore/qhash.h>', '',
      '//  QHash<int, int>: QHash()', 'extern "C" Q_DECL_EXPORT',
      'QHash<int, int> *', 'ritual_cute_hash_make() {',
      '  return new QHash<int, int>();', '}', '',
      '//  QHash<int, int>: size() const', 'extern "C" Q_DECL_EXPORT',
      'long long', 'ritual_cute_hash_size(', '    QHash<int, int> *self) {',
      '  return self->size();', '}', '',
      '//  void QFoo::a()', 'extern "C" Q_DECL_EXPORT',
      'void ritual_a(QFoo *self) {', '  self->a();', '}', '']
    at = RitualFileExpert.findRitualAt
    for number in range(3, 9):
      self.assertEqual(
        at(lines, number), 'ritual_cute_hash_make', lines[number - 1])
    for number in range(10, 17):
      self.assertEqual(
        at(lines, number), 'ritual_cute_hash_size', lines[number - 1])
    for number in range(18, 23):
      self.assertEqual(at(lines, number), 'ritual_a', lines[number - 1])
    for number in (1, 2, 9, 17):
      self.assertEqual(at(lines, number), '', lines[number - 1])


class _ForwardingGenerator(_ProbeGenerator):
  """A generator whose Cute++ class hands on the constructor of QFoo
  taking a QFoo, as CuteClassExpert writes it, where a constructor
  ritual makes a QFoo so, or where QFoo is copyable."""

  copyable = False

  def getRitualTextOf(self, written: List[Record],
                      unwritten: List[Tuple[str, str]]) -> str:
    """The head, the Cute++ class, then each ritual."""
    cute = [
      '//  A QFoo that Python can take functions over in.',
      'class CuteQFoo : public QFoo {', 'public:', '  using QFoo::QFoo;']
    forwarded = ['const QFoo &'] if self.copyable else []
    for plan in written:
      arguments = plan.get('arguments', ())[plan.get('placed', 0):]
      if plan['kind'] != 'constructor' or len(arguments) != 1:
        continue
      if arguments[0]['passing']['kind'] not in ('reference', 'moved'):
        continue
      if arguments[0]['written'] not in forwarded:
        forwarded.append(arguments[0]['written'])
    for one in forwarded:
      handed = 'std::move(other)' if one.endswith('&&') else 'other'
      cute.append('  CuteQFoo(%s other) : QFoo(%s) {}' % (one, handed))
    cute.append('};')
    return '\n\n'.join((
      self.head, '\n'.join(cute), *(p['text'] for p in written))) + '\n'


class TestRepairProbeForwarded(TestCase):
  """Repair of 2026-12-12, finding 44's regression risk: the Cute++
  class hands on a constructor only because a ritual asks for it."""

  def _settle(self, copyable: bool) -> Tuple[Any, List[Record],
                                             List[Tuple[str, str]]]:
    """Settles three rituals and one making a QFoo of a QFoo, the
    compiler refusing the line handing that constructor on."""
    generator = _ForwardingGenerator(3)
    generator.copyable = copyable
    generator.plans.append(dict(
      ritualName='ritual_copy', kind='constructor', madeByCompiler=True,
      arguments=[dict(name='other', written='const QFoo &',
                      passing=dict(kind='reference'))],
      function='QFoo::QFoo(const QFoo &)', conditions=(),
      text=_ritualText('ritual_copy')))
    probe = _hire(ProbeExpert(), generator)

    def lineOf(lines: List[str]) -> Optional[int]:
      """The line handing the copy constructor on."""
      for number, line in enumerate(lines, 1):
        if line.startswith('  CuteQFoo(const QFoo & other)'):
          return number
      return None

    probe.probeText = _refusing(lineOf)
    written, unwritten = [*generator.plans], []
    probe.settle(written, unwritten)
    return probe, written, unwritten

  def test_ritual_asking_for_it_goes(self) -> None:
    """The constructor ritual goes, with what the compiler said, and
    the file is taken."""
    probe, written, unwritten = self._settle(False)
    self.assertEqual([p['ritualName'] for p in written],
                     ['ritual_r0', 'ritual_r1', 'ritual_r2'])
    self.assertEqual(len(unwritten), 1)
    self.assertEqual(unwritten[0][0], 'QFoo::QFoo(const QFoo &)')
    self.assertIn('error here', unwritten[0][1])
    self.assertEqual(probe.getRefusedAsWritten(), '')

  def test_line_of_a_copyable_class_is_recorded(self) -> None:
    """Where the class's own copying writes the line, the ritual goes
    and the refusal left is recorded; no other ritual goes."""
    probe, written, unwritten = self._settle(True)
    self.assertEqual([p['ritualName'] for p in written],
                     ['ritual_r0', 'ritual_r1', 'ritual_r2'])
    self.assertEqual(len(unwritten), 1)
    self.assertIn('error here', probe.getRefusedAsWritten())


if __name__ == '__main__':
  main()
