"""
TestRitualPlaces tests how the name C++ gives a function is read off the name
of its ritual. 'c++filt' reads each name here as the declaration beside it
(looked up on 2026-12-25).
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import tempfile
from unittest.mock import patch

from worktoy.work_test import BaseTest

from cutienator.occult._ritual_places import RitualPlaces

#  The name, the class of the function and the types it takes; behind them
#  the declaration in C++.
NAMES = (
    ('_ZN11QThreadPool5startEP9QRunnablei', 'QThreadPool',
     ('QRunnable*', 'int')),  # QThreadPool::start(QRunnable *, int)
    ('_Z1fv', '', ()),  # void f()
    ('_Z1fPFidcE', '', ('int (double, char)*',)),  # f(int (*)(double, char))
    ('_Z1fPDoFvvE', '', ('void (void)*',)),  # f(void (*)() noexcept)
    ('_Z1fRA3_i', '', ('int [3]&',)),  # f(int (&)[3])
    ('_Z1fM1Ai', '', ('int A::*',)),  # f(int A::*)
    ('_Z1fSsi', '', ('std::string', 'int')),  # f(std::string, int)
    ('_Z1fSaIcE', '', ('std::allocator<char>',)),  # f(std::allocator<char>)
    ('_Z1fSt4pairIiiES0_', '',  # f(std::pair<int, int>, the same)
     ('std::pair<int, int>', 'std::pair<int, int>')),
    #  f(std::chrono::duration<long, std::ratio<1, 1000>>)
    ('_Z1fNSt6chrono8durationIlSt5ratioILl1ELl1000EEEE', '',
     ('std::chrono::duration<long, std::ratio<(long)1, (long)1000>>',)),
    ('_Z4flagILb1EEvi', '', ('int',)),  # template<bool> void flag(int)
    ('_Z4takeIiEvT_', '', ('int',)),  # template<class T> void take(T)
    #  template<class... T> pack(T...)
    ('_Z4packIJidEEvDpT_', '', ('int...',)),
    #  template<class T> inner(typename T::Type)
    ('_Z5innerI1AEvNT_4TypeE', '', ('A::Type',)),
    ('_ZN1A4takeIiEEvT_', 'A', ('int',)),  # template<class T> A::take(T)
    ('_ZN1AcvbEv', 'A', ()),  # A::operator bool()
    ('_Zli3_abPKcm', '', ('char const*', 'unsigned long')),  # operator""_ab
    ('_ZeqRK1AS1_', '', ('A const&', 'A const&')),  # operator==(A, A)
    ('_ZSt4swapIiEvRT_S1_', '', ('int&', 'int&')),  # std::swap(int &, int &)
    ('_Z1fDn', '', ('std::nullptr_t',)),  # f(std::nullptr_t)
)


class TestRitualPlaces(BaseTest):
  """Tests of 'RitualPlaces'."""

  def test_names(self) -> None:
    """Each sort of type C++ has a letter for."""
    for name, owner, types in NAMES:
      with self.subTest(name=name):
        found = RitualPlaces.typesOf('ritual%s' % name)
        self.assertEqual(found, (owner, types))
        self.assertIs(RitualPlaces.typesOf('ritual%s' % name), found)

  def test_names_that_are_none(self) -> None:
    """Nothing is guessed of a name that ends early, names a type by a place
    that is not there, or has a letter C++ has not."""
    for name in ('Z1fPi1', 'ZN11QThr', 'Z1fS5_', 'Z1fT3_', 'Z1fDz', 'Z1fQ',
                 'ZA_x', 'Z1fA3', 'ZN1A'):
      with self.subTest(name=name):
        self.assertIsNone(RitualPlaces.typesOf('ritual_%s' % name))
        self.assertIsNone(RitualPlaces.classAt('ritual_%s' % name, 0, 1))
    self.assertIsNone(RitualPlaces.typesOf('ritual_cute_note_kept'))

  def test_class_at_a_place(self) -> None:
    """The class at a place, the object the function is called on first,
    without what says that it is an address."""
    name = 'ritual_ZN11QThreadPool5startEP9QRunnablei'
    at = RitualPlaces.classAt
    self.assertEqual([at(name, place, 3) for place in range(3)],
                     ['QThreadPool', 'QRunnable', 'int'])
    self.assertEqual(at(name, 0, 2), 'QRunnable')
    self.assertIsNone(at(name, 0, 5))

  def test_declared_in_a_file(self) -> None:
    """A ritual written by hand says what it takes in its ritual file; one
    with no file, or that is not in it, says nothing."""
    text = ('extern "C" Q_DECL_EXPORT\nvoid ritual_cute_set(\n'
            '    const QAction *self, QMap<int, QString> &held, int n) {\n'
            '}\n')
    folder = tempfile.mkdtemp()
    path = os.path.join(folder, 'own.cpp')
    with open(path, 'w', encoding='utf-8') as file:
      file.write(text)
    at = RitualPlaces.declaredAt
    with patch.dict(RitualPlaces.__declared_types__, clear=True):
      self.assertEqual(at(path, 'ritual_cute_set', 0, 3), 'QAction')
      self.assertEqual(
          at(path, 'ritual_cute_set', 1, 3), 'QMap<int, QString>')
      self.assertEqual(at(path, 'ritual_cute_set', 2, 3), 'int')
      self.assertIsNone(at(path, 'ritual_cute_set', 0, 2))
      self.assertIsNone(at(path, 'ritual_cute_other', 0, 1))
      self.assertIsNone(at(
          os.path.join(folder, 'none.cpp'), 'ritual_cute_set', 0, 3))
    os.remove(path)
    os.rmdir(folder)
