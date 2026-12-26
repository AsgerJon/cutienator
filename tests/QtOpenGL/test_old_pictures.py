"""
TestOldPictures checks the functions of OpenGL that hardly any driver has any
more: tables of colours, convolutions, counts of the dots and their least and
most, and those of version 4.5 that are told how much room there is.

By hand, as no driver answers them. A driver of the test's own stands in for
them: a small file of C++, made here by the compiler and loaded into another
program before all else. Asked for a function by its name, it hands out one
that writes down what it is called with, and for each other name that of the
real driver. So each argument is seen as OpenGL would get it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import array
import ctypes
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from typing import Any, Dict, List

from cutienator import QtOpenGL
from cutienator.QtGui import QGuiApplication, QOpenGLContext

from tests.open_gl import Version
from worktoy.work_test import BaseTest

#  The versions that have the old functions of pictures.
OLD = ('1_2', '1_3', '1_4', '1_5', '2_0', '2_1', '3_0', '3_2_Compatibility',
       '3_3_Compatibility', '4_0_Compatibility', '4_1_Compatibility',
       '4_2_Compatibility', '4_3_Compatibility', '4_4_Compatibility',
       '4_5_Compatibility')
#  Each function that is stood in for: its name and what it takes, as in
#  Qt's 'qopenglversionfunctions.h', and how many elements it reads or writes
#  at each address. The sizes are those of a picture three dots wide and two
#  high, of four bytes a dot, and of 23 elements for those told of the room.
DRIVER = r"""
#include <algorithm>
#include <cstdio>
#include <cstring>
#include <dlfcn.h>
#include <string>
#include <type_traits>
typedef unsigned int GLenum; typedef unsigned int GLuint; typedef int GLint;
typedef int GLsizei; typedef unsigned char GLboolean; typedef float GLfloat;
typedef unsigned char GLubyte; typedef unsigned short GLushort;
typedef double GLdouble; typedef void GLvoid;
typedef unsigned int GLbitfield;
struct Row { const char *name; void *function; int sizes[3]; };
extern const Row ROWS[];
static std::string said;
static void say(const char *form, double value) {
  char room[64]; std::snprintf(room, sizeof room, form, value); said += room;
}
template <typename T> void take(T value, const int *&) {
  say(" %.17g", value);
}
template <typename T> void take(const T *from, const int *&size) {
  if (!from) { said += " None"; return; }
  using E = std::conditional_t<std::is_void_v<T>, GLubyte, T>;
  const char *between = " [";
  for (int at = 0; at < *size; at++, between = ",") {
    said += between; say("%.17g", static_cast<const E *>(from)[at]);
  }
  said += "]"; size++;
}
//  What is written tells which address of the call it was written to.
template <typename T> void take(T *into, const int *&size) {
  if (!into) { said += " None"; return; }
  using E = std::conditional_t<std::is_void_v<T>, GLubyte, T>;
  int first = 1 + 50 * std::count(said.begin(), said.end(), '>');
  for (int at = 0; at < *size; at++)
    static_cast<E *>(into)[at] = E(first + at + (E(0.5) ? 0.5 : 0));
  said += " >"; size++;
}
//  How wide and high the picture is that OpenGL keeps, which cutienator asks
//  before it lets one be written.
static bool told(GLenum, GLenum what, GLint *into) {
  int size = what == 0x80D9 || what == 0x8018 || what == 0x8026 ? 3
      : what == 0x8019 ? 2 : 0;
  if (size) *into = size;
  return size;
}
template <typename... A> bool told(A...) { return false; }
template <int N, typename... A> void taken(A... given) {
  if (told(given...)) return;
  const int *size = ROWS[N].sizes;
  said = ROWS[N].name;
  (take(given, size), ...);
}
#define ROW(NAME, TAKES, ...) \
  {#NAME, (void *) (void (*) TAKES) &taken<__COUNTER__>, {__VA_ARGS__}},
const Row ROWS[] = {
ROW(glColorTableParameterfv, (GLenum, GLenum, const GLfloat *), 4)
ROW(glColorTableParameteriv, (GLenum, GLenum, const GLint *), 4)
ROW(glCopyColorTable, (GLenum, GLenum, GLint, GLint, GLsizei))
ROW(glGetColorTable, (GLenum, GLenum, GLenum, GLvoid *), 12)
ROW(glGetColorTableParameterfv, (GLenum, GLenum, GLfloat *), 4)
ROW(glGetColorTableParameteriv, (GLenum, GLenum, GLint *), 4)
ROW(glColorSubTable,
    (GLenum, GLsizei, GLsizei, GLenum, GLenum, const GLvoid *), 12)
ROW(glCopyColorSubTable, (GLenum, GLsizei, GLint, GLint, GLsizei))
ROW(glConvolutionFilter1D,
    (GLenum, GLenum, GLsizei, GLenum, GLenum, const GLvoid *), 12)
ROW(glConvolutionFilter2D,
    (GLenum, GLenum, GLsizei, GLsizei, GLenum, GLenum, const GLvoid *), 24)
ROW(glConvolutionParameterf, (GLenum, GLenum, GLfloat))
ROW(glConvolutionParameterfv, (GLenum, GLenum, const GLfloat *), 4)
ROW(glConvolutionParameteri, (GLenum, GLenum, GLint))
ROW(glConvolutionParameteriv, (GLenum, GLenum, const GLint *), 4)
ROW(glCopyConvolutionFilter1D, (GLenum, GLenum, GLint, GLint, GLsizei))
ROW(glCopyConvolutionFilter2D,
    (GLenum, GLenum, GLint, GLint, GLsizei, GLsizei))
ROW(glGetConvolutionFilter, (GLenum, GLenum, GLenum, GLvoid *), 24)
ROW(glGetConvolutionParameterfv, (GLenum, GLenum, GLfloat *), 4)
ROW(glGetConvolutionParameteriv, (GLenum, GLenum, GLint *), 4)
ROW(glGetSeparableFilter,
    (GLenum, GLenum, GLenum, GLvoid *, GLvoid *, GLvoid *), 12, 8, 1)
ROW(glSeparableFilter2D, (GLenum, GLenum, GLsizei, GLsizei, GLenum, GLenum,
    const GLvoid *, const GLvoid *), 12, 8)
ROW(glGetHistogram, (GLenum, GLboolean, GLenum, GLenum, GLvoid *), 12)
ROW(glGetHistogramParameterfv, (GLenum, GLenum, GLfloat *), 1)
ROW(glGetHistogramParameteriv, (GLenum, GLenum, GLint *), 1)
ROW(glGetMinmax, (GLenum, GLboolean, GLenum, GLenum, GLvoid *), 8)
ROW(glGetMinmaxParameterfv, (GLenum, GLenum, GLfloat *), 1)
ROW(glGetMinmaxParameteriv, (GLenum, GLenum, GLint *), 1)
ROW(glHistogram, (GLenum, GLsizei, GLenum, GLboolean))
ROW(glMinmax, (GLenum, GLenum, GLboolean))
ROW(glResetHistogram, (GLenum))
ROW(glResetMinmax, (GLenum))
ROW(glColorTable,
    (GLenum, GLenum, GLsizei, GLenum, GLenum, const GLvoid *), 12)
ROW(glGetnMinmax, (GLenum, GLboolean, GLenum, GLenum, GLsizei, GLvoid *), 23)
ROW(glGetnHistogram,
    (GLenum, GLboolean, GLenum, GLenum, GLsizei, GLvoid *), 23)
ROW(glGetnSeparableFilter, (GLenum, GLenum, GLenum, GLsizei, GLvoid *,
    GLsizei, GLvoid *, GLvoid *), 23, 9, 1)
ROW(glGetnConvolutionFilter,
    (GLenum, GLenum, GLenum, GLsizei, GLvoid *), 23)
ROW(glGetnColorTable, (GLenum, GLenum, GLenum, GLsizei, GLvoid *), 23)
ROW(glGetnPolygonStipple, (GLsizei, GLubyte *), 128)
ROW(glGetnPixelMapusv, (GLenum, GLsizei, GLushort *), 5)
ROW(glGetnPixelMapuiv, (GLenum, GLsizei, GLuint *), 5)
ROW(glGetnPixelMapfv, (GLenum, GLsizei, GLfloat *), 5)
ROW(glGetnMapiv, (GLenum, GLenum, GLsizei, GLint *), 5)
ROW(glGetnMapfv, (GLenum, GLenum, GLsizei, GLfloat *), 5)
ROW(glGetnMapdv, (GLenum, GLenum, GLsizei, GLdouble *), 5)
ROW(glMemoryBarrier, (GLbitfield))
ROW(glBindImageTexture,
    (GLuint, GLuint, GLint, GLboolean, GLint, GLenum, GLenum))
ROW(glGetActiveAtomicCounterBufferiv, (GLuint, GLuint, GLenum, GLint *), 1)
{nullptr, nullptr, {}}};
typedef void (*Any)();
static Any find(
    const char *name, const char *asked, const char *const *from) {
  for (const Row *row = ROWS; row->name; row++)
    if (!std::strcmp(row->name, name)) return (Any) row->function;
  for (; *from; from++)
    if (void *library = dlopen(*from, RTLD_LAZY | RTLD_NOLOAD))
      if (void *real = dlsym(library, asked))
        return ((Any (*)(const char *)) real)(name);
  return nullptr;
}
static const char *const GLX[] = {"libGLX.so.0", "libGL.so.1", nullptr};
static const char *const EGL[] = {"libEGL.so.1", nullptr};
extern "C" Any glXGetProcAddressARB(const char *name) {
  return find(name, "glXGetProcAddressARB", GLX);
}
extern "C" Any glXGetProcAddress(const char *name) {
  return find(name, "glXGetProcAddress", GLX);
}
extern "C" Any eglGetProcAddress(const char *name) {
  return find(name, "eglGetProcAddress", EGL);
}
extern "C" const char *stand_in_said() {
  static std::string last;
  last.swap(said); said.clear();
  return last.c_str();
}
"""
#  What the pictures are read from: no byte twice.
INK = bytes(range(30, 54))
RGBA, BYTES, RGBA8 = 0x1908, 0x1401, 0x8058
#  Each call: the function and what it is handed. In the place of memory that
#  is written to stand its sort and how many elements, as '>f4'; '>v' is for
#  bytes. No two arguments of a call are the same.
COLOURS = (
    ('glColorTable', 0xC00080D0, RGBA8, 3, RGBA, BYTES, INK[:12]),
    ('glColorTableParameterfv', 0x80D0, 0x80D6, (0.5, -1.25, 2.0, 1e9)),
    ('glColorTableParameteriv', 0x80D1, 0x80D7, (7, -8, 2147483647, 9)),
    ('glCopyColorTable', 0x80D2, 0x8051, -70001, 70002, 64),
    ('glGetColorTable', 0x80D0, RGBA, BYTES, '>v12'),
    ('glGetColorTableParameterfv', 0x80D0, 0x80D6, '>f4'),
    ('glGetColorTableParameteriv', 0x80D1, 0x80D7, '>i4'),
    ('glColorSubTable', 0x80D0, 17, 3, RGBA, BYTES, INK[1:13]),
    ('glCopyColorSubTable', 0x80D0, 18, -70003, 70004, 32),
)
FILTERS = (
    ('glConvolutionFilter1D', 0x8010, RGBA8, 3, RGBA, BYTES, INK[2:14]),
    ('glConvolutionFilter2D', 0x8011, RGBA8, 3, 2, RGBA, BYTES, INK),
    ('glConvolutionParameterf', 0x8011, 0x8013, -1234.5),
    ('glConvolutionParameterfv', 0x8010, 0x8154, (0.25, 0.75, -3.5, 4.0)),
    ('glConvolutionParameteri', 0x8012, 0x8013, -33107),
    ('glConvolutionParameteriv', 0x8010, 0x8014, (5, -6, 2147483646, 3)),
    ('glCopyConvolutionFilter1D', 0x8010, 0x8051, -70005, 70006, 7),
    ('glCopyConvolutionFilter2D', 0x8011, 0x8051, -70007, 70008, 9, 5),
    ('glGetConvolutionFilter', 0x8011, RGBA, BYTES, '>v24'),
    ('glGetConvolutionParameterfv', 0x8010, 0x8015, '>f4'),
    ('glGetConvolutionParameteriv', 0x8010, 0x8014, '>i4'),
    ('glSeparableFilter2D', 0x8012, RGBA8, 3, 2, RGBA, BYTES, INK[:12],
     INK[12:20]),
    ('glGetSeparableFilter', 0x8012, RGBA, BYTES, '>v12', '>v8', '>v1'),
)
COUNTS = (
    ('glHistogram', 0x8024, 256, RGBA8, 1),
    ('glGetHistogram', 0x8024, 1, RGBA, BYTES, '>v12'),
    ('glGetHistogramParameterfv', 0x8024, 0x8028, '>f1'),
    ('glGetHistogramParameteriv', 0x8025, 0x802D, '>i1'),
    ('glResetHistogram', 0xFFFFFFFE),
    ('glMinmax', 0x802E, RGBA8, 1),
    ('glGetMinmax', 0x802E, 1, RGBA, BYTES, '>v8'),
    ('glGetMinmaxParameterfv', 0x802E, 0x802F, '>f1'),
    ('glGetMinmaxParameteriv', 0x802E, 0x8030, '>i1'),
    ('glResetMinmax', 0x802E),
)
BOUNDED = (
    ('glGetnMinmax', 0x802E, 1, RGBA, BYTES, 23, '>v23'),
    ('glGetnHistogram', 0x8024, 1, RGBA, BYTES, 23, '>v23'),
    ('glGetnSeparableFilter', 0x8012, RGBA, BYTES, 23, '>v23', 9, '>v9',
     '>v1'),
    ('glGetnConvolutionFilter', 0x8011, RGBA, BYTES, 23, '>v23'),
    ('glGetnColorTable', 0x80D0, RGBA, BYTES, 23, '>v23'),
    ('glGetnPolygonStipple', 128, '>B128'),
    ('glGetnPixelMapusv', 0x0C71, 10, '>H5'),
    ('glGetnPixelMapuiv', 0x0C72, 20, '>I5'),
    ('glGetnPixelMapfv', 0x0C73, 21, '>f5'),
    ('glGetnMapiv', 0x0D90, 0x0A02, 20, '>i5'),
    ('glGetnMapfv', 0x0D91, 0x0A01, 21, '>f5'),
    ('glGetnMapdv', 0x0D92, 0x0A00, 40, '>d5'),
)
PLACES = (
    ('glMemoryBarrier', 0xFFFFFFFF),
    ('glBindImageTexture', 6, 4000000001, 2, 1, 5, 0x88BA, RGBA8),
    ('glGetActiveAtomicCounterBufferiv', 11, 3, 0x92C4, '>i1'),
)
TABLES = dict(COLOURS=COLOURS, FILTERS=FILTERS, COUNTS=COUNTS,
              BOUNDED=BOUNDED, PLACES=PLACES)
#  An element nothing was written to.
CLEAN = 77


def calls(library: str, table: str, *names: str) -> None:
  """
  Is run in the program of its own: calls every function of a table by each
  version, and prints what the driver was given and what memory holds after.

  Parameters
  ----------

  library : str
    The file of the driver, which is loaded already.

  table : str
    The name of the table.

  *names : str
    The versions, as '4_5_Compatibility'.
  """
  said = ctypes.CDLL(library).stand_in_said
  said.restype = ctypes.c_char_p
  app = QGuiApplication(sys.argv[:1])
  told = {}  # type: Dict[str, Any]
  for name in names:
    one = Version('QOpenGLFunctions_%s' % name)
    if not one.open():
      continue
    told[name] = []
    for function, *given in TABLES[table]:
      rooms = []
      for at, value in enumerate(given):
        if isinstance(value, tuple):
          given[at] = array.array('if'[isinstance(value[0], float)], value)
        elif isinstance(value, str):
          kind = 'B' if value[1] == 'v' else value[1]
          #  One element more than there is to write, that has to stay.
          given[at] = array.array(kind, [CLEAN] * (int(value[2:]) + 1))
          rooms.append(given[at])
      said()
      answer = getattr(one.functions, function)(*given)
      told[name].append([said().decode(), [[*room] for room in rooms],
                         answer])
    one.close()
  print('TOLD', json.dumps(told))
  sys.stdout.flush()
  del app


def refusals(library: str) -> None:
  """
  Is run in the program of its own: hands too little room to what writes a
  whole picture, and prints what came of it and whether the driver was asked.
  """
  said = ctypes.CDLL(library).stand_in_said
  said.restype = ctypes.c_char_p
  app = QGuiApplication(sys.argv[:1])
  one = Version('QOpenGLFunctions_2_1')
  told = []
  if one.open():
    for function, *given in COLOURS + FILTERS + COUNTS:
      for at, value in enumerate(given):
        if isinstance(value, str) and value[1:] != 'v1':
          size = int(value[2:]) - 1
          tried = [bytearray(64) if isinstance(each, str) else each
                   for each in given]
          kind = 'B' if value[1] == 'v' else value[1]
          tried[at] = array.array(kind, [CLEAN] * size)
          said()
          try:
            getattr(one.functions, function)(*tried)
            what = 'taken'
          except ValueError:
            what = 'refused'
          told.append([function, what, said().decode(), [*tried[at]]])
    one.close()
  print('TOLD', json.dumps(told))
  sys.stdout.flush()
  del app


class TestOldPictures(BaseTest):
  """The functions of OpenGL no driver here has, by a driver of the test."""

  @classmethod
  def setUpClass(cls) -> None:
    """Makes the driver, where there is OpenGL and a compiler."""
    super().setUpClass()
    if not sys.platform.startswith('linux'):
      raise unittest.SkipTest('here Qt asks no function for functions')
    compiler = shutil.which('clang++') or shutil.which('g++')
    if compiler is None:
      raise unittest.SkipTest('there is no compiler here')
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])
    if not QOpenGLContext().create():
      raise unittest.SkipTest('there is no OpenGL here')
    cls.folder = tempfile.TemporaryDirectory(prefix='cutie_driver_')
    cls.library = os.path.join(cls.folder.name, 'libstand_in.so')
    text = os.path.join(cls.folder.name, 'stand_in.cpp')
    with open(text, 'w', encoding='utf-8') as file:
      file.write(DRIVER)
    ran = subprocess.run(
        [compiler, '-std=c++17', '-shared', '-fPIC', '-w', text, '-o',
         cls.library, '-ldl'],
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if ran.returncode:
      raise AssertionError(ran.stdout.decode('utf-8', 'replace'))

  @classmethod
  def tearDownClass(cls) -> None:
    """Lets the driver go."""
    cls.folder.cleanup()
    super().tearDownClass()

  def ask(self, call: str) -> Any:
    """
    Runs a function of this file in a program of its own that has the driver,
    and gives what it printed.

    Parameters
    ----------

    call : str
      The call, whose first argument is the file of the driver.
    """
    environment = dict(
        os.environ, LD_PRELOAD=self.library, THE_LIBRARY=self.library,
        PYTHONPATH=os.pathsep.join(filter(None, sys.path)))
    ran = subprocess.run(
        [sys.executable, '-c', 'import os\nfrom %s import *\n%s' % (
            __name__, call)],
        env=environment, timeout=80, stdout=subprocess.PIPE,
        stderr=subprocess.PIPE)
    lines = [line[5:] for line in ran.stdout.decode().splitlines()
             if line.startswith('TOLD ')]
    self.assertEqual((ran.returncode, len(lines)), (0, 1),
                     ran.stderr.decode('utf-8', 'replace')[-3000:])
    return json.loads(lines[0])

  def compare(self, table: str, *names: str) -> None:
    """
    Calls each function of a table by each of the versions, and compares what
    came to the driver with what was handed over, and what memory holds with
    what the driver wrote.
    """
    told = self.ask('calls(os.environ["THE_LIBRARY"], %r, *%r)' % (
        table, names))
    self.assertTrue(told, 'none of the versions is there')
    #  All of these are asked on one kind of context, which has them all
    #  where it has the newest.
    if names[-1] in told and 'Core' not in ''.join(names):
      self.assertEqual([*told], [*names])
    for name, rows in told.items():
      self.assertEqual(len(rows), len(TABLES[table]))
      for (function, *given), (said, rooms, answer) in zip(
          TABLES[table], rows):
        with self.subTest(version=name, function=function):
          self.assertIsNone(answer)
          words = said.split()
          self.assertEqual(words[0], function)
          self.assertEqual(len(words) - 1, len(given), said)
          self.compareEach(given, words[1:], iter(rooms))

  def compareEach(self, given: List[Any], words: List[str],
                  rooms: Any) -> None:
    """Compares each argument of a call with the word the driver has for
    it."""
    first = 1
    for value, word in zip(given, words):
      if isinstance(value, str):
        self.assertEqual(word, '>')
        part = 0.5 if value[1] in 'fd' else 0
        self.assertEqual(next(rooms), [
            *(first + at + part for at in range(int(value[2:]))), CLEAN])
        first += 50
      elif isinstance(value, (bytes, tuple)):
        self.assertEqual(
            [float(each) for each in word.strip('[]').split(',')],
            [*map(float, value)])
      else:
        self.assertEqual(float(word), value)

  def test_the_table(self) -> None:
    """Checks the tables of this test: no two numbers of a call the same, and
    every function that a class has of these names."""
    for name, table in TABLES.items():
      for function, *given in table:
        with self.subTest(function=function):
          plain = [value for value in given if not isinstance(value, str)]
          self.assertEqual(len(plain), len(set(plain)))
          self.assertEqual(DRIVER.count('ROW(%s,' % function), 1)
    old = r'gl\w*(ColorTable|ColorSubTable|Convolution|SeparableFilter|' \
          r'Histogram|Minmax)\w*$'
    for name in OLD:
      found = {each for each in dir(
          getattr(QtOpenGL, 'QOpenGLFunctions_%s' % name))
          if re.match(old, each)}
      wanted = {row[0] for row in COLOURS + FILTERS + COUNTS}
      if name == '4_5_Compatibility':
        wanted |= {row[0] for row in BOUNDED if re.match(old, row[0])}
      self.assertEqual(found, wanted, name)

  def test_tables_of_colours(self) -> None:
    """Checks what makes, copies and gives a table of colours."""
    self.compare('COLOURS', *OLD)

  def test_filters(self) -> None:
    """Checks what makes, copies and gives a filter for a convolution."""
    self.compare('FILTERS', *OLD)

  def test_dots_counted(self) -> None:
    """Checks what counts dots, and what keeps the least and the most."""
    self.compare('COUNTS', *OLD)

  def test_room_told(self) -> None:
    """Checks what is told how much room there is, of version 4.5."""
    self.compare('BOUNDED', '4_5_Compatibility')

  def test_places_of_a_shader(self) -> None:
    """Checks what version 4.2 brought for places a shader writes to."""
    self.compare('PLACES', '4_2_Core', '4_2_Compatibility')

  def test_too_little_room(self) -> None:
    """Checks that a room one element short is refused before the driver
    writes past it: cutienator asks how large the picture is first."""
    told = self.ask('refusals(os.environ["THE_LIBRARY"])')
    wanted = [(row[0], len([each for each in row if each in (
        '>v12', '>v8', '>v24', '>f4', '>i4', '>f1', '>i1')]))
        for row in COLOURS + FILTERS + COUNTS]
    self.assertEqual(
        [row[0] for row in told],
        [name for name, count in wanted for _ in range(count)])
    for function, what, said, room in told:
      with self.subTest(function=function):
        self.assertEqual(what, 'refused')
        self.assertEqual(said, '')
        self.assertEqual(set(room) - {CLEAN}, set())
