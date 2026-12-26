"""
'compiled' makes a library of a few lines of C++, for the tests of what a
program gets from C++ alone: an object of a class that only C++ can write,
or a value only C++ can make. It needs what Summon needs, the compiler and
Qt's headers, and a test is skipped where they are not there.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import os
import shutil
import subprocess
import sys
from typing import List
from unittest import SkipTest

from cutienator.occult import Rituals


def compiled(text: str, folder: str, *parts: str) -> ctypes.CDLL:
  """
  Compiles a text of C++, joins it to Qt, and loads it into this program.

  Parameters
  ----------

  text : str
    The text. What Python is to call stands in it as
    'extern "C" Q_DECL_EXPORT'.

  folder : str
    An empty folder that is there for as long as the library is used.

  *parts : str
    The packages of Qt it uses, the first with the headers of all.

  Raises
  ------

  SkipTest
    There is no compiler here, or no header of Qt.

  AssertionError
    They are there, and the text is refused.
  """
  if not sys.platform.startswith('linux') or not shutil.which('clang++'):
    raise SkipTest('no C++ is compiled here')
  summon = Rituals.createPartSummon(parts[0])
  headers = os.path.join(summon.getQtHeaderFolder(), parts[0])
  if not os.path.isdir(headers):
    raise SkipTest("Qt's headers are not here")
  source, made, whole = [os.path.join(folder, 'twin' + ending)
                         for ending in ('.cpp', '.o', '.so')]
  with open(source, 'w', encoding='utf-8') as file:
    file.write(text)
  command = [*summon._getCompileCommand(source, made, 'c++17')]
  if '-include-pch' in command:
    at = command.index('-include-pch')
    del command[at:at + 2]
  libraries = []  # type: List[str]
  for part in (*parts, 'QtCore'):
    libraries.extend(
        each for each in Rituals.getPartSharedObjects(part)
        if each not in libraries)
  for words in (command, [
      'clang++', '-shared', made, '-o', whole,
      '-Wl,-rpath,%s' % summon.getQtSharedObjectFolder(), *libraries]):
    ran = subprocess.run(
        words, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if ran.returncode:
      raise AssertionError(ran.stdout.decode(errors='replace')[-2000:])
  return ctypes.CDLL(whole)
