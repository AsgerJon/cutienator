# The ledger of what cutienator misses

Started 2026-12-02 on his word: "save this as a ledger that will be the
central focus of the next several sessions". Every item cutienator
misses, in one table, one gap category per cause. Work goes through it one
gap category at a time; each session starts here and ends by writing its
progress below.

Since 2026-12-13 this file also holds the one list of problems yet to
fix, which are no gaps: faults, failing tests, unfinished work and what
waits for his word. See 'Problems yet to fix' below.

## What is counted

Since 2026-12-08, by his decision, only Qt's public API is counted, and
only that is in cutienator: the private classes are in `archive/` (see
the Log of that day). So every count from 2026-12-13 on is of public
items, and no table needs to say so. The tables of 2026-12-08 and
before still show a private column; it is history.

An item is one of seven things (in the tables of 2026-12-08 and before,
public or private: a class file whose heading says "Qt means X to be
private" was private):

1. A stubbed function: a staticmethod of a class file that raises
   `NotImplementedError`; its docstring says why. 8,571 on 2026-12-02.
2. A function Qt calls itself that Python cannot take over yet: an
   entry of `__virtual_left_out__` in a class body. 645.
3. A whole class with no cute class, a stand-in (`UnsupportedMeta`).
   25 (counted in classes, not functions).
4. An operator the class heading leaves out with no stub, as "an
   operator Python has no name for", where Python does need it
   (`categoryOfOperator` in gap_categories.py): a conversion operator,
   as `operator int()`, which C++ calls by itself wherever the type it
   makes is taken (row 30; `operator QVariant()` is covered since
   QVariant takes any value, by hand); `bool X::operator!() const` of a
   class with no `__bool__` (row 30); the step or the read of a C++
   iterator whose class file has no `__iter__` (row 12); and
   QtTaskTree's `!`, `&&`, `||` and compound assignments Python has no
   method for (row 27). Counted since 2026-12-06 (found by CutiePy):
   198, none in the 2026-12-02 columns; 132 since the 66 `operator
   QVariant()` are covered.
5. A function whose Qt declaration takes an enum as `int role` or `int
   alignment` (Qt::ItemDataRole, Qt::Alignment): the dispatcher refuses
   `Qt.ItemDataRole.UserRole` there, where C++ turns an unscoped enum
   into its number (row 31; found by CutiePy, which writes `.value`).
   Counted since 2026-12-06: 52.
6. A name with both static and bound overloads: worktoy's dispatcher
   reaches the static ones only through the class, so
   `QFileInfo('a').exists('/etc')`, which C++ takes, is refused;
   `QFileInfo.exists('/etc')` works (row 32). Counted since 2026-12-06:
   179.
7. A constant of an enum with no name that a cute class has none of,
   as `QGraphicsItem.UserType` of `enum { UserType = 65536 };` (row
   34): C++ makes each name of such an enum a constant of the class.
   Read from `DependencyTree.getAnonymousRecords`, so counted only when
   the measurement is given a work folder of readings (`--work`).
   Counted since 2026-12-12.

Not a gap, and not in the total, since 2026-12-12 (row 33): a function
Qt calls itself (an entry of `__virtual_left_out__`) or a stub that
names a class Qt keeps out of its public API, as the Dom classes of Qt
Designer's private header `ui4_p.h`. A stub says so in RitualGenerator's
words (its reason starts "not a gap"); a function Qt calls itself is
known by the classes the class files say Qt keeps out of its public
API, in RitualGenerator's words (`readClosedNames` in
gap_categories.py).

## How it is measured (here, one core, about a minute)

```sh
cd /home/AsgerJon/PycharmProjects/cutienator
taskset -c 7 python3 bin/dev_tooling/count_stubs.py src/cutienator \
  tmp/keep/stubs/stubs_detail_DATE.tsv
taskset -c 7 python3 bin/dev_tooling/gap_categories.py src/cutienator \
  tmp/keep/stubs/stubs_detail_DATE.tsv tmp/keep/stubs/unsorted_DATE.tsv
```

Row 34 needs the readings of the class run as well, and 'src' on
PYTHONPATH (about twenty seconds more for the tree): add `--work WORK
QTBASE`, the work folder holding 'headers' and 'readings' and the folder
'qtbase' of Qt's source it was made from. Here that is
`--work tmp/scratch/cgsplit/work
tmp/keep/qt_source/everywhere/qt-everywhere-src-6.12.0/qtbase`, which
holds 44 parts read; the count is then of those parts alone. Without
`--work` the row prints "not measured".

`bin/dev_tooling/gap_categories.py` sorts by the reason in the docstring
first, then, for a reason that only names a type, by the kind of that
type. The detail of
every stub (which class, which function, its reason) is in the `.tsv`.

## The ledger, 2026-12-25: everything yet to fix, in one table

Gaps (rows by their number) and problems (P numbers) together. A gap is
something of Qt cutienator has not got; a problem is something it has
that is wrong, unchecked or unfinished. The stubs were counted afresh on
2026-12-24 in the class files: 67 names, which stand for 73 functions of
Qt (64 to write nothing for, 9 deferred). 'count_stubs.py' had missed the
one of a namespace since 2026-12-14, and does not any more. The detail of
each P is under 'Problems yet to fix' below, of each gap row in the tables
after it.

To build:

| #    | Kind      | What                                             | Count | Needs |
|------|-----------|--------------------------------------------------|------:|-------|
| P301 | gap       | QML can make no object of a class of a program built on one of these classes of Qt; it can of 83 others | 849 of 932 classes | RitualGenerator's CuteClassExpert, then Summon: his word |
| P79  | gap       | The abstract methods of QWindowsMimeConverter with no call to Qt | 4 functions | Windows |
| -    | open ends | Small ones the entries name: P254 (a property told by a signal of a class above it), P253 (QML's animations of an object Qt made), P278 (memory of a call that is refused), P280 (a part two scenes of Qt 3D have; hidden parts that 'children()' shows), P282 (a graph of QtDataVisualization in QML with no OpenGL), P287, P290 and P291 (shapes and pictures Python never meets), P299 (an axis Python never changes), P306 (some lists of QML; '@Slot(result=...)'; None for the pointers of slots called by name) | 12 | by hand, where there is a way |

Untested:

| #  | What                                                         | Count | Needs |
|----|--------------------------------------------------------------|------:|-------|
| P8 | Functions and constructors of Qt that Python can call and no test does: 317 of them deferred (Bluetooth, gRPC, QtHttpServer), 26 the rest, which are refused, made by nobody, or want a camera or a key | 343 of 55,287 | done but for what is deferred; macOS and Windows next (P9) |
| P9 | Nothing was run on macOS or Windows since 2026-12-14. All 2,358 ritual files compile for Windows (gcheap, 2026-12-26), 56 newer functions of Vulkan are missing in Qt there | - | the four horsemen, which run every test now |

Deferred by him, or by me under his rule for outside systems:

| #    | What                                                        | Count |
|------|-------------------------------------------------------------|------:|
| P89  | A gRPC channel written in Python: 4 constructors, 5 functions Qt calls, 4 values moved in (rows 9, 16, 24) | 13 |
| 16   | Functions Qt calls that few programs write: 4 of Wayland surfaces, 2 of QWebViewSettings | 6 |
| 6    | Function templates of QtProtobuf (1) and QtRemoteObjects (3) | 4 |
| P2, P42, P60, P98 | HTTP: a ritual and its calls, 'QHttpServer.sendResponse', a responder that outlives its server | 3 entries |
| P133 | The package QtTest; worQt has testing of its own             | 1 package |
| P95  | QPlatformOpenGLContext; QtWaylandClient with QWaylandIntegration | 1 class, 1 package |
| 3    | 'QCanDbcFileParser.messageValueDescriptions'                 | 1 function |
| P78  | QtBluetooth/_quint128.py, a class file no package lists      | 1 |
| P65  | Classes C++ cannot copy that Python never removes: the class files | 278 |
| P188 | A child handed to a container in a list, the container let go of | - |
| P189 | An object of a class of a program that Qt alone still holds loses what the program wrote; later, on the Python side | - |

Nothing to write:

| #  | What                                                          | Functions |
|----|---------------------------------------------------------------|----------:|
| 12 | C++ iterators, answered the Python way: 'reversed(...)', '.items()' | 29 |
| 4  | 'data_ptr()', Qt's pointer to a class's own data (ruling (b)) | 15 |
| 5  | Qt declares it and defines it nowhere                         | 11 |
| 15, 27, 28 | Out of reach, or of no use: 'QQmlSA.PassManager.bindingsByLocation', which only Qt's private data give (taken out on 2026-12-08 on his word); 3 of QJSList, 'When.kickerForSignal', the constructor of QWebEngineNewWindowRequest, 'QWaylandQtShellSurface.setWindowState', 'QFuture.unwrap', 'QVariant.hasAlwaysBeenAbleToUseInternalSpace' | 9 |

Notes: P24 (eleven rituals RitualGenerator would write wrongly again), P51
(by_hand.txt marks seven ritual files for work on their class file), P73 (two
plugin ritual files read 'qtmochelpers.h'), P110 (two places in worktoy, for
WorkToy).

Struck 2026-12-25 as this table was made anew: P22, settled by his word of
2026-12-20 (when Python raises, everything stops); P82, the 4 class files of
QtTaskTree stay kept by hand; P95, written but for the two above; rows 18,
19 and 23, whose functions are written.

### What was struck before, newest first

(P224 found and struck, P199 struck by P222, on 2026-12-23;
P199 new, its crash cured;
P198, P200 and P201 found and struck by 10:00 on 2026-12-22; P197 found and struck by
08:10 on 2026-12-22; P191 to P196 found and
struck by 00:20 on 2026-12-22; at about 02:03 on
2026-12-20
P58, P103, P104, P109, P161, P173 struck,
P188 and P189 new; at about 00:18 on
2026-12-20
P47 struck; at about 23:43 on
2026-12-19
P118 struck; at about 22:09 on
2026-12-19
row 8 built (QScopedValueRollback<bool>), QWaylandIntegration
deferred; at about 21:25 on
2026-12-19
P187 built and struck, a window held by what its children use goes; at
about 18:56 on
2026-12-19
P117 built and struck, a window held by its own children goes; P187
found; at about 17:21 on
2026-12-19
P131 built and struck, a signal of a program on QQmlPropertyMap or
QDBusInterface hides nothing; at about 16:35 on
2026-12-19
P130 built and struck, lists of Python QML fills and the names of a
signal's arguments; at about 15:41 on
2026-12-19
P186 struck, memory of Python as an object of a type Qt knows cured; at
about 09:13 on
2026-12-18
P180 struck, memory shorter than OpenGL reads or writes cured; at about 07:57
on
2026-12-18
P180 shrunk to OpenGL, memory shorter than Qt reads or writes cured outside
it; P186 new; at about 06:51 on
2026-12-18
P185 found and struck, long runs of a number far out; at about 06:09 on
2026-12-18
P184 found and struck, places, counts and bases of the other packages Qt
reads without a look; at about 03:51 on
2026-12-18
P183 found and struck, places and counts of QtWidgets Qt reads without a
look; at about 02:34 on
2026-12-18
P181 and P182 found and struck, places and counts Qt reads without a look
in QtCore and QtGui, and three matchers; P180 grown; at about 00:34 on
2026-12-18
P156 struck, the places of the containers of CBOR and JSON; P180 new; at
about 23:17 on
2026-12-17
P178 struck, what is held while a text is changed; P179 found and struck
beside it; the table has a row for each of the 31 again; at about
21:58 on
2026-12-17
QVulkanFunctions and QVulkanDeviceFunctions of QtGui written under P95, with
'QVulkanInstance.functions' and 'deviceFunctions', no count changed; at about
21:11 on
2026-12-17
QTextEngine of QtGui written under P95 with 'QTextLayout.engine', no gap
changed; P176 and P177 found and struck beside it, P178 new; at about
20:04 on
2026-12-17
seven classes behind a QMediaCaptureSession written under P95 with
'QMediaCaptureSession.platformSession', no count changed; P174 and P175
found and struck beside it; at about 19:08 on
2026-12-17
six classes of the maps of QtLocation written under P95 with
'QGeoServiceProvider.mappingManager', no gap changed, P173 new; at about
11:10 on
2026-12-17
QShaderBaker of QtShaderTools written beside P95, no count changed; at about
10:43 on
2026-12-17
P170 struck, the constants Qt declares in its classes and the colors of
QColorConstants; P171 found and struck beside it; P172 new; at about 10:14 on
2026-12-17
P165 struck, a path of Python where Qt takes one of C++; P166 struck, the
second names of classes; P169 found and struck beside them; P170 new; at
about 09:12 on
2026-12-17
P167 struck on his word, what QML wrote into an object is on the Python
object; P168 found and struck beside it; at about 08:29 on
2026-12-17
P120 struck, a function of an object called by its name, and its three like;
P167 new; at about 07:34 on
2026-12-17
P160 struck, 71 functions whose last arguments had to be written out; P162,
P163 and P164 found and struck beside it, forms no count had shown, as
'menu.addAction(text, function)', a driver that is None, and five functions
that took an address for a number; P165 and P166 new; at about 06:12 on
2026-12-17
P7 struck on his word, signals that lend a function an object of Qt's own;
P159 found and struck beside it, eighteen signals that were gone, those of a
model's rows among them; P160 and P161 new; at about 05:20 on
2026-12-17
the 11 classes the web view of Qt Quick hands out written under P95, so that
a program answers what a page asks, no count changed; P157 and P158 found and
struck beside them, functions a class of Qt takes on from its base class and
web objects a program could remove; at about 03:40 on
2026-12-17
P68, P150, P151 and P152 struck, lists, sets and maps that insert and take
out, QPolygon as the list it is, and places past the end; P153, P154 and P155
found and struck beside them, P156 new; at about 02:14 on
2026-12-17
P139, P142, P144 and P145 struck, pictures replaced while painted on, members
of enumerating classes as values of any type, 'len' and what D-Bus takes into
an array; P147, P148 and P149 found and struck beside them; P150, P151 and
P152 new; at about 01:09 on
2026-12-17
P143 and P146 struck, the comparison of texts, lists, sets and maps, and a
letter that was read as many; at about 00:47 on
2026-12-17
P138 struck, values read out of a stream by their type; P140 and P141 found
and struck, functions that asked for a tag and functions that read a name
nothing gave them; P142 to P146 new, found beside it; at about 23:26 on
2026-12-16
the 35 functions of Qt's namespaces of P133 written, QtTest left; P136 and
P137 found and struck, numbers that reached Qt as others and letters that
made no QChar; P138 and P139 new, what is left beside them; at about 20:29 on
2026-12-16
QQuickWebEngineView, the web view of Qt Quick, written under P95 with
QQuickWebEngineFrame, no count changed; P134 and P135 found and struck, a
function of Python that takes what a web page answers, and what ended the
program in the web page of widgets; at about 19:02 on
2026-12-16
QQuickWebEngineScriptCollection, the scripts of Qt Quick's web engine,
written under P95 with 'QQuickWebEngineProfile.userScripts', no count
changed; P133 new, functions of Qt's namespaces; at about 18:15 on
2026-12-16
P129 struck, properties on every class of Qt; P131 new, what was found beside
it; at about 10:47 on
2026-12-16
P128 struck, a class of Python as a type of QML; P129 and P130 new, what is
left beside it; at about 09:56 on
2026-12-16
P125 struck, the functions of Qt that belong to no class; P128 new, a class
of Python as a type of QML; at about 09:35 on
2026-12-16
P124 struck, the time a 'connect' takes; at about 09:09 on
2026-12-16
P86 struck, six cute classes on the class Qt builds them on; at
about 08:35 on
2026-12-16
QQmlComponentAttached and QQmlWebChannelAttached, the attached objects of
QML, written under P95 with 'qmlAttachedPropertiesObject', the first
function of P125, and 'QQmlWebChannel.registeredObjects', no count changed;
P126 and P127 found and struck; at about 07:42 on
2026-12-16
P123 struck, what Python keeps of an object Qt removed with its parent; P124
new, the time a 'connect' takes; P125 new, the functions of Qt that belong
to no class, which no row counted before; at about 07:03 on
2026-12-16
P122 struck, what QtGraphs goes on reading after it is gone; with it
QCustomSeriesData, one item of a QCustomSeries, written under P95 with
'QCustomSeries.dataItems', no count changed; P123 new; at about 05:57 on
2026-12-16
QGraphsView of QtGraphs, the graph itself, written under P95 with 'graph' of
QAbstractSeries, no count changed; P121 found and struck with it, a series
that goes while its graph still reads it; P122 new; at about 05:05 on
2026-12-16
the gradients of Qt Quick, six classes, written under P95 with the functions
of QAreaSeries that give and take them, no count changed; P119 found and
struck with them, an object of QtGraphs handed out as one of QtCharts; P120
new; at about 01:25 on 2026-12-16
P114, P115 and P116 struck: a window, and what it was handed to or handed
over, is removed once nothing uses it; P117 and P118 found with it; at about
00:08 on 2026-12-16
P113 struck: a QIODevice handed to Qt is removed once nothing uses it; P114
and P115 found with it, a copy that ends the program, and the same fault for
every other QObject; at about 23:27 on
2026-12-15 QPlatformMediaRecorder, what Qt has behind a QMediaRecorder,
written under P95 with 'QMediaRecorder.platformRecoder' and
QMediaEncoderSettings; P113 found, a QIODevice handed to Qt that is never
removed: mended for QMediaRecorder, open for 82 functions; at about 22:44 on
2026-12-15 QPlatformVideoSink, what Qt has behind a QVideoSink, written under
P95 with 'QVideoSink.platformVideoSink', no count changed; P111 and P112
found and struck the same hour, a QRhi that was never removed and an object
of Qt's a program could remove; at about 21:52 on
2026-12-15 P106 struck: what a program makes for one call goes with it; P107
and P108 found and struck the same hour, painters that outlive their call
and calls that keep the objects around them; P109 and P110 new, no count
changed; at about 20:43 on
2026-12-15 QQuickCloseEvent, with the signal 'QQuickWindow.closing', and
QGraphicsEffectSource, with 'QGraphicsEffect.source', written under P95, no
count changed; P105 found and struck the same hour; P104 and P106 new; at
about 20:02 on
2026-12-15 the menu Qt's platform has behind a QMenu, QPlatformMenu with
QPlatformMenuItem and QPlatformMenuBar, written under P95, no count
changed; P102 found and struck the same hour: what Qt hands a function
of Python may be kept; and P103 new; at about 19:14 on
2026-12-15 QPlatformVulkanInstance, what Qt's platform has behind a
QVulkanInstance, written under P95 with 'QVulkanInstance.handle', no count
changed; at about 18:42 on
2026-12-15 P99 struck, with P100 and P101 found and mended the same
hour: memory of Python that Qt goes on reading; at about 18:01 on
2026-12-15 QPlatformPixmap, what Qt's platform has behind a QPixmap,
written under P95 with 'QPixmap.handle', no count changed, and P99 new;
at about 17:28 on
2026-12-15 what Qt's platform has behind a QBackingStore,
QPlatformBackingStore with three classes that come with it, written
under P95 with 'QBackingStore.handle', no count changed; at about 16:40
on 2026-12-15 P97 struck, P98 new, and QPlatformOpenGLContext of P95
deferred on his word; at about 16:10 on
2026-12-15 Python's bytes taken wherever a QByteArray is, on his word,
and P97 new; at about 15:32 on
2026-12-15 P96 struck, and QPlatformNativeInterface, what Qt's platform
has of the system's own, written under P95 with
'QGuiApplication.platformNativeInterface', no count changed; at about
14:54 on
2026-12-15 what Qt's platform has behind a window and behind an
offscreen surface, QPlatformWindow and QPlatformOffscreenSurface, under
P95, with 'handle' of QWindow and of QOffscreenSurface, no count
changed, and P96 new; at about 07:18 on
2026-12-15 what Qt's platform has behind a screen and behind the
pointer of the mouse, QPlatformScreen with its struct Mode and
QPlatformCursor, under P95, with 'QScreen.handle' and
'QPlatformSurface.screen', no count changed, and the classes of P95
that are left counted, 27; at about 06:51 on
2026-12-15 QRhiAdapter, a graphics card a program picks, under P95,
with 'enumerateAdapters' of QRhi, no count changed; at about 06:15 on
2026-12-15 the thirteen structs a program makes a QRhi with that draws
by Vulkan, Direct 3D or Metal, under P95, with 'setQueueSubmitParams'
of QRhi, no count changed; at about 05:46 on
2026-12-15 the six structs a program makes a QRhi with that draws by
OpenGL, under P95, with 'create', 'probe' and 'nativeHandles' of
QRhi, no count changed; at about 05:08 on
2026-12-15 three classes written, under P95: QRhiComputePipeline,
with which the graphics card calculates, QRhiDriverInfo and
QRhiStats, no count changed; at about 04:32 on
2026-12-15 the four classes with which a program draws into a window
written, under P95, with 'beginFrame' and 'endFrame' of QRhi, no
count changed; at about 04:03 on
2026-12-15 the seven classes with which a program draws into a
texture without a window written, under P95, with
'beginOffscreenFrame' of QRhi, no count changed; at about 03:11 on
2026-12-15 the two classes with which a program reads a texture or a
buffer back written, under P95, with 'readBackTexture' and
'readBackBuffer', no count changed; at about 02:15 on
2026-12-15 three functions of QRhi written, under P95, with which a
program is told when a QRhi goes and asks for its shading rates, no
count changed; at about 00:55 on
2026-12-15 the three structs inside QRhiTexture and QRhiBuffer written,
under P95, with the seven functions that give or take them, no count
changed; at about 00:25 on
2026-12-15 the four classes that describe an upload into a texture and
a copy between textures written, under P95, with 'uploadTexture' and
'copyTexture' taking them and 'serializeLayoutDescription', no count
changed; at about 23:35 on
2026-12-14 the nine functions of QShader for what 'qsb' notes for the
backends written, under P95, with the two structs inside QShader and
'QMap[int, int]' of QtCore, no count changed; at about 23:00 on
2026-12-14 QShaderDescription written, under P95, with the six structs
inside it and 'description' and 'setDescription' of QShader, no count
changed; at about 22:25 on
2026-12-14 QShaderVersion, QShaderCode and QShaderKey written, under
P95, with the four functions of QShader that give or take them, no
count changed; at about 22:00 on
2026-12-14 the two structs of QRhiGraphicsPipeline and nine
functions written, under P95, for blending, the stencil test and
textures in an array of a shader, no count changed; late at night on
2026-12-14 thirteen more classes of Qt's rendering layer written,
under P95, with which a program draws a shape, no count changed; at
night on 2026-12-14
three more classes of Qt's rendering layer and 26 functions that give
or take the eldritch classes written, under P95, no count changed:
the sorter words them "not a gap"; late on the
evening of
2026-12-14 four gaps of row 16 written, P95 new; later on the evening
of 2026-12-14 P93 and P94 struck; on the evening of
2026-12-14 P92 struck, on his word; on the afternoon of
2026-12-14 the 2 of QTaskTree out of row 6, P6, P12, P25 and P91
struck, P93 and P94 new; earlier on 2026-12-14 the work
on row 6: 5 of its 12 gaps out of it, P91 and P92 new; P21 struck on
2026-12-14 by the scrolls of that day; P44, P48, P52 and P61
struck on 2026-12-14 after a Summon and the tests on gcheap; P49 and
P90 struck on
2026-12-14, on his yes to both, the 3 gaps of P90 out of row 6; P46
and P88 struck on
2026-12-14, compiled and run on his PC; P89 and P90 new on
2026-12-14: P89 deferred by his word the same day; on 2026-12-14: P85
struck, which was no decision of his; P20, P23, P26, P43, P45, P50,
P53, P54, P55 and P56 struck, the 4 gaps of P56 out of row 12 and the
one of P46 out of row 9; P88 new; later that day P27, P28, P29, P30,
P41 and P57 struck; on 2026-12-13: rows 34
and 26 closed; P1, P3, P4, P5, P10, P11, P13, P40, P62, P63, P64, P66,
P67, P69, P70, P71, P72, P74, P75 and P80 struck; P76, P77, P81, P83
and P84 new and struck the same day; P78, P79, P82, P85 and P86 new;
P65 done for 80 classes; of the ten older "decisions" two were his,
P65 and P69, both done, and eight were none: P61, P62, P63, P67, P68,
P70, P71, P72).

## Measured 2026-12-13 (stubs_detail_20261213.tsv; public only)

Since 2026-12-08 the private classes are in `archive/` (Qt's public API
alone), so there is no private column any more, and the work of
2026-12-12 went through every public gap of the table below. Not
committed; its rituals are compiled on Linux alone (Summon on gcheap:
74 of 74 target files, none left out), not yet by the four horsemen.

| #  | Missing                                           | 12-08 | 12-13 | What is left |
|----|---------------------------------------------------|------:|------:|--------------|
| 12 | C++ iterators                                     |   105 |    33 | 20 reverse iterators, 8 of QFuture and QJsonObject, 1 range, 4 more: stubs that say Python's way |
| 34 | Constants of enums with no name                   |     - |     0 | done by hand 2026-12-13, 19 class files, tested |
| 4  | Smart pointers                                    |    19 |    18 | 8 are 'data_ptr()', NONE by ruling (b) |
| 16 | Methods Qt calls that Python cannot take over     |    12 |    16 | |
| 6  | Function Templates                                |    13 |    15 | QFuture's then/onFailed/onCanceled, QJSList, QTaskTree's storage handlers |
| 5  | Qt has no such function (declared, defined nowhere) |    52 |    11 | 7 of QNX's classes, QGeometryView 2, QWaylandOutput 2: nothing to write |
| 9  | Abstract classes with no constructor              |    48 |     8 | |
| 24 | Values moved in (&&)                              |     4 |     4 | |
| 26 | Whole classes with no cute class (stand-ins)      |     4 |     0 | the 4 of QtWaylandCompositorQtShell, cute classes since the night of 2026-12-13 (P63) |
| 3  | Lists, maps, sets of types not made yet           |    13 |     2 | |
| 19 | Raw memory                                        |     5 |     2 | |
| 8, 15, 18, 23, 27, 28 | one each                       |    10 |     6 | |
|    | every other row                                   |   107 |     0 | |
|    | Total                                             |   392 |   115 | row 34, 20 on the morning of 2026-12-13, closed that day; row 26 that night |

Not a gap, apart (row 33): 48. The sorter leaves 65 of the 139
unsorted, as it does not know the words of the stubs written by hand on
2026-12-12; they are placed by hand above (see the Log).

## Problems yet to fix (2026-12-13; the one list)

What is wrong and not a gap: faults, failing tests, work begun and not
ended, and what waits for his word. A gap (something of Qt that
cutienator has not got) is in the tables around this section; a problem
(something cutienator has and that is wrong, unchecked or unfinished) is
here. Each has a number that stays; a problem fixed is struck from the
list in the session that fixes it, with a line in the Log. The reports
with every detail are in `tmp/keep/review/` (not in git).

Words used below: "the test of every class" is
`tests/test_library_walk.py`, written 2026-12-12. It makes an object of
every cute class with no arguments, calls every function of the class
that takes none, and connects every signal, each class file in a
program of its own. "Its C++ check" is `tests/library_twin.py`: for a
call that ends the program it writes the same call in C++ and runs it;
where C++ ends too, the end is Qt's own, and the call is listed in
`tests/library_walk_qt_ends.json` and left out from then on (713
calls). Neither has a name from him yet.

### A. Found by the test of every class (it fails on each of these)

- P1. Struck 2026-12-13: done, see the Log.
- P2. 1 ritual that a class file names is listed by no sigil file: the
  HTTP one, deferred by his word of 2026-12-13 ("Python likely has
  implementations parallel in the standard library"):
  QHttpServer.sendResponse (P10, P60). It was 83 until 2026-12-13, 13
  until that night, 7 until 2026-12-14. Of the other 6, by hand on
  2026-12-14: QStandardPaths cannot be made and says so;
  QJSEngine.toManagedValue stands on Qt's public template (P88); and 4
  rituals are written with their sigils, compiled since (three on his
  PC, the one of QtTaskTree on gcheap, 2026-12-14), and no test of
  every class names them any more: the copy constructors of QStaticByteArrayMatcherBase
  (QtCore) and QtTaskTree::GroupItem::GroupData (QtTaskTree), Qt's own
  'fixup' for a QValidator a program made (QtGui), and the constructor
  of QVideoFrame taking a QAbstractVideoBuffer (QtMultimedia).
- P3. Struck 2026-12-13: done, see the Log.
- P4. Struck 2026-12-13: done, see the Log (eldritch classes), and
  seen in the test of every class on gcheap the same evening: no call
  ends the program any more.
- P5. Struck 2026-12-13: done, see the Log. Five rituals handed over a
  new 'std::unique_ptr' where the class file takes the object itself;
  written by hand as SmartPointerExpert writes them, Summon of
  QtNetwork and QtGrpc on gcheap.
- P6. Struck 2026-12-14: cause found and mended, see the Log. As
  it stood: Two programs end badly as Python goes, after every call came
  back: the class files of Qt3DExtras::Quick::Qt3DQuickWindow
  ('corrupted double-linked list') and of Qt3DExtras::Qt3DWindow, in
  the test of every class on gcheap. The first does so in every run
  (-11 at 22:40 on 2026-12-13); the second did on 2026-12-12 and at
  19:45 on 2026-12-13, and ended well in the runs between and after.
  Narrowed on the night of 2026-12-13, by trial on gcheap, which has no
  debugger (his PC has one, and no Qt3D), each trial 20 runs
  (`tmp/keep/p6/`): a Qt3DWindow whose last reference is dropped before
  the program ends, so that its removal is carried out as Python ends
  ('CuteMixin._finishDeletes'), ends the program badly in 5 of 20 runs
  ("corrupted double-linked list", or a fault in memory), after
  Python's own end, where no Python function runs any more. Kept to the
  end of the program (20 of 20), or removed by 'deleteLater' while the
  program runs (20 of 20), it ends well. Of the calls the test of every
  class makes on the quick window, one alone ends the program badly, in
  2 of 3 runs: the window made and dropped at once; made, used once and
  dropped, it ends well. The same in C++ alone ends well in every one
  of 400 runs: removed by 'delete' or by 'deleteLater', at once or 50
  to 600 milliseconds later, with the application removed at the end
  or left, as Python leaves it. So Qt alone does not do it; what of
  cutienator's removal as Python ends meets Qt3D's threads badly is
  not found. Apart from it: 'show()' of a Qt3DWindow ends the program
  on a machine with no OpenGL, inside Qt (its renderer reads a QRhi
  that could not be made), which is Qt's own.
  QThread is done, 2026-12-13, see the Log: it had two causes. A
  QThread started and dropped ended the program (134); a thread that
  runs now holds its QThread (his word: "Yes, build it that way").
  And 'exec()' or 'run()' called with no thread started, on two
  QThreads, had Qt end the program when the second was removed
  ("free(): double free"), in a program of C++ alone as well; both are
  now refused in Python outside the thread of the QThread.
- P7. Struck 2026-12-17, his word "Yes, change it please": a signal hands a
  function what Qt passes for it to change or to answer. The 'QSqlRecord &'
  of 'QSqlTableModel. beforeInsert', 'beforeUpdate' and 'primeInsert', the
  request of 'QWebEnginePage.newWindowRequested' and 'navigationRequested',
  the QSessionManager of 'QGuiApplication.commitDataRequest' and
  'saveStateRequest', the event of 'QPointingDevice.grabChanged', the address
  of 'QCustom3DVolume.textureDataChanged' in two parts, and, found beside
  them, the authenticators of 'QAbstractSocket.proxyAuthenticationRequired'
  and 'QWebSocketServer.originAuthenticationRequired': twelve signals. It was
  worse than refused: where a program had brought in the class of the
  request, 'connect' went through and the first new window ended the program
  (139). By the rule of P102: what is kept of a value is the program's own
  copy after the call, an event is over, a QObject raises RuntimeError once
  Qt has removed it ('Signal._makeLender', '_callLent',
  'CuteMixin._cuteOfLent'). 'QueuedConnection' is refused there with
  ValueError: Qt warned and never called the function. Connecting an ordinary
  signal takes a twentieth longer, sending one the same.
- P8. What no test reaches. Measured 2026-12-26, 14:02, on gcheap, each test
  program noting every ritual it calls, with a screen and without one. Of the
  55,287 functions and constructors of Qt that cutienator has, tests that
  check the answer call 51,749 (50,070 at 11:45 the same day, 7,171 on the
  morning before, when there was no Charon), 1,413 of them in a tree of their
  own with QtOpcUa, QtMqtt and QtCoap. 2,955 are forms of C++ no class file
  uses, as what moves a value or the same for each type of number, and 240
  are of other systems: 138 of ActiveX, and 102 of six more packages.
  343 are left. 317 belong to what is deferred: 184 of QtBluetooth, 86 of
  QtGrpc and QtGrpcQuick, 47 of QtHttpServer. Of the other 26 one is tested
  in a program the count does not see ('QDBusServer(QObject*)'); 15 are
  refused on purpose, or C++ makes none either (eldritch classes, copies of
  classes with nothing in them, an address of C); 6 are of a class only
  QtTest makes; 4 want a camera or a security key with a PIN.
  Of the functions Qt calls in a class of a program, one for each Cute++
  class, tests meet 2,986 of 3,230 (2,941 before). His word of 2026-12-25:
  "get ready to create tests for *everything*".
- P9. The C++ check ran on Linux alone. On macOS and Windows the list of
  calls Qt ends itself may differ. On 2026-12-26 every ritual file whose
  package Windows has, 2,358, was compiled and joined for Windows on gcheap,
  with Qt's own files for it: all compile, and 76 of 78 packages join with
  nothing missing. QtGui lacks 56 newer functions of Vulkan there, which Qt's
  own build has not; the other is ActiveX, for the check alone. Nothing has
  been run there: the four horsemen have two new steps for it, "Run every
  test" and "Go through every class". macOS cannot be tried beforehand.

### B. Failing tests of the suite (gcheap, 2026-12-12: 155 of 158 files pass)

- P10. Struck 2026-12-13: the six tests are skipped as "HTTP,
  deferred" by his word; they come back with P60.
- P11. Struck 2026-12-13: done, see the Log.
- P12. Struck 2026-12-14: `bin/check_tests.py`, see the Log. As it
  stood: 'python -m unittest discover' is ended whole by one test that
  ends its program, as happened on 2026-12-12; the suite was run with
  each test file in a program of its own. No script in the repository
  does that yet (the one used is on gcheap, `d12_each.sh`).
- P13. Struck 2026-12-13: it was P84, see the Log.

### C. Changed on 2026-12-12 and not checked to the end

- P20. Struck 2026-12-14: stale, he committed all of it (ca4a75cab to 3504f1028).
- P21. Struck 2026-12-14: the four horsemen ran over them that day,
  and each of the four systems compiled every ritual, none left
  out; see the Log.
- P22. Signal: a function connected is not called while an exception
  of a function Qt called is kept (rule 2 of Rituals.keepException,
  new). `test_sync_task_raises_and_lets_go` was changed to say so. A
  change of what a program sees; he has not ruled on it.
  2026-12-20: left as it is, on my recommendation (his word of 00:23). His
  word 'call them' changes it. Seen again with P104: a queued call due in the
  same round of Qt's loop after a function raised is never made.
  HIS WORD 2026-12-20, about 03:35: "If Python raises everything fucking
  stops! EVERYTHING!" That is what it does: the loop of Qt stops, no other
  function of the program is called, and the error comes out of the line that
  started the loop ('app.exec()'). Settled as it is.
- P23. Struck 2026-12-14: done, see the Log.
- P24. Eleven rituals changed by hand to give Python a copy of a QHash
  or QMultiHash where they gave the address of Qt's own (ten of QtGrpc,
  QHttpServerRouter.converters): RitualGenerator still writes the
  address for a function declared 'const &' that gives a map, so a
  class run on a new such function brings the fault back. No test
  names the eleven; the test of every class covers two.
- P25. Struck 2026-12-14: read a second time, nothing wrong found,
  see the Log. As it stood: The cleanup of 2026-12-12 was stopped. Of its largest group, 11
  defects were mended and read by no second reader (compressEvent
  taken out again; QCborMap's pairs and iterators holding the map; the
  docstring of QAssociativeIterator.value; QHttpServerResponder moved from;
  QTouchEventSequence.stationary and QAccessibleInterface.relations;
  the tests of QRemoteObject locations; QUntypedBindable.observe with
  no handler; QTreeWidgetItemIterator of nothing;
  QDesignerLayoutDecorationExtension.insertWidget; RuntimeError of the
  sequential iterators). Their tests pass on gcheap.
- P26. Struck 2026-12-14: done, see the Log.
- P27. Struck 2026-12-14: done, see the Log.
- P28. Struck 2026-12-14: done, see the Log.
- P29. Struck 2026-12-14: not a fault that can be shown, see the Log.
- P30. Struck 2026-12-14: done, see the Log; what it left is under P61
  (QWindow's ritual file, not compiled yet).
- P88. Struck 2026-12-14: compiled and run on his PC, see the Log.

### D. Defects the cleanup listed and nobody began

As listed on 2026-12-12; not looked at again since.

Each in full in `tmp/keep/review/cleanup_open_20261212.json`, group
'g1', by the number in brackets.

- P40. Struck 2026-12-13: done with P70, see there.
- P41. Struck 2026-12-14: stale, see the Log.
- P42 [33]. The 82 calls of P2: QtStateMachine and 28 more class files.
- P43. Struck 2026-12-14: done, see the Log.
- P44 [16]. Struck 2026-12-14: written that day, and run on gcheap,
  where QtProtobuf is (`tests/test_ledger_cleanup_20261214.py`, 5 of
  5); see the Log.
- P45. Struck 2026-12-14: done, see the Log.
- P46. Struck 2026-12-14: compiled and run on his PC, see the Log.
  Left as it was: a class built on QXmlDefaultHandler cannot write
  'resolveEntity' anew (its Cute++ class takes no function for it;
  the road is in the docstring of the class).
- P47 [19]. Struck 2026-12-20, by hand. Qt3DRender::QAbstractTextureImage:
  still a stub, though
  CuteMixin has 'shared' now. Looked at on 2026-12-14 and left: it is
  two classes, not one. The image gives its generator as a shared
  pointer, and a generator a program writes is a class built on
  QTextureImageDataGenerator, a stub as well: it needs a Cute++ class
  of its own taking 'operator()' (which gives a shared pointer to a
  QTextureImageData), 'operator==' and the 'id' Qt's macro
  QT3D_FUNCTOR writes. Qt calls the generator on a thread of its
  render aspect, and only where it draws, which gcheap cannot (no
  OpenGL there): nothing but the making of the two objects could be
  run. Not written blind.
  Built by hand 2026-12-20, and struck (rows 8 and 9 of the remaining
  ledger). A program writes 'dataGenerator' in a class built on
  QAbstractTextureImage and '__call__', 'id' and, if it likes, '__eq__' in
  one built on QTextureImageDataGenerator; both Cute++ classes take them, and
  their constructors are rituals now. 'dataGenerator' gives a shared pointer
  ('shared' of 'CuteMixin._handBack'). Qt holds a generator by a shared
  pointer and removes it as its last copy goes: a generator of a program is
  kept from the first time Qt is handed it until then, so that Qt finds what
  the program wrote on its own thread, also where 'dataGenerator' makes a new
  one at each call, as C++ does; Python holds a weak pointer to it alone (a
  lasting copy would keep it for good), the copy handed last in each thread
  until the next, and the Cute++ destructor tells Python ('_cuteGone'). A
  generator Qt let go of is gone: handed again it raises RuntimeError.
  'CuteMixin._sharedOf' asks the object first for a copy of its own
  ('_shareAnew', None for every other class). Tried on gcheap, through the
  rituals Qt's C++ calls (gcheap has no OpenGL, so Qt3D draws nothing there
  and its own thread never calls a generator): an image asked by C++ makes a
  new generator and C++ calls it (an image of 5 by 2), two generators
  compared by '__eq__', a generator gone with Qt's last copy and its cute
  object with it, one the program holds raising RuntimeError once Qt let go
  of it, None given back (a pointer to none), a number given back (TypeError
  as the ritual returns), Qt's own QTextureImage giving its own generator,
  and a generator leaving 'id' unwritten refused.
- P48 [20]. Struck 2026-12-14: written that day, compiled on gcheap
  with nothing left out, and run there
  (`tests/test_ledger_p48_grpc_channel.py`, 6 of 6;
  `tests/test_stubs_by_hand_g11_qtgrpc.py`, 4 of 4); see the Log.
- P49 [21, 22]. Struck 2026-12-14: done, see the Log (two entries:
  the defaults and the text; then, on his yes, the bytes 'data' and
  the seven like it of QByteArray give).
- P50. Struck 2026-12-14: done, see the Log.
- P51 [24]. Looked at on 2026-12-14, see the Log: every line the
  cleanup named is gone or has its correcting line already. Left: a
  line of `by_hand.txt` marks the file it names as hand work for
  RetakeExpert, which then writes that ritual file never anew and
  brings it fewer new rituals; lines of 2026-12-05 name a ritual
  file's stem for work on its class file. 7 ritual files so marked
  hold no hand work: 'q_cbor_array', 'q_dir_listing' and
  'q_latin1_string' of QtCore, and the four streams of QtGrpc, whose
  hand ritual went on 2026-12-08. How many more of the lines of that
  day are such is not counted. Clearing a mark has the finishing
  class run write that file anew, so it is done with one, on gcheap,
  where what it writes can be seen. Apart, and left: 73 lines name
  class files that are in `archive/` since 2026-12-08, their record.
- P52 [25, 26]. Struck 2026-12-14: written that day, compiled on
  gcheap with nothing left out, and run there
  (`tests/test_gaps_20261212_standins.py`, 19 of 19); see the Log.
- P53. Struck 2026-12-14: done, see the Log.
- P54. Struck 2026-12-14: done, see the Log.
- P55. Struck 2026-12-14: done, see the Log.
- P56. Struck 2026-12-14: done, see the Log.
- P57. Struck 2026-12-14: done but for two that are no faults, see
  the Log.
- P58. On 2026-12-14 the last of its four, 'ritual_cute_text_new',
  was taken out; three are left. As it stood: Signal and Property,
  C++ that waits (the cleanup's last group,
  never begun): a meta-type for a Python object so that
  'Signal(object)' carries any; class infos of more than one line;
  Python properties in Qt's property system (done 2026-12-16, P128 and
  P129); 'ritual_cute_text_new',
  which nothing calls, taken out.
  Built 2026-12-20 on my recommendation, and struck: the last two of its
  three. 'Signal(object)', and a slot giving 'object', carry any object of
  Python: one Qt has no QVariant of crosses in a QVariant of cutienator's
  own, 'CutePythonObject' ('CuteValue.carryOf'), holding a number Python
  keeps the object under; every copy Qt makes shares it, and the last one
  going lets go of the object (a function of C handed by
  'ritual_cute_set_python_drop', taken back at Python's end); 'fromVariant'
  gives the very object back, also queued and from another thread. A class
  info may hold line breaks and backslashes: Python writes them escaped on
  one line, C++ reads them back ('cuteInfoText'); a NUL, and a tab or a line
  break in a name, stay refused. Four rituals in 'cute_slot_object.cpp';
  QtCore summoned, the 4 rituals more and none fewer. Five older tests held
  the refusals (changed). His word 'no' changes either.

### E. Waiting for his word

Each in full in `tmp/keep/review/for_him_20261212.json`.

- P60. QHttpServer.sendResponse (P10): a stub; an exception to Qt's
  public API alone; or the handlers after a request kept and run in
  Python (suggested).
- P61. 77 of the 2,233 ritual files read a private header of Qt
  (counted 2026-12-13). No decision of his: two settled designs answer
  46 of them. 32 hold code copied from Qt's source, which reads those
  headers (his order of 2026-11-29: missing code is copied, never a
  refused ritual). 14 read a '...global_p.h' alone, for a feature switch
  of Qt that wraps a ritual (his design of 2026-11-23: one text for
  every system, in Qt's own 'QT_CONFIG'). Left to look at file by file,
  by hand: 10 that read a '...global_p.h' and use no switch, 8 written
  by hand, 13 others (QtBluetooth 4, QtGraphs 2, and one each of
  QLoggingCategory, QVariant::PrivateShared, QPixmapCache::KeyData,
  QHttpServerRequest, QSslConfiguration, QNearFieldTarget
  ::RequestIdPrivate, QSerialPortInfo): each either needs the header
  for a public function, and keeps it, or does not, and loses it.
  Surveyed 2026-12-13 (`tmp/keep/p61_survey.py`, its table in
  `tmp/keep/review/p61_survey_20261213.txt`): 23 of the 31 hold no word
  of code from Qt's source. 11 of those 23 name something their private
  header declares (the 4 of QtBluetooth name QLowEnergyServicePrivate
  and QBluetoothServiceInfoPrivate; `cute_slot_object.cpp` names
  QMetaObjectBuilder, for Signal and Slot, his exception; QGraphsTheme
  names QQuickGradient; ...); 12 name nothing it declares, so they read
  it for a whole type or for nothing, which only a compile without the
  line tells: on gcheap.
  Done by hand on 2026-12-14, see the Log: of the 68 ritual files that
  read a private header that day, 14 read a '...global_p.h' for a
  feature switch, 40 hold code taken from Qt's source, and 14 were
  left. Of those 14, 7 lost the line with the rituals that needed it,
  which no class file called; 2 were whole ritual files of private
  classes and went to the archive; 5 keep it, each for a reason:
  `cute_slot_object.cpp` (Signal and Slot, his exception),
  `q_variant__private_shared.cpp` (the code of four functions) and the
  three `cute_namespace_meta_objects.cpp` (a namespace the header
  declares). `q_remote_object_replica.cpp` compiled on gcheap the same
  day, nothing left out. Struck 2026-12-14.
- P62. Struck 2026-12-13: done for all 35 classes, see the Log.
- P63. Struck 2026-12-13: done, see the Log.
- P64. Struck 2026-12-13: done, see the Log; what it left is P79.
- P79. 4 of the 884 abstract methods of the class files are kept by
  hand, have a ritual, and have no call to Qt written for an object Qt
  made: called on one they raise NotImplementedError. They are the four
  of QWindowsMimeConverter, which Windows alone has: to write by hand
  and to run in the four horsemen. Written by hand on 2026-12-14, see
  the Log: QIODevice.readData, QAbstractNativeEventFilter
  .nativeEventFilter, QScxmlCompiler.Loader.load,
  QDesignerFormWindowInterface.simplifySelection,
  QDesignerPromotionInterface.promotedClasses,
  QGrpcInitialMetadataInterceptor.onInitialMetadata and
  QGrpcTrailingMetadataInterceptor.onTrailingMetadata (the two of
  QtGrpc ran on gcheap on 2026-12-14). 7 more raise it for good: Qt declares them
  private, so nothing but Qt calls them. Done by hand on 2026-12-13:
  QValidator.validate, which the validator of a QSpinBox now answers.
- P80. Struck 2026-12-13: done, see the Log (the full class run on
  gcheap, 1,632 class files changed).
- P82. The class run raises on 4 classes of QtTaskTree ('ElseIfItem',
  'ElseItem', 'If', 'ThenItem'): "The compiler refuses the ritual file
  ... as it would be written ...: incomplete type
  'QtTaskTree::ConditionData' used in type trait expression". Their
  class files stay as they were, and work: a hand wrote the ritual
  files on 2026-12-06. Looked at on 2026-12-13 (the text the compiler
  refuses, kept by `tmp/keep/p80/p62_run.py` with PROBE set): for the
  assignment 'ThenItem::operator=', which Qt writes in its '.cpp' file,
  RitualGenerator's CopyExpert takes Qt's class 'ThenItemPrivate' along
  from that file, and not the class 'ConditionData' of the same file,
  which 'ThenItemPrivate' holds a list of. The compiler names the fault
  inside one of Qt's headers, so the settling finds no ritual and no
  piece of taken code to blame, and raises. The hand's ritual file
  carries both classes. To mend it CopyExpert would take along the
  class of the '.cpp' file that the compiler calls incomplete: a
  change to RitualGenerator for 4 classes, so not made (his rule of
  100); the 4 class files stay kept as they are at each class run.
  2026-12-20: left as it is, on my recommendation (4 files, below the rule of
  100). His word 'change CopyExpert' changes it.
- P83. Struck 2026-12-13: done, see the Log.
- P84. Struck 2026-12-13: explained, see the Log.
- P65. His decision of 2026-12-13 for the first 80 ("Yes, remove as
  recommended"), done the same day, see the Log. Left: 270 of the
  2,055 cute classes that a program can make, that are not built on
  QObject and that C++ cannot copy are still never removed by Python.
  208 of them have a destructor ritual and functions Qt calls itself
  (QGraphicsItem, QRunnable, QUndoCommand, QSGNode, QIconEngine, ...):
  Qt takes many of those over, as a scene its items, so who removes
  one has to be designed first. 62 have no destructor ritual
  (QStylePainter, QStringDecoder, the filters of QtSensors, ...).
  2026-12-20, on my recommendation (his word of 00:23): designed, and half
  built. The design: Python removes the object a program made of a class C++
  cannot copy whose functions Qt calls too, unless it was given to Qt first:
  by its address ('_addressOf'), in a list ('QList._handOver'), as what a
  function of the program gives back ('_giveAddress'), or with a parent.
  Looked at on his PC first: 278 such classes, 195 with a ritual removing
  them, 172 of those in packages his PC has; 168 of those, checked in C++,
  have a virtual destructor (the object of a program is of a Cute++ class)
  and none is a QObject (4 not checked: two of other systems, one of Vulkan,
  one with a header apart); every function of every class file taking one
  where Qt keeps it hands it with '_addressOf'. Built: ClassGenerator leaves
  these to Python ('isLeftToPython' without the rule of functions Qt calls;
  'TAKEN_AT_BIRTH' keeps 'QTextCodec' out, which Qt takes as it is made), and
  ClassText says so (a sample run of QRunnable writes the new words); by hand
  in 16 class files, an item of a scene, a layout of one and an undo command
  made with a parent is made at once and left to Qt, and so after
  'setParentItem', 'setGroup', 'setParentLayoutItem' and
  'setOwnedByLayout(True)'. Tried with the ritual set by hand
  ('tmp/keep/eldritch/twelve/p65_cases.py', each in a program of its own):
  alone, in a scene, with a parent, in a group, a layout, an undo stack, a
  runnable a pool ran, an icon engine, items of a class of the program: 9 of
  9 end well. Found with it: P188 (built) and P189. NOT YET: the 172 class
  files themselves, which a sample run of ClassGenerator writes (on gcheap,
  as for the first 80: his word to start it); the 83 with no ritual removing
  them; the 23 of packages his PC has not. His word 'keep' changes it.
  HIS WORD 2026-12-20, about 02:40, on this and on P189: "Leave a note that
  we will have to implement something on the Python side later." So the rest
  of P65 (who removes such an object without a crash, and the 172 class
  files) and P189 wait for that work on the Python side, by hand; nothing
  more now. Also his word: no trial hands Qt an absurd number again ("No more
  retard-maxing!").
- P81. Struck 2026-12-13: done. The class run keeps a member a hand
  wrote with the comment right above it, and dropped a comment that
  stood one blank line above: so written over 19 invented enumerating
  class names, and lost for two of them in the sample runs of the day.
  The blank line is taken out by hand in the 19 class files, so each
  comment is part of its member ('ClassGenerator._findMembers' gives
  it so for all 19); no tooling change.
- P66. Struck 2026-12-13: done, see the Log.
- P74. Struck 2026-12-13: done, see the Log.
- P75. Struck 2026-12-13: done on his PC, see the Log; what is not
  checked yet is P77.
- P76. Struck 2026-12-13: done, see the Log.
- P77. Struck 2026-12-13: checked on gcheap, see the Log.
- P78. `QtBluetooth/_quint128.py` is a class file ClassGenerator wrote
  for 'quint128', which the tree knows as no class, and no package
  lists it: PackageGenerator names it stale and leaves it. Found
  2026-12-13 with P1. To settle: a number of 128 bits is no cute class,
  so the file goes, unless something of QtBluetooth is handed one.
  Deferred by his word of 2026-12-13 ("The bluetooth thing is deferred
  for now").
- P67. Struck 2026-12-13: solved for Linux, see the Log.
- P68. Struck 2026-12-17, by hand, with no generator: a list, a set and a map
  insert, replace and take out. Qt's own QMetaSequence and QMetaAssociation
  change any container, and the lists and maps had a ritual giving theirs
  already; the 36 sets have one now, 5 lists and 2 maps that had none too,
  and five rituals of 'cute_containers.cpp' work on every one of them.
  'insert', 'removeAt', 'takeLast', 'indexOf', 'move', 'swapItemsAt' and some
  thirty more of a list, 'remove', 'contains', 'unite', 'intersect' and the
  signs of a set, 'take', 'remove', 'key', 'replace' and more of a map,
  'join', 'filter', 'sort' and more of a QStringList, and Python's 'x[0] =
  y', 'del x[0]' and 'm[key] = value'. A set is asked by its hash and a set
  and a map are read from each to the next: a map of 10000 took 1 s to read
  and takes 0.1. One map has no QMetaAssociation, 'QMap[int, QEventPoint]',
  as a QEventPoint cannot be made of nothing: there 'remove' raises
  NotImplementedError.
- P69. Struck 2026-12-13: done (his word: "You are correct about that
  refusal"). 'connect' refuses, with TypeError, a function of overloads
  none of whose forms takes what the signal hands over, as its
  docstring always said; a signal handing over a whole number was let
  through to a form taking a bool, since Python builds 'bool' on 'int',
  and each emission then raised 'DispatchException'. Mended in
  'Signal._typeFits': a bool fits a bool alone, either way.
  `tests/test_cute_signal.py`, 'test_a_whole_number_is_no_bool'.
- P70. Struck 2026-12-13: no decision of his, and done. Ruling (b)
  stands: Qt marks 'data_ptr()' internal in its documentation (qurl.cpp
  and qbytearray.cpp say '\\internal' over it, and QArrayDataPointer
  is in Qt's own list of classes not to document), so it is no part of
  Qt's public API. 11 of the 13 'data_ptr' functions of the class
  files were stubs saying why already; QVariant's gives
  'QVariant::Private', a public class with a cute class, and stays;
  QUrl's gave the address of the QUrlPrivate since 2026-12-12 and is a
  stub again, by hand (P40).
- P71. Struck 2026-12-13: no decision of his, and done on his PC. 6
  classes written by hand inside a class file ('const_iterator' and
  'const_reverse_iterator' of QVersionNumber, 'const_reverse_iterator'
  of QByteArray and of QString, 'key_value_iterator' and
  'const_key_value_iterator' of QCborMap) were in no '__late_names__':
  PackageGenerator took the classes from the tree, which knows none of
  them, so each went by the bare name of its class statement, three by
  the same one, and a 'WAIT' naming one would have waited for good.
  'PackageGenerator.getLateNames' now also reads the class files of the
  kept folder for a class inside another whose body names its
  '__qt_class__' ('_getInnerHandLateNames', tested); the six bodies
  name theirs, by hand; the table of QtCore has the six, written by the
  writer of PackageGenerator from its tables. Not run yet:
  PackageGenerator over every package on gcheap, which is to give the
  186 files as they are.
- P72. Struck 2026-12-13: done by hand, see the Log.
- P85. Struck 2026-12-14: mended, see the Log.
- P73. For his knowledge: two plugin ritual files read
  'qtmochelpers.h', which Qt installs and marks 'not part of the Qt
  API'.
- P89. A gRPC channel written in Python, a class of a program built
  on QAbstractGrpcChannel (a transport of its own), was given up by
  his decision of 2026-12-08, as Qt declares four of the five
  functions such a class writes private ('call', 'serverStream',
  'clientStream', 'bidiStream'). By the ruling of 2026-12-12 a Cute++
  class may fill in such a function where Qt's own public classes
  rely on it, as QGrpcHttp2Channel does here, so his decision alone
  keeps it out. It is 13 of the gaps: the 4 of row 24, 5 of row 16
  and 4 of row 9. The road is in the docstring of
  'QAbstractGrpcChannel.__init__'; the kinds it needs are there since
  P48. Deferred by his word of 2026-12-14 ("Defer those esoteric
  functionalities like http this or bluetoth that"), as HTTP (P60) and
  Bluetooth (P78).
- P90. Struck 2026-12-14: done on his yes ("yes to both", this and
  P49), see the Log. 'QFuture.then', 'onFailed' and 'onCanceled' take
  a function of Python, in the shape their stubs proposed.
- P95. New 2026-12-14, on his order "IMPLEMENT THE MISSING ELDRITCH
  CLASSES! Those in the archive were made under different
  assumptions." By his definition of 2026-12-13 a class Qt hands out
  to a program is eldritch whatever header declares it. The dev
  tooling ('DependencyTree.isPublicClass') takes a class of Qt's
  folders 'private', 'qpa' and 'rhi' for no class of the public API,
  writes no class file for it, and words a function naming it "not a
  gap". Such a class is written BY HAND, class file and ritual file,
  never by the generators and never out of `archive/` (his words).
  Written 2026-12-14: QRhi, QRhiResource, QRhiTexture,
  QRhiResourceUpdateBatch, QPlatformSurface (see the Log).
  Written 2026-12-14, later that evening: the 16 functions of Qt's
  public API in classes cutienator had that give or take a QRhi, a
  QRhiTexture or a QRhiResourceUpdateBatch (see the Log); with the 3
  of QSGTexture that is every one Qt's public headers declare.
  Written 2026-12-14, at night: QRhiCommandBuffer, QRhiRenderTarget
  and QRhiDepthStencilClearValue; 'initialize' and 'render' of
  QRhiWidget and of QQuickRhiItemRenderer, which a class of a program
  writes now; 'renderTarget' of both; and the four other functions
  of Qt's public API that give or take a QRhiRenderTarget or a
  QRhiCommandBuffer (see the Log). A program can clear what it draws
  into to a color; it cannot draw shapes yet.
  Written 2026-12-14, late at night: the thirteen classes a shape is
  drawn with: QRhiBuffer, QRhiViewport, QRhiScissor, QShader,
  QRhiShaderStage, QRhiVertexInputBinding, QRhiVertexInputAttribute,
  QRhiVertexInputLayout, QRhiSampler, QRhiShaderResourceBinding,
  QRhiShaderResourceBindings, QRhiRenderPassDescriptor and
  QRhiGraphicsPipeline, with the functions of QRhi,
  QRhiResourceUpdateBatch, QRhiRenderTarget and QRhiCommandBuffer
  that give or take them (see the Log). A program can draw a shape:
  shaders baked by Qt's tool 'qsb', corners in a buffer, a pipeline,
  and 'draw' in a pass.
  Written 2026-12-14, at about 22:00: the two structs Qt writes
  inside QRhiGraphicsPipeline, 'TargetBlend' and 'StencilOpState',
  each a class inside the cute class, with the seven functions of
  the pipeline that give or take them, so a program blends what it
  draws and uses the stencil test; and 'sampledTextures' and
  'textures' of QRhiShaderResourceBinding, for an array of textures
  in a shader (see the Log). Every function of Qt's
  QRhiGraphicsPipeline has a cute function now, save the iterators
  of C++.
  Written 2026-12-14, at about 22:25: QShaderVersion, QShaderCode
  and QShaderKey, value classes a program makes, with
  'QList[QShaderKey]' and the four functions of QShader that give or
  take them ('availableShaders', 'shader', 'setShader',
  'removeShader'): a program sees which forms a baked shader holds
  and reads, adds and removes one (see the Log).
  Written 2026-12-14, at about 23:00: QShaderDescription, a value
  class a program makes, with its eight enumerating classes and the
  six structs Qt writes inside it ('BlockVariable', 'InOutVariable',
  'UniformBlock', 'PushConstantBlock', 'StorageBlock',
  'BuiltinVariable'), each a class inside the cute class with the
  list of them; and 'description' and 'setDescription' of QShader: a
  program reads what a baked shader reads and writes (see the Log).
  Written 2026-12-14, at about 23:35: the nine functions of QShader
  for what 'qsb' notes about one form of a shader for the backends
  of Direct3D, Metal and OpenGL ('nativeResourceBindingMap', the
  'separateToCombinedImageSamplerMappingList' and
  'nativeShaderInfo', each with its setter and its remover), the two
  structs Qt writes inside QShader for them
  ('SeparateToCombinedImageSamplerMapping' with the list of them,
  'NativeShaderInfo'), each a class inside the cute class, Qt's
  'swap', and 'QMap[int, int]' of QtCore, which the second struct
  holds. Every function Qt's QShader has is there (see the Log).
  Written 2026-12-15, at about 00:25: the four value classes that
  describe an upload into a texture and a copy between textures
  (QRhiTextureSubresourceUploadDescription, QRhiTextureUploadEntry,
  QRhiTextureUploadDescription, QRhiTextureCopyDescription),
  'uploadTexture' and 'copyTexture' of QRhiResourceUpdateBatch
  taking them, and 'serializeLayoutDescription' of
  QRhiShaderResourceBinding with its number
  'LAYOUT_DESC_ENTRIES_PER_BINDING' (see the Log).
  Written 2026-12-15, at about 00:55: the three structs Qt writes
  inside QRhiTexture and QRhiBuffer ('NativeTexture', 'ViewFormat',
  'NativeBuffer'), each a class inside the cute class, with
  'nativeTexture', 'createFrom' and the four functions of a view
  format of QRhiTexture, and 'nativeBuffer' of QRhiBuffer (see the
  Log). Every function Qt's QRhiTexture and QRhiBuffer have is there.
  Written 2026-12-15, at about 02:15: 'supportedShadingRates',
  'addCleanupCallback' in its two forms and 'removeCleanupCallback'
  of QRhi (see the Log). The classes written leave out no function
  any more that needs no further class.
  Written 2026-12-15, at about 03:11: QRhiReadbackDescription and
  QRhiReadbackResult, with 'readBackTexture' and 'readBackBuffer' of
  QRhiResourceUpdateBatch (see the Log). Every function Qt's
  QRhiResourceUpdateBatch has is there.
  Written 2026-12-15, at about 04:03: QRhiRenderBuffer,
  QRhiShadingRateMap and QRhiTextureRenderTarget, the value classes
  QRhiColorAttachment and QRhiTextureRenderTargetDescription, the two
  structs Qt writes inside the first two ('NativeRenderBuffer',
  'NativeShadingRateMap'), the functions of QRhi that make them with
  'beginOffscreenFrame' and 'endOffscreenFrame', and
  'msaaColorBuffer' and 'depthStencilBuffer' of QRhiWidget and
  QQuickRhiItemRenderer (see the Log). A program draws into a texture
  with no window and no Qt Quick.
  Written 2026-12-15, at about 04:32: QRhiSwapChain and
  QRhiSwapChainRenderTarget, the structs QRhiSwapChainHdrInfo and
  QRhiSwapChainProxyData, 'newSwapChain', 'beginFrame', 'endFrame'
  and 'updateSwapChainProxyData' of QRhi, and 'swapChain' of
  QQuickWindow (see the Log). A program draws into a window, and
  reads back what the window shows.
  Written 2026-12-15, at about 05:08: QRhiComputePipeline, with
  'newComputePipeline' of QRhi and 'setComputePipeline' of
  QRhiCommandBuffer, so that a program has the graphics card
  calculate without drawing; and the structs QRhiDriverInfo and
  QRhiStats, with 'driverInfo' and 'statistics' of QRhi: which
  graphics card it is, and how much memory is in use (see the Log).
  Written 2026-12-15, at about 05:46: what a program makes a QRhi with
  and what one draws with, QRhiInitParams and QRhiNativeHandles,
  which are empty, and those of OpenGL (QRhiGles2InitParams,
  QRhiGles2NativeHandles) and of the Null backend built on them; with
  'create' for OpenGL, 'probe' and 'nativeHandles' of QRhi, and
  'nativeHandles' of QRhiCommandBuffer and QRhiRenderPassDescriptor
  (see the Log).
  Written 2026-12-15, at about 06:15: the same for Vulkan, Direct 3D 11
  and 12 and Metal: the parameters and the handles of each, what each
  but Direct 3D 11 records a QRhiCommandBuffer into, what Vulkan knows
  a QRhiRenderPassDescriptor by, and QRhiVulkanQueueSubmitParams with
  'setQueueSubmitParams' of QRhi. So 'create', 'probe' and
  'nativeHandles' know each of Qt's six backends (see the Log).
  Written 2026-12-15, at about 06:51: QRhiAdapter, a graphics card, with
  'enumerateAdapters' of QRhi, the form of 'create' that takes one, and
  'QQuickGraphicsDevice.fromRhiAdapter' (see the Log). QRhi leaves
  nothing of Qt's out now.
  Written 2026-12-15, at about 07:18: QPlatformScreen, what Qt's platform
  has behind a QScreen, with its struct Mode, and QPlatformCursor, the
  pointer of the mouse, with 'QScreen.handle' and
  'QPlatformSurface.screen' (see the Log). QPlatformSurface leaves
  nothing of Qt's out now.
  Written 2026-12-15, at about 14:54: QPlatformWindow, what Qt's platform
  has behind a QWindow, and QPlatformOffscreenSurface, what it has behind
  a QOffscreenSurface where it needs no hidden window, with 'handle' of
  both (see the Log). So 25 of the 27 below are left, and 4 more seen
  since in the headers of those, written along with the class that hands
  them out: QPlatformMenuItem, QPlatformTextureList,
  QPlatformGraphicsBuffer and QPlatformBackingStoreRhiConfig. 29 in all.
  Written 2026-12-15, at about 15:32: QPlatformNativeInterface, what Qt's
  platform has of the system's own, as the connection to X11, with
  'platformNativeInterface' of QGuiApplication (see the Log). 28 are left.
  Deferred on 2026-12-15 by his word ("defer the
  QPlatformOpenGLContext"): QPlatformOpenGLContext, what Qt's platform has
  behind an OpenGL context ('QOpenGLContext.handle' and 'shareHandle'). It
  is taken up on his word alone; the other 27 stay as they were.
  Written 2026-12-15, at about 17:28: QPlatformBackingStore, what Qt's
  platform has behind a QBackingStore, with 'handle' of QBackingStore,
  and with it QPlatformTextureList, QPlatformBackingStoreRhiConfig and
  QPlatformGraphicsBuffer (see the Log). 23 are left beside the deferred
  one.
  Written 2026-12-15, at about 18:01: QPlatformPixmap, what Qt's platform
  has behind a QPixmap, with 'handle' of QPixmap and the QPixmap made of
  one (see the Log). 22 are left beside the deferred one.
  Written 2026-12-15, at about 19:14: QPlatformVulkanInstance, what Qt's
  platform has behind a QVulkanInstance, with 'handle' of
  QVulkanInstance (see the Log). 21 are left beside the deferred one.
  Written 2026-12-15, at about 20:02: QPlatformMenu, the menu Qt's platform
  has behind a QMenu, with QPlatformMenuItem and QPlatformMenuBar,
  'platformMenu' and 'setPlatformMenu' of QMenu and 'platformMenuBar' of
  QMenuBar (see the Log). 18 are left beside the deferred one: 2 of
  Vulkan's functions and the 16 of headers whose names end in '_p.h'.
  Written 2026-12-15, at about 20:43, the first two of those 16:
  QQuickCloseEvent, with the signal 'closing' of QQuickWindow, and
  QGraphicsEffectSource, with 'source' of QGraphicsEffect (see the Log).
  16 are left beside the deferred one.
  Written 2026-12-15, at about 22:44: QPlatformVideoSink of QtMultimedia,
  what Qt has behind a QVideoSink, with 'platformVideoSink' of QVideoSink
  (see the Log). 15 are left beside the deferred one.
  Written 2026-12-15, at about 23:27: QPlatformMediaRecorder of QtMultimedia,
  what Qt has behind a QMediaRecorder, with 'platformRecoder' of
  QMediaRecorder; and QMediaEncoderSettings of the same header, which its
  'record' takes and a program can make: it was not among those counted. 14
  are left beside the deferred one.
  Written 2026-12-16, at about 05:05: QQuickShapeGradient of QtQuickShapes,
  what a QAreaSeries of QtGraphs is filled with, with 'gradient',
  'setGradient', 'selectedGradient' and 'setSelectedGradient' of QAreaSeries
  and its two signals; and what it needs, not among those counted: the two
  classes it is built of, QQuickGradient and QQuickGradientStop of QtQuick,
  and the three QML makes, QQuickShapeLinearGradient,
  QQuickShapeRadialGradient and QQuickShapeConicalGradient. 13 are left
  beside the deferred one.
  Written 2026-12-16, at about 05:57: QGraphsView of QtGraphs, the graph
  itself, with 'graph' of QAbstractSeries (see the Log). 12 are left beside
  the deferred one.
  Written 2026-12-16, at about 07:03: QCustomSeriesData of QtGraphs, one
  item of a QCustomSeries, with 'dataItems' of that. 11 are left beside the
  deferred one.
  Written 2026-12-16, at about 08:35: QQmlComponentAttached of QtQml and
  QQmlWebChannelAttached of QtWebChannelQuick, what stands behind 'Component'
  and 'WebChannel' in an object of QML, with 'qmlAttachedPropertiesObject',
  'QQmlComponent.qmlAttachedProperties',
  'QQmlWebChannel.qmlAttachedProperties' and
  'QQmlWebChannel.registeredObjects'. 9 are left beside the deferred one.
  Written 2026-12-16, at about 19:02: QQuickWebEngineScriptCollection of
  QtWebEngineQuick, the scripts a profile or a view of Qt Quick's web engine
  runs in its pages, with 'QQuickWebEngineProfile.userScripts'. 8 are left
  beside the deferred one.
  Written 2026-12-16, at about 20:29: QQuickWebEngineView of
  QtWebEngineQuick, the web view of Qt Quick, with
  'QQuickWebEngineDownloadRequest.view', and QQuickWebEngineFrame, which it
  hands out. 7 are left beside the deferred one. The view hands out 11 more
  that cutienator has not, each coming as the QObject it is:
  QQuickWebEngineSettings and QQuickWebEngineAction, and, by its signals,
  QQuickWebEngineAuthenticationDialogRequest,
  ...JavaScriptDialogRequest, ...ColorDialogRequest, ...FileDialogRequest,
  ...TooltipRequest, ...TouchSelectionMenuRequest, ...NewWindowRequest (as
  the QWebEngineNewWindowRequest it is built on), and
  ...ClientCertificateSelection with ...ClientCertificateOption.
  Written 2026-12-17, at about 05:20: those 11, so that a program answers
  'confirm' and 'prompt' of a page, a password, a color, files and a
  certificate, then or later. Qt leaves such a request to the garbage
  collector of QML, which took it from a program that held it: its cute
  object has it by a value of QML now, as a variable of QML does
  ('WebRequest'). 7 are left beside the deferred one.
  Counted 2026-12-15, at about 07:18: 27 classes a public function of Qt
  hands a program that cutienator lacks, found by reading the headers
  of every package by patterns (`tmp/keep/eldritch/survey/`) and
  looking at each name found:
  9 of the folder 'qpa', as QPlatformScreen: QPlatformWindow
  ('QWindow::handle', written), QPlatformBackingStore (written),
  QPlatformOffscreenSurface (written),
  QPlatformOpenGLContext (deferred), QPlatformPixmap (written),
  QPlatformVulkanInstance (written),
  QPlatformNativeInterface (written), QPlatformMenu (written),
  QPlatformMenuBar (written);
  16 of headers whose names end in '_p.h': QCustomSeriesData and
  QGraphsView of QtGraphs (both written), QQuickShapeGradient ('QAreaSeries::
  gradient', written), QGeoMappingManager of QtLocation
  (written),
  QGraphicsEffectSource
  (written),
  QTextEngine (written), QPlatformMediaCaptureSession (written),
  QPlatformMediaRecorder
  (written) and
  QPlatformVideoSink (written) of QtMultimedia, QQmlComponentAttached and
  QQmlWebChannelAttached (both written), QQuickCloseEvent (the argument of
  the signal
  'QQuickWindow::closing'; written), QQuickWebEngineView and
  QQuickWebEngineScriptCollection (both written), QTestTable,
  QWaylandIntegration;
  2 Qt writes as it is built: QVulkanFunctions and
  QVulkanDeviceFunctions, which 'QVulkanInstance.functions' and
  'deviceFunctions' give (both written).
  Looked at and no class a program meets: QBindingStatusAccessToken,
  QFileDialogArgs, QGenericRunnable, QQmlCustomParser,
  QOpcUaClientImpl, QOpcUaNodeImpl, QOpcUaHistoryReadResponseImpl,
  QOpcUaX509ExtensionData, QRemoteObjectPendingCallData. Deferred with
  gRPC: QQmlGrpcMetadata.
  Written 2026-12-17, at about 11:10: QShaderBaker of QtShaderTools
  ('rhi/qshaderbaker.h', found 2026-12-14), a class a program makes, which
  bakes a QShader of a shader's source while the program runs. Every function
  of it: 19 rituals. A triangle drawn with two shaders it baked is the very
  picture drawn with those of the tool 'qsb'. Refused, where Qt goes on
  without looking: None for a device, which ended the program, and the four
  languages Qt's baker does not write, as 'DxbcShader'. Qt's documentation
  says an error shows the name of the source; no error of Qt 6.12.0 does, in
  C++ neither.
  Written 2026-12-17, at about 19:08: QGeoMappingManager of QtLocation, with
  'QGeoServiceProvider.mappingManager', and what it hands out and speaks of:
  QGeoMap and QGeoProjection, eldritch, and QGeoMapType,
  QGeoCameraCapabilities and QGeoCameraData, which a program makes. 129
  rituals. Tried on Qt's plugin 'itemsoverlay' alone, as 'osm' asks a server
  of the network. Refused, as each ended the program: a QGeoMapType with a
  number below 0, given to a map of C++ or of QML, and a type given to a map
  whose service is gone. Left out: 'addMapItem', 'removeMapItem' and
  'clearMapItems' of QGeoMap, for a plugin that draws the items by itself,
  which neither of the two Qt installs does. A QPointF stands for Qt's
  private class QDoubleVector2D, as in the 'Map' of QML, and a tuple of three
  floats for QDoubleVector3D. 6 are left beside the deferred one.
  Written 2026-12-17, at about 20:04: QPlatformMediaCaptureSession of
  QtMultimedia, with 'QMediaCaptureSession.platformSession', and what it
  hands out: QPlatformCamera, QPlatformSurfaceCapture,
  QPlatformVideoFrameInput and QPlatformImageCapture, the
  QPlatformVideoSource three of them are built on, eldritch, and
  QImageEncoderSettings, which a program makes. 112 rituals. By them a
  program has each picture of a camera or a screen as it comes
  ('newVideoFrame'). Tried with Qt's plugin for FFmpeg on the screen of
  'offscreen', and the session and a QCamera with that for GStreamer. Left
  out: the setters of the session, Qt's own wiring, as the plugin went on
  reading what was gone and ended the program; 'setAudioInput',
  'setAudioBufferInput' and 'setAudioOutput', whose objects Qt hands to no
  program, so QPlatformAudioInput, QPlatformAudioBufferInput and
  QPlatformAudioOutput are not written; two signals that hand over a
  'QPointer' and a 'std::optional', which the public classes send in plain
  types. Refused, as 'QScreenCapture.screen' ended the program after it: a
  window as the source behind a QScreenCapture. 5 are left beside the
  deferred one.
  Written 2026-12-17, at about 21:11: QTextEngine of QtGui, which
  'QTextLayout.engine' gives: how wide a piece of a text is and the box
  around it, where a line may break, a text cut to a width, the places of a
  cursor in a line as they are seen. 57 rituals. Left out: what takes or
  gives a QScriptItem, a QScriptLine, a QGlyphLayout or a QFontEngine,
  structs of Qt's own drawing, of which QTextLine and QGlyphRun say what is
  in them. Refused, as Qt reads it without a look: a letter or a piece the
  text has not, a line there is none of or that has no width yet. 4 are left
  beside the deferred one: QVulkanFunctions, QVulkanDeviceFunctions, and two
  that need a package cutienator has not, QTestTable and QWaylandIntegration.
  Written 2026-12-17, at about 21:58: QVulkanFunctions and
  QVulkanDeviceFunctions of QtGui, which 'QVulkanInstance.functions' and
  'deviceFunctions(device)' give, where they gave an address: the 230
  functions of Vulkan itself, 26 and 204, from version 1.0 to 1.4. All of
  them, a ritual each, laid out from Qt's header; a ritual more says how
  large a struct is. A handle is its number; a single handle or number that
  Vulkan gives through an address comes back beside the result; a struct is
  memory of the program, as a structure of 'ctypes', as cutienator has no
  class for one. Neither Qt nor Vulkan looks at what it is handed, so what
  Vulkan's own list ('vk.xml') calls wanted is looked at first: a handle of
  0, None or a memory that is too short raise ValueError, and a function the
  driver has not raises NotImplementedError; tried without the checks, no
  struct, a handle of 0 and a function of a later version ended the program.
  An object ends with 'destroy', 'create', 'resetDeviceFunctions' and
  'vkDestroyDevice'. As in C++, the functions of the device of a QRhi that is
  gone end the program where they were used before. Tried by Vulkan on the
  processor: bytes copied from one buffer into another, and a triangle drawn
  in a QVulkanWindow. 2 are left beside the deferred one, and both need a
  package cutienator has not: QTestTable and QWaylandIntegration. QTestTable
  was deferred the same evening, with its package, by his word (P133).
  Deferred 2026-12-19: QWaylandIntegration, with the package QtWaylandClient
  it needs, under his rule of 2026-12-14 for Qt's wrappers of outside systems
  ("Defer those esoteric functionalities like http this or bluetoth that").
  The public part of QtWaylandClient is QWaylandClientExtension, for a
  program's own extensions of the Wayland protocol, built from libwayland's
  structs of C ('wl_interface', 'wl_registry'); 'integration()' hands out
  QWaylandIntegration, a QPlatformIntegration, which cutienator has not
  either. PySide6 has no QtWaylandClient. Seen in Qt's source: made on any
  platform but 'wayland', a QWaylandClientExtension makes a
  QWaylandIntegration of its own, which connects to the Wayland display the
  environment names.
  Looked at 2026-12-22, the last 7 named for it: QQuickGraphsBars,
  QQuickGraphsScatter, QQuickGraphsSurface, QPlatformAudioInput,
  QPlatformAudioOutput, QPlatformAudioBufferInput and QOpenGLTextureHelper
  are private: each function that gives or takes one ('graphBars',
  'graphScatter', 'graphSurface', 'handle', 'platformAudioBufferInput',
  'textureFunctions', 'setTextureFunctions') Qt declares 'private', so a
  program can neither make one nor reach one. Nothing to write.
  QSSGRenderGraphObject was written the same day (P197). Of the 7 classes
  QSSGRenderContextInterface gives, QSSGDebugDrawSystem is written and
  the other 6 are left out by his word, see P213.
  Besides these, not there yet, known so far: the
  18 classes the class files call "kept out of Qt's public API" (12
  'Dom...' classes and QtResourceSet of QtDesigner, QPostEventList,
  QSSGRenderGraphObject, QGeoMappingManagerEngine,
  QJSList, QQmlV4Function; QRhiCommandBuffer was the 19th and is
  written): for each, look whether a public function
  of Qt gives or takes its objects; where one does, it is eldritch
  and is written by hand.
- P127. Found and struck 2026-12-16, by hand: an object handed to a
  QQmlListProperty, as by 'item.data().append(child)', kept its Python side
  after Qt had removed it, until some later call elsewhere looked for such
  ones: of 6000 put into a list, taken out and removed, 5279 stayed. The
  list looks itself now, each time it takes one ('Ugly.releaseGone' in
  'QQmlListProperty._listObject').
- P126. Found and struck 2026-12-16, by hand: 'setParent' on an object Qt
  hands out, goes on using and removes itself. With another parent it went
  together with that, and the next use by Qt ended the program: 8 classes
  tried, as the QPlatformVideoSink of a QVideoSink, the theme every graph has
  of its own and the source of a graphics effect. 'QObject.setParent' raises
  RuntimeError there, as 'deleteLater' does since P112. The gradient of a
  shape or a QAreaSeries and the stops of a gradient take another parent all
  the same ('__takes_other_parent__'): what has them lets go of them.
- P161. Found 2026-12-17, open, older: a signal a class of a program declares
  with an event, 'pressed = Signal(QKeyEvent)', raises TypeException as it is
  sent: Qt copies no event for a signal. What it should do is to be shown to
  him first: hand the event over by its address for the call alone, as Qt's
  own 'grabChanged'. HIS ANSWER 2026-12-20, 00:21: "Lend it": each connected
  function gets the event emitted, for the call alone; one read after is
  refused with RuntimeError, never a crash. To build.
  Built 2026-12-20, on his pick ('Lend it'), and struck. A signal of a
  program declares an event to Qt as 'const QKeyEvent*'
  ('Signal._parameterNameOf'), the emission hands its address
  ('_makeArgument'), and each connected function, and a slot of a program Qt
  calls by name ('_callClassSlot'), gets it lent for the call
  ('_makeLender'): one Qt lent, as the event of 'timerEvent', raises
  RuntimeError where it is kept past the call; one the program made stays its
  own. Another event, None or a number is refused (TypeError), and so is
  'QueuedConnection' (ValueError), as for all that is lent. Before, each of
  the 4 cases raised TypeException as the signal was sent. His word 'copy' or
  'refuse' changes it.
- P332. Found by Charon and mended 2026-12-26, by hand: 'QClipBlendValue(clip)'
  took the clip for the parent. Of two forms that both take an object C++
  takes the closer, and Python the first, which was the wider: a clip is a
  QNode. All 21,946 names with several forms were looked at (a wider form
  before a closer one): 45 have one. In the 44 others the right one is
  taken: the class itself is matched first (17), both do the same (13), the
  class's own form hides that of its base, as in C++ (9), or it is refused,
  as in C++ (5: a 'Q3DBars' and three like it of an OpenGL context, and a
  tuple handed to 'qmlInfo').
- P367. Found by a test by hand and mended 2026-12-26, by hand: an object Qt
  had made was given a class of Qt 3D that has the same bare name:
  'menu.children()' gave each QAction as the 'QAction' of Qt3DInput, whose
  'text' is another thing, and 'findChildren(QAction)' found none of them; so
  with the QCamera of QtMultimedia, the QAbstractAnimation and the
  QAnimationGroup of QtCore. The class has to have the whole name Qt gives,
  'QAction' or 'Qt3DInput::QAction'. All 936 classes with a meta-object were
  looked up by it. See 'tests/QtWidgets/test_widgets_qt_made.py'.
- P366. Found by a test by hand and mended 2026-12-26, by hand:
  'QJsonValueConstRef.rebind(other)' took the place of the other one and
  stayed with its own array: it read the first array at the place of the
  second. See 'tests/QtCore/test_last_parts.py'.
- P365. Found by a test by hand and mended 2026-12-26, by hand: the property
  or the method of a value by its name, 'property.readOnGadget(place)', took
  the address of a QGeoCoordinate and refused the QGeoCoordinate itself,
  which C++ takes with '&'. 'readOnGadget', 'writeOnGadget', 'resetOnGadget'
  and the forms of 'invokeOnGadget' with QGenericArgument take it now; a
  value of another class is refused with TypeError. See
  'tests/QtCore/test_tools_at_work.py'.
- P364. Found by a test by hand and mended 2026-12-26, by hand: a QNoDebug,
  which takes anything and says nothing, refused all but a number. See
  'tests/QtCore/test_inner_parts.py'.
- P363. Found by a test by hand and mended 2026-12-26, by hand: an event
  given to 'QScxmlStateMachine.submitEvent' or
  'QScxmlInvokableService.postEvent' was the machine's from then on, which
  removed it, and the program's object stood for memory that was gone:
  reading it, or submitting it once more, as one does with a 'press' that is
  sent often, ended Python at times. Qt gets a copy now, and the event stays
  the program's. One that Qt gives a service of a program goes with its
  Python object. See 'tests/QtScxml/test_services_and_data.py' and
  'tests/test_ledger_p344_small_ends.py'.
- P362. Found by a test by hand and mended 2026-12-26, by hand: where a
  function of a program raised that Qt had called, Python ended as soon as Qt
  asked for an object in the same call. While an exception is on its way out,
  no function of the program is asked, and Qt runs its own; an abstract
  method has none, so Qt was given no object, and read there:
  'QLayout::indexOf' asks 'itemAt(i)->widget()' of any QLayout a program
  writes, and Qt Designer the 'editor()' of its tools. An abstract method
  that gives an object, memory or a shared pointer is asked all the same now.
  See 'tests/test_ledger_p344_small_ends.py' and
  'tests/QtDesigner/test_real_designer.py'.
- P361. Found by a test by hand and mended 2026-12-26, by hand: 'childAt' of
  the interface of the application ended the program while there was a window
  whose 'accessibleRoot' gave an interface Qt had not been told of: C++ asks
  a child that is not there where it is. RuntimeError now, which names
  'QAccessible.registerAccessibleInterface'. See
  'tests/QtGui/test_accessible_of_a_program.py'.
- P360. Found by a test by hand and mended 2026-12-26, by hand; the target
  files of QtQuick and QtDesigner are to be summoned anew: 'flags' of a
  program's class built on QSGRenderNode was never called, and so 'cursor' of
  one built on QDesignerFormWindowInterface. C++ waited for the 'flags' of
  QSGNode and the 'cursor' of QWidget, which are other functions of the same
  name. All 17,047 names C++ waits for were compared with those of the class
  files: no other is like it. See 'tests/QtQuick/test_materials.py' and
  'tests/test_gaps_20261212_designer.py'.
- P359. Found by a test by hand and mended 2026-12-26, by hand; the target
  files of QtDataVisualization and QtGraphs are to be summoned anew:
  'QLogValue3DAxisFormatter.recalculate' ended the program while nobody had
  asked for the labels of its axis, as a graph does: the range is 0 until
  then, and C++ makes a list of no size, there as here. RuntimeError now. See
  'tests/test_ledger_p344_small_ends.py'.
- P358. Found by a test by hand and mended 2026-12-26, by hand:
  'engine.registerAspect("input")' of Qt 3D did nothing as long as the
  program had used no class of Qt3DInput, and so with 'logic' and
  'animation': an aspect makes its name known as its target file is opened,
  and an engine takes the names there are as it is made. The target files of
  the four packages with aspects are opened first now. See the same test.
- P357. Found by a test by hand and mended 2026-12-26, by hand:
  'QProtobufMessageDeleter()(message)' ended the program where
  'constructByName' had given the message: Qt removed it, and Python once
  more. The pointer Python holds is let go of instead, and the message says
  that it is gone. See 'tests/QtProtobuf/test_messages_that_are_there.py'.
- P356. Found by a test by hand and mended 2026-12-26, by hand:
  'app.nativeInterface(QNativeInterface.QX11Application)' gave None on X11,
  and that of Wayland on Wayland: QCoreApplication was asked, which knows
  Android alone, and not QGuiApplication. See
  'tests/QtGui/test_beneath_on_wayland.py'.
- P355. Found 2026-12-26 and mended by hand: a copy read what the other had
  become. 'b = QPointF(a); a.setX(9)', and 'b.x()' was 9: the C++ object of a
  value is made at its first use, and the other was read only then. So with
  48 of the 736 classes that have a copy (QPointF, QCborValue, QJsonValue,
  the lists, eight of QtTaskTree), and with what is made of a list or of
  memory. Whatever is made of another object, a list, a dict or memory is
  made at once now ('_readsOthers'); what is made of numbers and text waits
  as before. See 'tests/cute/test_made_at_once.py'.
- P354. Found by a test by hand and built 2026-12-26, by hand: the signal
  'done' of 'QtTaskTree.QTaskInterface', the one of the 3,649 signals the
  class files name that had no function behind it. See
  'tests/QtTaskTree/test_recipes_and_wrappers.py'.
- P353. Found by a test by hand and built 2026-12-26, by hand; the target
  file of QtTaskTree is to be summoned anew: 'If(first) >> Then([a]) >>
  ElseIf(second) >> Then([b]) >> Else([c])' could not be written, as none of
  the classes had '>>', though the rituals were there. A group takes the
  whole as it takes a task. The C++ objects of the ten classes are removed
  with the Python ones now; before, each stayed for good. See the same test.
- P352. Found by a test by hand and mended 2026-12-26, by hand:
  'QRandomGenerator(begin, end)' and 'QRandomGenerator64(begin, end)' with
  two addresses took the second for a length, and the program ended for want
  of memory. See 'tests/QtCore/test_small_parts.py'.
- P351. Found by a test by hand and mended 2026-12-26, by hand:
  'QAbstractEventDispatcher.TimerInfoV2.interval' could be read and not
  written. See the same test.
- P350. Found by a test by hand and mended 2026-12-26, by hand: a program's
  QWaylandSeat that wrote 'initialize' and handed it on got no keyboard, no
  pointer and no touch, and nobody said so: the look of P272 waited for the
  compositor to be created, which 'create' says only once it is through. See
  'tests/QtWaylandCompositor/test_own_compositor.py'.
- P349. Found by a test by hand and built 2026-12-26, by hand: the form of
  'QTextLine.cursorToX' that reads a place and writes the one it took there:
  'at = ctypes.c_int(2); line.cursorToX(at)', as '&at' in C++. See
  'tests/test_ledger_p344_small_ends.py'.
- P348. Found by a test by hand and mended 2026-12-26, by hand:
  'QDBusConnection.objectRegisteredAt' gave an object of cutienator's own,
  and not that of the program, where that has slots. See
  'tests/QtDBus/test_on_a_bus.py'.
- P347. Found by a test by hand and mended 2026-12-26, by hand; the target
  files of eight packages are to be summoned anew: 'QMetaMethod.fromSignal'
  and 'QMetaObject.staticMetaObject' refused 14 classes a program cannot
  make, as QClipboard, QInputMethod, QDBusConnectionInterface and
  QNetworkInformation. See 'tests/QtDBus/test_on_a_bus.py'.
- P346. Found 2026-12-26 and mended by hand: 27 classes whose constructor
  reads the clock, a file or what the program has set, or does something, had
  their C++ object made at the first use: 'QDeadlineTimer(1000)' ran from
  there, 'QFont()' and 'QLocale()' were those of later, 'QImage(name)' the
  file as it was later, and 'QTemporaryDir()' made no folder until it was
  asked. They are made at once now ('__prompt_classes__'), as every QObject
  is. See 'tests/cute/test_made_at_once.py'.
- P345. Found by a test by hand and built 2026-12-26, by hand; the target
  file of QtMultimedia is to be summoned anew: a program's
  QAbstractVideoBuffer could give no picture, as 'MapData' had one of its
  four parts: 'bytesPerLine', 'data' and 'dataSize' are lists of four now,
  one for each plane. The memory a program gives is measured against what Qt
  reads for the format of the frame, ValueError where it would read past it,
  and kept until 'unmap'. See 'tests/QtMultimedia/test_waves.py'.
- P344. Found by a test by hand and mended 2026-12-26, by hand; the target
  files of QtWidgets and QtHelp are to be summoned anew: a program's class
  could not write 'initStyleOption' of a QHeaderView nor 'open' of a
  QWaveDecoder: a class below has one of the same name with another
  signature, which C++ hides. 'super().initStyleOption(option)' called itself
  without end. 'nativeEvent' of three widgets of QtHelp could not be written
  either. All 1,232 classes a program can build on, with 1,981 functions Qt
  calls itself, were looked through. See 'tests/QtMultimedia/test_waves.py'
  and 'tests/test_ledger_p344_small_ends.py'.
- P343. Found 2026-12-26 and built by hand; the target files of eight
  packages are to be summoned anew: what 'debug << value' and
  'QDebug.toString' refused or wrote as a number, though C++ has an operator
  for it.
  - What C++ writes by its address: an event, 'qDebug() << event', was
    refused, and a widget, a window, a screen, an action was written as any
    QObject. 22 classes say which operator of Qt writes them
    ('__said_by_address__'), and those built on them follow the nearest. An
    event of another class than its type says is refused with ValueError, as
    C++ reads past its end.
  - 22 classes of Qt's rendering layer (QRhiViewport, QShaderKey, ...) and
    QEventPoint were refused, and members of 14 enumerating classes, as
    'QAudio.Error.OpenError', were written as numbers.
  - A QDataStream takes a QCborSimpleType, and a QModbusPdu as such.
  - See 'tests/QtCore/test_said_by_an_operator.py'; the texts are C++'s.
- P342. Found by a test by hand and mended 2026-12-26, by hand: a QTextStream
  refused a 'qfloat16' and a QDomNode. See 'tests/QtCore/test_small_parts.py'
  and 'tests/QtXml/test_documents_changed.py'.
- P341. Found by a test by hand and mended 2026-12-26, by hand:
  'QAbstractFileIconProvider.icon' asked for a QApplication; a
  QGuiApplication is enough. See 'tests/QtGui/test_icons_of_a_program.py'.
- P340. Found by a test by hand and mended 2026-12-26, by hand: what was
  written into a QDebug that had once been handed to 'QMetaType.debugStream'
  or a QDebugStateSaver was lost: Python had given it away, so it was never
  removed, and a QDebug writes its text as it is removed. Two more classes Qt
  only borrows stayed in memory for good (QSqlRecord, QSslConfiguration). See
  'tests/QtCore/test_said_in_lines.py'.
- P373. Found and mended 2026-12-26, by hand: six functions asked for
  arguments C++ fills in: 'QSystemSemaphore.setNativeKey' and
  'QSharedMemory.setNativeKey' (a name alone), 'QUntypedBindable.
  makeBinding()', 'QGrpcStatus()', 'QGrpcSerializationFormat()' and
  'QOpcUaSimpleAttributeOperand("Severity")'. ClassGenerator could not say in
  Python what Qt fills in. Counted over the headers: of 25,253 functions with
  arguments (QtOpenGL not counted) C++ fills in some for 2,816
  (tmp/keep/testing/round7/core/defaults.py). See
  'tests/test_ledger_p373_left_out.py'.
- P372. Found and mended 2026-12-26, by hand: a QVariant that holds a value
  whose class stands inside another class or in a namespace, as
  'QOpcUaMonitoringParameters.EventFilter' or 'Qt3DCore.QNodeId', could not
  be read: 'value()' raised TypeError. 'Signal._findNamedClass' asked each
  package for the whole name of C++ and never went into it; so with all 497
  such classes. It goes in now ('Signal._findInnerClass'). See
  'tests/test_ledger_p373_left_out.py'.
- P371. Found and mended 2026-12-26, by hand: three signals of QtOpcUa ask a
  program for an answer, and none could be given: 'QOpcUaKeyPair.
  passphraseNeeded' refused every function connected to it, and
  'QOpcUaClient.passwordForPrivateKeyRequired' and 'connectError' handed over
  what was no more than looked at. The function is handed a QString, or the
  QOpcUaErrorState, that Qt lends it: 'text.append(word)'. See
  'tests/QtOpcUa/test_with_a_server.py'.
- P370. Found and mended 2026-12-26, by hand; the target file of QtOpcUa is
  to be summoned anew: two QOpcUaProvider that had made a client each ended
  Python as the second one went, whatever the order; so in C++, asked: all
  providers share the plugin of a backend, and each removes it. One provider
  that nobody removes makes every client now. See
  'tests/QtOpcUa/test_with_a_server.py'.
- P369. Found by Charon and mended 2026-12-26, by hand: a copy of a
  QOpcUaX509CertificateSigningRequest ended Python as the second of the two
  went. Qt forgot to forbid the copy, which takes the address of the data
  alone, so it ends a program in C++ as well. Python refuses it with
  TypeError, and an extension that is None or is in a request already. The
  first time QtOpcUa ran: gcheap builds it, QtMqtt and QtCoap out of Qt's
  source since today.
- P368. Found by Charon and mended 2026-12-26, by hand: a member whose number
  is 2 ** 31 or more was not found where C++ handed the number over as a
  signed one: 'QOpcUaLiteralOperand().type()' gave '<Types>.-1' and not
  'Undefined'. So with the 'CustomBase' members of QStyle. See
  'tests/test_cute_cute_num.py'.
- P374. Found by the suite with worktoy 1.3.0.dev13 and mended 2026-12-26, by
  hand, before we use that version: it looks a plain text up by itself and no
  more asks 'Cute._resolveFromName', so that "Qt.Key('Key_Dead_a')" would
  have been refused, as 'Key_Dead_A' differs from it in case alone. Of our
  1,317 enumerating classes Qt.Key is the only one with such names. It works
  with dev7 and dev13 now. See 'tests/test_cute_cute.py'.
- P392. Found by the reader of the tests by hand and mended 2026-12-26, by
  hand; the target file of QtCore is to be summoned anew. What
  'QVariant.value' gives since P386, a QSequentialIterable or a
  QAssociativeIterable, ended Python where a program changed it, asked for a
  place that is none, or cleared the QVariant it came from; and so in C++.
  Each function that changes one raises a 'RuntimeError' now where it only
  reads, 'at', 'set' and 'removeValue' an 'IndexError', and it goes over a
  copy of its own, which shares its data. Both have 'size' now, which C++ has
  of their class template. See 'tests/QtCore/test_iterables_of_a_variant.py'.
- P391. Found by the reader of the tests by hand and mended 2026-12-26, by
  hand: a 'QWebEngineWebAuthUxRequest' ended Python at the first question
  after it was over, as from a function connected to 'stateChanged', and so
  in C++: Qt removes what it asks and keeps pointing there. Each function but
  'state' raises a 'RuntimeError' once the request is completed or cancelled.
  See 'tests/QtWebEngineCore/test_chosen_for_a_page.py'.
- P390. Found by a test by hand and mended 2026-12-26, by hand:
  'QGradient.QGradientData' could not be made and not be copied since P247: a
  function put in on 2026-12-23 stood in the middle of the class and took the
  rest of it for its own body. It stands with the static methods of QGradient
  now. All 2,878 class files were read for the same, and it was the only one.
  See 'tests/QtGui/test_made_and_copied.py'.
- P389. Found by a test by hand and mended 2026-12-26, by hand: a
  'QBrushData' whose last count a 'QBrushDataPointerDeleter' took was gone in
  C++, and Python went on reading and writing there. Every use raises a
  'RuntimeError' now, as with the messages of P357; and data of a program
  that calls itself a texture or a gradient is refused with a 'ValueError',
  as Qt removes it as something larger. See
  'tests/QtGui/test_made_and_copied.py'.
- P388. Found by a test by hand and mended 2026-12-26, by hand: a filter of
  QtSensors for one kind of reading ('QMagnetometerFilter' and 15 more) on a
  sensor that gives another kind was handed a reading of its own kind that
  was none, and its numbers were read behind the end of the memory; so in
  C++, which casts without a look. The program is handed the reading as what
  it is now. See 'tests/QtSensors/test_filters_asked.py'.
- P387. Found by a test by hand and mended 2026-12-26, by hand:
  'QOpenGLWindow.redirected' gave a plain QPaintDevice, so that nobody got at
  the QOpenGLPaintDevice of a window. A device that is no QObject is told by
  its 'devType' now, wherever Qt hands one out: a QOpenGLPaintDevice,
  QPixmap, QImage or QPicture, as widgets are since P282. See
  'tests/QtOpenGL/test_frames_and_windows.py'.
- P386. Found by a test by hand and built 2026-12-26, by hand; the target
  file of QtCore is to be summoned anew:
  'QVariant.value(QAssociativeIterable)' and 'value(QSequentialIterable)',
  the example of Qt's own documentation for both classes, were refused with a
  'TypeError', as Python owned none of either. Each gives one now, over what
  the QVariant holds, and keeps it. What a program makes of the two classes
  is removed with its object now, which it never was. See
  'tests/QtCore/test_asked_as_qt_does.py'.
- P385. Found by a test by hand and mended 2026-12-26, by hand: 'QFile.open'
  took no 'FILE' of C: the int 'fopen' gives by ctypes went to the form for
  the number of an open file and raised an 'OverflowError'. One too large for
  such a number is taken for an address now, and a 'ctypes.c_void_p' always
  is. See 'tests/QtCore/test_devices_taken_for_qts.py'.
- P384. Found by a test by hand and mended 2026-12-26, by hand:
  'QCoapMessage.optionAt' of a place that is none ended Python, as in C++. It
  raises an 'IndexError' now. QtCoap, QtMqtt and QtOpcUa were on gcheap for
  the first time in round 7, so the walks that looked for such places had
  passed them over; every function of the three that takes a number has been
  looked at, and this and P379 are the only two. See
  'tests/QtCoap/test_everybody_asked.py'.
- P383. Found by a test by hand and mended 2026-12-26, by hand: a program
  that emits 'QOpcUaKeyPair.passphraseNeeded' itself never saw the word its
  functions filled in. 'Signal.emit' gives back now what Qt's emitting
  function gives: None for every other signal. See
  'tests/QtOpcUa/test_small_things.py'.
- P382. Found by a test by hand and mended 2026-12-26, by hand: Qt reads the
  name of a 'QQmlSA.LoggerWarningId' again as it writes the warnings of a
  linter down, long after 'emitWarning' came back, and Python's text was gone
  with the object by then. The text of each name is kept for good, once. See
  'tests/QtQmlCompiler/test_linted_by_a_program.py'.
- P381. Found by a test by hand and mended 2026-12-26, by hand; the target
  file of QtCore is to be summoned anew:
  'QQmlSA.PassManager.registerPropertyPass' took no pass a program had made,
  as Python did not own it: the class is built on one with a destructor of
  its own, and named none itself (P65). So it was with five classes, and what
  a program made of them was never removed: 'QQmlSA.PropertyPass' and
  'QQmlSA.ElementPass' are removed by the virtual destructor of 'GenericPass'
  now, 'QStringDecoder', 'QStringEncoder' and 'QPropertyNotifier' by rituals
  of their own. 'QTextCodec' alone stays Qt's. See
  'tests/QtQmlCompiler/test_linted_by_a_program.py' and
  'tests/QtCore/test_decoders_go.py'.
- P380. Found by a test by hand and built 2026-12-26, by hand; the target
  file of QtCore is to be summoned anew: 'QVariant.value' of a pair of C++
  raised a 'TypeError', so that nobody could read
  'QOpcUaAuthenticationInformation.authenticationData'. It gives a tuple of
  two now, for a 'std::pair' of whatever types, as 'value<std::pair<QVariant,
  QVariant>>()' does in C++, and 'value(tuple)' asks for one. See
  'tests/QtOpcUa/test_small_things.py' and
  'tests/QtCore/test_pair_in_a_variant.py'.
- P379. Found by a test by hand and mended 2026-12-26, by hand:
  'QOpcUaBinaryDataEncoding.setOffset' took a place below 0, and the next
  'decode' read what lies in front of the data and called it a success, as in
  C++. It is refused with a 'ValueError' now. See
  'tests/QtOpcUa/test_small_things.py'.
- P378. Found by a test by hand and mended 2026-12-26, by hand:
  'QOpcUaX509Extension(None)', or of a number, was taken, and the first
  question ended Python. In C++ that constructor is protected: Qt's own
  classes alone hand their data over by it. Python has it no more. Two more
  classes have such a constructor, 'QCollatorSortKey' and
  'QWebEngineDownloadRequest': both are eldritch, and Python makes none of
  them. See 'tests/QtOpcUa/test_small_things.py'.
- P377. Found and mended 2026-12-26, by hand: '==' and '!=' of two
  QWebEngineQuotaRequest were both True. Qt declares both and says that they
  are never to be reached (Q_UNREACHABLE), so C++ may answer anything. The
  class has neither now: one is equal to itself alone, as Python has it.
- P376. Found and mended 2026-12-26, by hand; the target file of
  QtCore5Compat is to be summoned anew: a QXmlSimpleReader with a
  QXmlDTDHandler that says no to 'unparsedEntityDecl', and with no
  QXmlDeclHandler, ended Python, and so in C++: Qt asks the second for the
  words of the error (qxml.cpp, line 6445). One stands there while a document
  is read, with the words of the first ('cuteRead' in
  'q_xml_simple_reader.cpp').
- P375. Found and mended 2026-12-26, by hand: 'ProtoTypeRegistrar(None)' of
  QtProtobuf was taken, and the next message looked for by its name ended
  Python, as in C++: Qt calls the address without a look. None and 0 are
  refused.
- P339. Found by a test by hand and built 2026-12-26, by hand: 19 classes of
  Wayland (17 of QtWaylandCompositor, two of QtWaylandCompositorQtShell), as
  'QWaylandXdgShell' and 'QWaylandXdgSurface', were no QObject in Python and
  had nothing of the classes below them. In C++ each is built on a class
  template, as 'QWaylandShellTemplate<QWaylandXdgShell>', and that on
  QWaylandShell; ClassGenerator and RitualGenerator stop at the class
  template. So a surface that Qt handed out came as a
  'QWaylandShellSurface', without one function of its own: no compositor in
  Python could show a program. Each is built on the class below its class
  template now, and has what the class template writes: 'findIn' (15 of
  them; Qt has no name to look for in the other four) and
  'extensionInterface'. A class of a program can take over 'event',
  'initialize' and the others in 16 of them, by the ritual files; the three
  text inputs have no Cute++ class, and refuse it. See
  'tests/QtWaylandCompositor/test_extensions.py', and 'test_shown.py' beside
  it, where a compositor in Python shows a program, clicks in it, types,
  copies and drags.
- P338. Found by a test by hand and mended 2026-12-26, by hand: a function
  connected to 'QDesignerIntegrationInterface.objectNameChanged' was never
  called: it was connected to the signal of that name QObject has, with
  another argument, as that is the first in Qt's list. In C++ the signal of
  the nearest class hides the other one, and is connected to now;
  'signal[str]' still names the other. P316 had mended it for signals with
  the same arguments. No other class of Qt has a signal that hides one with
  another number of arguments. See 'tests/QtDesigner/test_real_designer.py'.
- P337. Found by a test by hand and built 2026-12-26, by hand: Qt's function
  template 'qt_extension<T>' and its macro 'Q_TYPEID', without which a
  program had no way to the sheets of properties, of members and the other
  extensions of Qt Designer: 'qt_extension(QDesignerPropertySheetExtension,
  core.extensionManager(), widget)'. What it gives is a part of the object Qt
  keeps, and ends with that. No new ritual. See the same test.
- P336. Found by Charon and mended 2026-12-26, by hand: a 'QCanvasGradient'
  made of a kind of brush that is no gradient, or of such a brush, ended
  Python at the first question about its colors. Qt leaves it empty; in C++
  these two constructors are protected, and no program gets there. Python
  refuses both now with a 'ValueError'. It was found as the C++ twins are
  compiled like the ritual files since today, so that they call what is
  protected. See 'tests/QtCanvasPainter/test_kinds_of_gradients.py'.
- P335. Found and mended 2026-12-26, by hand: a program's class built on
  'QDesignerIntegration' that wrote 'resourceFileWatcherBehaviour' and asked
  Qt's own in it called itself without end: the ritual was worked out and
  another one called. Every test file Charon wrote was run once more with its
  objects of a class that takes every function Qt calls itself and hands it
  on; no other answer changed, and no other class file has such a line.
- P334. Found by a test by hand and mended 2026-12-26, by hand; the target
  file of QtWidgets is to be summoned anew. A program's 'QGraphicsLineItem'
  (or ellipse, path or polygon) that wrote 'boundingRect' and 'shape', the
  first asking Qt, was told to be at a place that is none, as 6.9e-310: C++
  read what the first had given after the second had taken its place, freed
  memory (since P281). It is copied first now, in the eleven classes of items
  that note their rectangle. See 'tests/QtWidgets/test_drawn_handed_on.py'.
- P333. Found by Charon and mended 2026-12-26, by hand; the target files of
  Qt3DCore and Qt3DRender are to be summoned anew. A program was handed
  objects nobody made: where a part is None, what draws has a stand-in of
  ours (P260, P277, P280), and the signal told of it. In six places:
  'QArmature.skeletonChanged', 'QSkeleton.rootJointChanged',
  'QAttribute.bufferChanged', 'QGeometryView.geometryChanged',
  'QRenderSettings.activeFrameGraphChanged' and
  'QRenderTargetOutput.textureChanged'. 'armature.setSkeleton(None)' called
  a function twice, once with that skeleton, and None given again called it
  again. Now it is called once with None, and not at all for no change, as
  by Qt. See 'tests/Qt3DCore/test_nobody_is_told.py'.
- P331. Found by a test of every version of OpenGL, and mended 2026-12-26, by
  hand: in the 22 classes for the versions 1.0 to 4.3, 778 functions, as
  'glBufferData', 'glTexImage2D', 'glReadPixels' and 'glVertexAttribPointer',
  and four of QOpenGLFunctions
  took an address as a number and no memory of Python. Their headers say
  'GLvoid' where those of 4.4 and 4.5 say 'void', and ClassGenerator took that
  for a class cutienator has not. They take bytes, a bytearray, an array now,
  and refuse one that is too small, by the text of the class for 4.5.
- P330. Found by Charon and mended 2026-12-26, by hand: a 'QTextInlineObject()'
  that stands for no object in a line, handed to 'positionInlineObject' of a
  QAbstractTextDocumentLayout, ended Python. ValueError, by all three
  functions that take one.
- P329. Found by Charon and mended 2026-12-26, by hand: an engine nobody
  paints with, as 'QPicture().paintEngine()', ended Python as it drew or was
  ended (17 calls). RuntimeError now, for an engine of Qt's own; one of a
  program is left alone. 'begin' takes the device the engine is of, and no
  other: Qt takes any for one of its own.
- P328. Found by Charon and mended 2026-12-26, by hand: 'lightingMode()' of
  each series of QtGraphs raised. Qt holds that enumerating class in a 'bool',
  the only one of its public headers, and False stands for no member.
- P327. Found by a test of web sockets, and mended 2026-12-25, by hand:
  'QWebSocket.error()' and 'QAudioDecoder.error()' could not be called: Qt has
  a signal of the same name beside the function, and the signal stood there
  alone. Such a signal is called too now, as in PySide6 ('CalledSignal'); the
  class files name them in '__called_signals__'. No other class of Qt has a
  function that gives something under the name of a signal.
- P326. Found by Charon's tests with freed memory overwritten, and mended
  2026-12-25, by hand: 'QQmlSA.LoggerWarningId(name)' is a view of the text and
  read it after Python had let go of it, so that 200 of them all told one wrong
  name. It is made of a view that Python keeps, with the text. It is the only
  class of a public header of Qt, beside QLatin1StringMatcher, that holds such
  a view.
- P325. Built 2026-12-26, by hand; the target file of QtCore is to be summoned
  anew. C++ was asked on 2026-12-25 which operators it has for two objects of
  each of 2,067 classes (tmp/keep/charon/ops.py): 346 have some, and Python
  lacked one that matters for 13. Two iterators of a QSequentialIterable, a
  QAssociativeIterable and the two classes of QtMetaContainerPrivate compare
  now, so that 'iterable.find(key) == iterable.end()' says that there is no
  such key; two of different containers are never equal. A QAtomicInt has all
  its functions, a QHashSeed and a QIncompatibleFlag compare as the numbers
  they are, and the sum of two QLatin1String or two QStringRef is a text. See
  'tests/test_ledger_p325_operators.py'.
- P324. Found by Charon and mended 2026-12-25, by hand: 'destroy()' of an
  'ExternalRefCountData' of QtSharedPointer that names no destroyer called the
  address 0. It raises a ValueError. One that names an address of the program
  calls that, as in C++.
- P323. Found by Charon and mended 2026-12-25, by hand: 'QQmlSA.Element()'
  stands for nothing, and 15 questions to it, as 'baseType()' and
  'filePath()', ended the program. They raise a ValueError
  ('Element._refuseNull').
- P322. Found by Charon and mended 2026-12-25, by hand: 'ref == other' of two
  QStringRef was False whatever they hold, and 'ref < other' was refused: the
  operators of C++ for it stand outside of the class. The six go by Qt's
  'compare'.
- P321. Found by Charon's tests and mended 2026-12-25, by hand: 'QChart()'
  before there is a QApplication ended Python, as did 37 more functions of
  Qt3D, QtGraphs, QtQuick, QtUiTools, QtDesigner, QtLabsStyleKit, the virtual
  keyboard, the events of a drag, QScroller and the layouts of a
  QGraphicsWidget. P219 had tried the packages of windows, widgets, printing,
  SVG and QML with plain calls; now each call of every test file of Charon was
  made with no application (tmp/keep/charon/noapp.sh). They raise the
  RuntimeError of 'AppGuard', which looks at the part and at the arguments
  where the name of a ritual does not say it alone ('AppGuard.isFree').
- P320. Found by Charon and mended 2026-12-25, by hand: 'QSortPolicy.
  sortTypesChanged' of Qt3DRender has a form for a list of members and one for
  a list of numbers, and 'signal[QList[int]]' connected and emitted the one of
  members. A list of members is none of numbers now
  ('Signal._typeFitsMeta'). It is the only signal of Qt with two such forms.
- P319. Found by Charon and mended 2026-12-25, by hand. A fault of the mend of
  P311, of the same day (7fc627713): a QString beside a member went to the form
  that takes a number there, so that 'text.lastIndexOf(QString('b'),
  Qt.CaseSensitivity.CaseSensitive)' looked from place 1 on. The text alone is
  tried first, and what C++ would make of a call takes a member as a member
  before it takes its number, whatever form is written first ('CuteSpace.
  _createDoor', 'findImplicit').
- P318. Found by Charon and mended 2026-12-25, by hand: 'QHttpServerRequest()'
  makes a request that holds nothing, and each question to it, 'url()' and ten
  more, and also 'print(request)', ended the program: Qt follows the address
  inside of it without a look. The questions raise a ValueError
  ('QHttpServerRequest._refuseEmpty'), and QDebug asks the same before it
  writes a value ('QDebug._needModels'), 'debug << index' for a QModelIndex
  whose model is gone too.
- P317. Found by Charon and mended 2026-12-25, by hand: a QRegExp whose
  pattern, case or syntax was changed after a match ended the program at
  'matchedLength()' and 'pos()'; and a copy, 'QRegExp(other)', read the places
  of the match in the memory of the other one, also after that was gone. A
  copy keeps the places in Python, and Qt is made to forget the address
  ('QRegExp._settle').
- P316. Found by Charon and mended 2026-12-25, by hand: a signal that a class
  declares although one it is built on has it, as QScatterSeries does
  'colorChanged' and 'markerSizeChanged' of QXYSeries: 'connect' took the one
  of QXYSeries and 'emit' that of QScatterSeries, so a function never heard
  of it, nor of 'setColor'. The one declared last counts, as in C++
  ('Signal._findMethods'). Of 898 classes looked at four have such signals,
  five in all (tmp/keep/charon/again.py): QCategory3DAxis, QLogValueAxis and
  QValueAxis of QtGraphs too.
- P315. Found by Charon and mended 2026-12-25, by hand:
  'QRegularExpression.matchView' and 'globalMatchView' gave a match that read
  the text after Python had let go of it: 'captured' gave whatever lay there.
  Both call Qt's 'match' and 'globalMatch' now, whose match holds the text.
  26 other classes that hold a text were tried with freed memory overwritten
  (tmp/keep/charon/holders.py): each reads its own.
- P314. Found by Charon and mended 2026-12-25, by hand: a QReadWriteLock let
  go of while it was locked for writing, and after somebody had waited for it,
  ended the program: Qt's destructor frees what it did not take by 'new'. Such
  a lock is left where it is, with a ResourceWarning
  ('QReadWriteLock._dropLock').
- P313. Found by Charon and mended 2026-12-25, by hand:
  'QMetaObject.checkConnectArgs('clicked', 'close')' read behind both texts
  until it met a '(' somewhere, and None ended the program. A text with no '('
  is a ValueError.
- P312. Found by Charon and mended 2026-12-25, by hand: views that read memory
  that was gone. 'QAnyStringView(QByteArray(b'Hello World'))' gave other
  letters, as one of a QLatin1String did; a QByteArrayView, a QAnyStringView
  or a QLatin1String of a QByteArray read freed memory once the QByteArray was
  changed; so did a view of a view, the 'resultView' of QCryptographicHash
  and QMessageAuthenticationCode after the next 'addData', the values and
  names of a QHttpHeaders after a change, and four functions of QtGrpc. Each
  keeps a copy that shares the memory until it is changed, or has bytes of its
  own ('_ofOwnMemory'). So did every view in a 'QList[QStringView]' and those
  'QStringView.split' gives: a list keeps what its views look into now
  ('CuteContainer._keepMemoryOf'). A QVariant of a view holds the text, or the
  QByteArray, itself, as Qt has it of a QLatin1StringView: a QVariant goes its
  way in Qt, where nobody keeps the memory.
- P311. Found by Charon and mended 2026-12-25, by hand: a QString, a QChar or
  a QLatin1String was refused where text is taken, 'label.setText(QString(
  'a'))', 'QUrl(QString('a'))' and 'QString('a').append(QString('b'))' among
  them; C++ makes a QString of each unasked. A program meets a QString where
  Qt writes text into one it was handed. They go for text now, also in a list
  of text ('CuteSpace._textOf'), and so do a QStringView and a QAnyStringView:
  'QStringView(view)' and 'view.compare(other)' were refused as well.
- P310. Found and mended 2026-12-25, by hand, on P207: a function of OpenGL
  that a QOpenGLContext gave ('context.functions()'), called once the context
  is gone, says again what to do: ask the current context for its own. Since
  the classes built on several of Qt (2026-12-23) a more general sentence came
  first, of an object Qt removed ('GlUgly.getAddress').
- P309. Found and mended 2026-12-25, by hand: 'class Own(Beside, QTimer)',
  where 'Beside' is a class of the program with '@overload' over a function
  called 'timeout'. Own had a signal there that sent through that function: it
  could be neither called nor sent. The function stands there now, as Python
  finds it and as one with no '@overload' did; 'class Own(QTimer, Beside)' has
  the signal ('MetaCute._placeSignals').
- P308. Found and mended 2026-12-25, by hand: a bool or a sized number, as
  'quint8(3)', for a 'float' beside an argument that is made what is asked, as
  'red' for a QColor, was refused. An int was taken there, and so was a bool
  beside a QColor ('CuteSpace._fitImplicit').
- P307. Found and mended 2026-12-25, by hand, on P120: a function handed to
  'QMetaObject.invokeMethod' that gives a list, with 'qReturnArg(List[int])',
  'List[float]' or 'QList[QPoint]', was called and its answer refused. It
  comes back as that list now, as from a slot ('NamedCall.listAsAsked').
- P306. OPEN, small, noted 2026-12-25 while the tests of the core were
  written; a program can do each another way.
  - QML's 'list<date>', and some 20 more lists of Qt that 'QList' of Python is
    not made for, cannot be read from an object by the name of the property.
  - '@Slot(int, result=str)', as PySide6 writes it, is refused: here the return
    hint says what a slot gives.
  - Slots of Qt called by their name with None for a pointer: that each comes
    back has not been looked at one by one.
- P305. Found and mended 2026-12-25, by hand: a class info called 'name',
  'bases', 'space', 'module' or 'qualname', 'class Own(QObject, name="x")',
  was refused with a TypeError of Python that spoke of '__prepare__': those
  were the names of the parameters of MetaCute's own functions. They end in an
  underscore now, as those of worktoy do since 1.3.0.dev6, which cutienator
  needs from here on. '@ClassInfo(name="x")' took them before as well.
- P304. Found and mended 2026-12-25, by hand, on P232: a function put on an
  object at a name Qt calls itself and Python cannot be handed,
  'process.setupChildProcess = f' of a QProcess, was taken without a word and
  never called. It is refused as in a class: NotImplementedError, with the
  reason ('PutOnObject._isOfQt').
- P303. Found and mended 2026-12-25, by hand: '@Slot(int)' over a method with
  a hint that is not there as the program runs, 'x: Any' with 'Any' imported
  under 'TYPE_CHECKING' alone, was refused as the class was made. Where
  '@Slot' writes the types no hint is needed, and one that cannot be read
  counts as none; under '@Slot' with no parentheses the hint is the type, and
  is refused as before.
- P302. Found and mended 2026-12-25, by hand, on P120: 'append(None)' of a
  ListModel of QML ended the program. The function takes a
  'QQmlV4FunctionPtr', which QML alone makes and which it reads without a
  look, and None went for a pointer of any class. It is a TypeError now, as
  5 or a dict were ('NamedCall._fitPointer'); 6,261 functions of the objects
  of QML and 5,241 of Qt's own classes were looked through, and no other
  pointer is of a class Python has none of. Beside it: what 'model.flags'
  gives may be asked for as a float, 'qReturnArg(float)', as it may as an int.
- P301. OPEN, a large gap, noted 2026-12-24 on his word: QML can make no
  object of a class of a program that is built on one of 849 classes of Qt.
  cutienator has 932 classes of Qt built on QObject that a class of a program
  can be built on (each has a Cute++ class); QML makes objects of classes
  built on 83 of them: 18 before 2026-12-24 and the 65 of P288. PySide6 takes
  all.
  - What a program meets: 'class Choice(QComboBox)' with '@QmlElement', or
    given to 'qmlRegisterType', raises NotImplementedError as the class is
    registered, so before anything is shown.
  - Where they are: QtWidgets 111 (QDialog, QCheckBox, QComboBox, the
    layouts, all but four of its widgets), Qt3DRender 106, QtCharts 53 (all),
    Qt3DExtras 44, QtGraphs 42, QtSensors 35, QtDataVisualization 32, QtGui
    30, QtWaylandCompositor 28, QtCore 26 (QIODevice, QTimeLine,
    QTemporaryFile, QAbstractProxyModel, ...), and 342 in 61 other packages.
    Some are abstract or of little use to QML; nobody has sorted them.
  - What works without it: the types QML has from Qt itself; an object Python
    made and hands to QML, as a context property, by a Property or by
    'qmlRegisterSingletonInstance'; a class registered as one QML makes no
    object of; and a class built on QObject that holds the object of Qt.
  - What it takes: RitualGenerator's CuteClassExpert, by the rule of a
    hundred places. It has to write what P288 wrote by hand: the rituals
    'ritual_cute_place_X' and 'ritual_cute_placed_size_X', the class
    'CutePlacedX', and 'metaObject' and 'cuteMetaProperty' in the Cute++
    class. Then the 849 ritual files are patched (RetakeExpert), and Summon
    builds the target files of 71 packages.
  - Apart from the rest: QQmlPropertyMap answers for its properties itself
    and needs a way of its own; QMqttClient could not be compiled on gcheap.
- P300. Found and mended 2026-12-24, by hand, on P299: the label format of an
  axis, which Qt hands to 'printf' of C with one number. '%s', '%n' and a
  second '%d' read what lies in memory, and '%n' writes there: the program
  ended, in QtGraphs with one of them alone, in QtCharts with a second one.
  Such a format is a ValueError now ('CuteMixin._checkPrintf'), as is one
  wider than 999: 'setLabelFormat' of the axes of QtCharts, QtGraphs and
  QtDataVisualization, 'setProperty' of it, and 'stringForValue' of the
  formatters of the 3D parts. The axes of QtGraphs hand over a float whatever
  the format says, so '%d', which Qt names as allowed, printed anything: it
  is made '%.0f' there.
- P299. Found and mended 2026-12-24, by hand, on P297: the ticks of an axis.
  - QtGraphs: a QValueAxis with a range of time stamps, 1.7e12 to
    1.7e12 + 100, froze the program, with the interval Qt picks itself too,
    and so did a zoom of 0 and a pan or an anchor far away. Qt walks from the
    anchor to the range one tick at a time, for each frame. The anchor is
    moved next to the range by whole steps now, which gives the same ticks,
    and a program reads the one it gave ('cute_axis_anchor.cpp').
  - QtCharts: a QValueAxis with 'TicksDynamic' and an interval too small for
    its range, or below 0, took all memory. It shows no tick now, with a
    message, until they fit: 10,000 at most ('cute_axis_ticks.cpp').
  - A logarithm base within a hundredth of 1, of QLogValueAxis of QtCharts
    and of QLogValue3DAxisFormatter of both 3D parts, did so too: ValueError.
    One below 1 ended the program in the 3D parts, and is one there too.
  - Open: an axis made in QML that Python never changes. Qt lays it out
    alone, as in a program of C++. And a base of 1.05 over the whole range of
    a float with 200 divisions for each tick takes more than 1.5 GB in the 3D
    parts. 77 other steps, sizes, bases and counts of QtCharts and QtWidgets
    were tried, 0, below 0 and 'nan' among them.
- P298. Found and mended 2026-12-24, by hand, by the walk of what does not
  fit over QtSpatialAudio, on P273: a 'disconnect' that names a signal, a
  receiver or a slot, and not all three. 'model.disconnect(view)',
  'text.disconnect(editor)' and the end of 'destroyed' from everybody cut
  what Qt connected for itself, or cutienator, which was not told then that
  the object went, and ended the program. Every such 'disconnect' of QObject
  and of QMetaObject ends each connection the program made that fits, and no
  other. One that names all three is Qt's own as before.
- P297. Found and mended 2026-12-24, by hand: painting that never comes back.
  A dash pattern or a dash offset with a number that is none, 'nan' or 'inf',
  as a division by 0 of numpy gives it, had 'drawRect', 'drawEllipse' and
  'drawPath' go round for ever; so did the 'createStroke' of a
  QPainterPathStroker with such a pattern, offset or width, or with a curve
  threshold of 0 or less. ValueError now, where the number is set. Zeros and
  numbers below 0 in a pattern, an offset as a clock gives it, and such
  numbers in points, rectangles, transforms, gradients, texts, paths and a
  QGraphicsScene were tried, 2,100 ways: Qt comes back from all of them.
- P296. Found and mended 2026-12-24, by hand, by the walk of what does not
  fit: a program that calls 'releaseResources()' of a QCanvasPainterWidget.
  Qt does so as the widget moves to another window, and brings back what it
  draws with then; called by the program the widget had nothing to draw with,
  and the next frame ended the program. RuntimeError now, but from the
  function of the program that Qt calls. In C++ it is protected.
- P295. Found and mended 2026-12-24, by hand, on P287: a model of a program
  whose 'changePersistentIndexList' is given fewer indexes to go to than
  there are to move: Qt read past the end, and the program ended. ValueError.
  Of 128 ways a model behind a view or a proxy can announce other rows than
  it adds or removes, too many by one among them, this was the only one that
  did.
- P294. Found and mended 2026-12-24, by hand, on P287: a QImage of indexed
  colors (Mono, MonoLSB, Indexed8) whose points name more colors than its
  table has, as after 'fill(200)' of one with two. 'QPainter.drawImage' and a
  brush of it read behind the table and painted what lay there, memory given
  back among it; with no table at all the program ended. Such a color is a
  clear one now, as where Qt converts the picture ('cute_colors.cpp'), and
  the picture of the program stays as it is. Texts, their formats, input
  methods and glyphs with numbers past the end were tried: Qt looks there.
- P293. Found and mended 2026-12-24, by hand, by the walk of what does not
  fit over QtQml: a part a QQmlEngine has and removes itself, its root
  context or its QNetworkAccessManager, handed to JavaScript by 'newQObject'
  or by a slot. JavaScript owns what has no parent, removed it, and the engine
  did so once more: the program ended. The part stays C++'s from where the engine
  hands it out ('QQmlEngine._keepsOwn'), 'newQObject' gives away nothing that
  Qt removes itself, and 'engine.setParent(engine.rootContext())' is refused
  (ValueError), as 'deleteLater' and 'setParent' of the part are.
- P292. Found and mended 2026-12-24, by hand, on P287: a surface of QtGraphs
  whose rows are not all of one length, or hold nothing. Qt reads each row as
  if it were as long as the first; some such surfaces ended the program as
  they were drawn. ValueError now, by each function of QSurfaceDataProxy that
  takes rows and by 'QSurface3DSeries.setDataArray', as QtDataVisualization
  has had it since 2026-12-07. The rows of bars may differ, and were tried.
- P291. Found and mended 2026-12-24, by hand, on P287: what a program hands
  Qt Quick 3D. A click on a model whose QQuick3DGeometry has no stride ended
  the program, as Qt divides by it; so did one whose indexes or offsets name
  points that are not there, and target data with no target of the id 0. Qt
  gets an empty geometry in the place of such a one, as it takes it over
  ('CuteShapeHeld' in q_quick3_d_geometry.cpp): it is not drawn, the program
  keeps what it gave, and Qt says why. A geometry with nothing in it yet is
  no fault. A QQuick3DInstancing whose 'getInstanceBuffer' says more rows
  than its table has: those that are there are drawn, and Qt says so.
  Open: a list of triangles with no attribute for its positions, that is
  pickable.
- P290. Found and mended 2026-12-24, by hand, on P287: a picture a program
  makes for a texture of Qt 3D, a QTextureImageData, with fewer bytes than
  its width, height, depth and format make. The older part that draws, by
  OpenGL (QT3D_RENDERER=opengl), handed its address to the graphics card,
  which read past the end: the program ended. The newer one, by QRhi, looks
  for itself.
  'QTextureDataUpdate.setData' raises ValueError; what the generator of a
  texture gives is no picture then, and Qt says so ('cute_pictures.cpp').
  Open: one that says no width, or is smaller than the level of its texture,
  with the older part.
- P289. Found and mended 2026-12-24, by hand, by the walk of what does not
  fit over QtCharts: circles in a QGraphicsScene, on P231. Each ended the
  program, or never came back; ValueError now.
  - 'layout.addItem(widget)' with the widget whose layout it is, and a layout
    put into one that lies in it, by each of the ways into a
    QGraphicsLinearLayout, a QGraphicsGridLayout, a QGraphicsAnchorLayout and
    a layout of the program, 'setLayout' and 'setParentLayoutItem'.
  - A QGraphicsObject is in two trees, that of the items and that of the
    QObjects, and each takes along what is below as it goes: a QChart whose
    parent is its own title closed a circle through both. The two are walked
    up together ('cute_circles.cpp').
  - 'setParentLayoutItem' with a layout Qt made for itself, as that of
    another QChart, which goes without a word.
  - A QAudioSource or a QAudioSink given the QIODevice of its own 'start()'
    as its parent, and a QMediaCaptureSession its own 'platformSession()':
    each has it without being its parent ('CuteMixin._keepsPart'). So does a
    graph of QtDataVisualization its theme, and a Qt3DWindow its camera, its
    settings and its frame graph.
- P288. Built 2026-12-24, by hand: QML makes objects of classes of a program
  built on 65 more classes of Qt, as 'class Fruits(QStandardItemModel)' and
  'class Player(QMediaPlayer)'; it did so of 18, and 'qmlRegisterType'
  refused any other (NotImplementedError), where PySide6 takes all. They are
  the models, animations, validators, sockets and servers, QThread, QProcess,
  QSettings, QFile, QBuffer, QAction, the undo classes, QTextDocument,
  QSyntaxHighlighter, QWindow, QQuickView, what plays, records and films,
  QSerialPort, QTextToSpeech, six nodes of Qt 3D and its
  QMaterial and QFrameAction, QWidget, QLineEdit, QLabel and QPushButton
  ('tmp/keep/exceptions/placing_list.txt'). Each ritual file has the two
  rituals and the Cute++ class that q_timer.cpp has since P128.
  - So an extension type of C++ ('qmlRegisterExtendedType', the open end of
    P210) is a class of Python built on the class it extends: 'class
    Edit(QLineEdit)' with a Property 'leftMargin' is PySide6's example
    'extended'.
  - Open: 849 more classes; see P301.
- P287. Found and mended 2026-12-24, by hand, with P286: Qt 3D read points
  that are not there. With each frame it computes the bounds of the shapes
  that changed, and looks for the triangle under the mouse where that is
  asked for; it reads as many points as 'count', 'vertexCount', 'byteOffset',
  'byteStride' and the indexes say there are, and asks nowhere how long the
  buffer is. A count that is too large ended the program with the next frame,
  or gave bounds of nonsense; in C++ alone as well.
  - Each geometry a program made or has met is looked at as anything of it
    changes, before a frame can come ('cute_points.cpp'). One that names
    points its buffers do not hold gives up its attributes until all are
    there: nothing is read, nothing is drawn, the program is told its own
    attributes as ever, and one message of Qt says why nothing is drawn. So
    the parts of a geometry may be given in any order, as before.
  - An index of 65535 that has a strip begin anew names no point where
    'primitiveRestartEnabled' and 'restartIndexValue' say so.
  - 'boundingVolumePositionAttribute' is forgotten as that attribute goes: Qt
    keeps its address, and reads it with the next frame.
  - 'QBuffer.updateData' refuses what does not lie inside of the buffer
    (ValueError), which Qt takes for granted.
  - New points cost 2 microseconds more each time, and 600,000 new indexes
    less than a millisecond.
  - Open: a geometry QML makes and Python never meets; one whose signals the
    program blocks as it changes it; and what the graphics card reads of the
    other attributes, as normals, which is up to its driver.
- P286. Built 2026-12-24, by hand, on his word: 'updateImplicitBounds()' of a
  shape of Qt 3D works, which always ends the program in Qt 6.12 (P282). Qt
  computes the bounds from data that name the volume they are for, and its
  own function never sets that. 'cute_implicit_bounds.cpp' does, by two
  private headers of Qt (qboundingvolume_p.h, calcboundingvolumejob_p.h).
  ValueError where a buffer holds less than its attribute says.
- P285. Found and mended 2026-12-24, by hand: a window the program closes
  right after it caught an exception stayed, where a key, a click or a
  movement of the mouse was waiting still: 'close()' gave False, as if the
  window had said no, and so did the 'close' a menu is ended by as its 'exec'
  raises, and that of 'app.quit()'. A fault of P278, which has the user's wish
  to close a window wait behind the keys and clicks before it, and took any
  'close()' for one. Told apart now: a window that is inside of its own
  'close()' answers a second one at once ('isClosedByCall' in
  'cute_loops.cpp'). Found by a test of P240 with a screen, on a machine with
  much to do: 32 of 80 runs failed.
- P284. Found and built 2026-12-24, by hand: a value of a class of Qt that a
  program sends by 'Signal(object)' reached the slot inside of a closed
  QVariant, so that 'point.x()' raised AttributeError; and so did each such
  value in the list, the dict or the tuple of a signal, and what QML writes
  into a property of 'object' or hands to a slot of it: a point, a color, a
  font, a date. Each is itself now, as in PySide6 ('CuteValue.opened'). What
  a function of Qt gives as a QVariant, as 'index.data()' or
  'settings.value(key)', is a QVariant still. PySide6's example
  'scenegraph_customgeometry' got no further than this, and stops at
  'setVertexDataAsPoint2D' now, which C++ has not: PySide6 hands out a copy of
  the points, and here a program writes into them.
- P283. Found and mended 2026-12-24, by hand: what lies inside of an object
  that Python removes. Qt hands out its address, and it was read once the
  object was gone. All functions of such classes that give an address were
  looked at, 12 of them tried.
  - 'QSqlQuery.result()', 'QVideoFrame.videoBuffer()' and the value of a key
    of a QMediaMetaData ended the program so; 'QRegion.begin()',
    'QBackingStore.paintDevice()' and 'QModelRoleData.data()' gave whatever
    was there by then. Each is a copy now, or holds the object it is of. A
    result of a query ends as 'clear' or 'swap' gives the query another.
  - 'QRegion.end()' and 'QModelRoleDataSpan.end()' gave a rectangle and a
    role of whatever is behind the last one: None now, as there is nothing.
  - 'data[key] = value' of a QMediaMetaData works, as in C++; and reading a
    key that is not there makes none.
  - 'addExtension' of a QWaylandObject refuses the object itself, and one
    that has it inside (ValueError): the program ended as they went. Found by
    the walk of what does not fit, with the functions a class inherits.
  - 'QObject.disconnect(armature, None, armature, None)' of a node of Qt 3D
    ended what the tables of P277 and P280 hear by, and the next use of one
    ended the program: a QObject no program knows hears for them now.
- P282. Found and mended 2026-12-24, by hand: what is asked for again is what
  it was.
  - 'widget.layout()' of a QGraphicsWidget, and 'itemAt' of a layout, gave a
    plain QGraphicsLayout or QGraphicsLayoutItem once the program held no
    reference to the one it had made: 'self.layout().addItem(...)' raised
    AttributeError. It is the QGraphicsLinearLayout, the QGraphicsGridLayout,
    the QGraphicsAnchorLayout or the QGraphicsWidget it is, as items of a
    scene are found since P223 ('QGraphicsLayoutItem._cuteAnew').
  - So is what 'layout.itemAt(0)' of a QLayout gives: a QWidgetItem or a
    QSpacerItem. 'isinstance(item, QSpacerItem)' was False for each that the
    program held no reference to. And 'painter.device()' in a delegate is the
    widget it draws on, where it was a QPaintDevice and no more.
  - What a style of the program is handed is what its type says, as
    'qstyleoption_cast' of C++ asks: 'option.text' of a QStyleOptionButton in
    'drawControl', the 'subControls' of a QStyleOptionSlider in
    'drawComplexControl'. Each came as a QStyleOption, or a
    QStyleOptionComplex, with nothing of its own; and what 'styleHint' writes
    into as a QStyleHintReturn. So are 'brush.gradient()', a QLinearGradient
    or another, and the surface of a QOpenGLContext. The gradient is a copy
    now: 'QBrush(...).gradient()' read freed memory, as the brush was gone.
  - 'list(QDirListing(path))' and 'sorted(QDirListing(path), key=...)' gave
    as many entries as there are files, and all told of one and the same: an
    entry of C++ reads whatever its listing stands at. One that is kept stays
    the file it was, and so do a copy and the one a loop was left at. A walk
    over 20,000 files takes four tenths longer for it.
  - 'updateImplicitBounds()' of a shape of Qt 3D ended the program each time,
    in C++ alone as well: Qt 6.12 reads through a provider it never set.
    RuntimeError now, which says that the bounds are there once a frame was
    drawn. To have it work takes two more private headers of Qt.
  - Open: a graph of QtDataVisualization that QML makes, where there is no
    OpenGL, ends the program, in C++ alone as well: Qt asks a context for its
    functions that could not be made ('Utils::resolveStatics'). Python has no
    part in it. PySide6's example 'qmlsurfacegallery' does so without a
    screen.
- P281. Mended 2026-12-24, by hand: a QGraphicsScene goes on naming no item
  that has left it. It finds its items by a tree of places, and takes one out
  by the rectangle the item has at that moment. Where that became smaller
  without 'prepareGeometryChange()', the tree went on naming an item that was
  gone, and the next painting ended the program. A program that forgets the
  word is an everyday thing, in C++ too.
  - The same with an effect, where a program can say no word at all: a shadow
    or a blur is as wide as so many pixels of the view, so that it is another
    rectangle of the scene with every zoom; and 'setBlurRadius' says so once
    it has happened.
  - An item whose rectangle cannot be trusted is noted. As it leaves, the
    scene does without its tree, and gets a new one as the events turn, once
    for all that left together ('cute_scene_index.cpp'). Painting, looking
    and moving with 3,000 items take as long as before.
  - A chart with a shadow has its scene searched without a tree, as one with
    a box plot has since P265; and so has a QChart, a QPolarChart, a QLegend,
    a QGraphicsSvgItem or a QGraphicsVideoItem whose own 'boundingRect' the
    program wrote.
- P280. Found and mended 2026-12-24, by hand: what goes first. The walks went
  over new ground: the functions a class inherits, and three objects in a
  row. Each of these ended the program, or left an address of what was gone.
  - A part that something goes on reading, given another parent, which goes:
    a slice, a set of bars, a box or a candlestick of a series of QtCharts, a
    slice of QtGraphs, and the axes, series, themes, formatters, proxies,
    input handlers and items of the graphs of QtGraphs and
    QtDataVisualization. RuntimeError now, which names what gives the part
    back ('__stays_in__').
    The box and the candlestick had no parent, or that of before: their
    series is it now, and 'take' gives each back for good, a slice too.
  - A layout whose parent is a plain QObject: ValueError. Qt reads that as a
    layout. Until today it was taken, and 'spacing()' ended the program.
  - What is in a QGraphicsLayout of the program hears that this one has gone
    ('cute_layout_parents.cpp').
  - A QGraphicsLayoutItem hears that the item it draws by has gone; and a
    QGraphicsWidget that its style has: it has that of its scene then.
  - A QChart that goes with a parent of its own, or with the item it is in,
    and a delegate with one: the view gets an empty chart, or a plain
    delegate.
  - A QRhiWidget and a QCanvasPainterWidget that move to another window,
    whose old window goes: they went on with the QRhi of that one.
  - A QMimeData with a parent, given to a QDrag or the clipboard: ValueError.
    The model of a popup a QCompleter made, given to another view, and
    'QMenu.setActiveAction' with an action of another menu: ValueError.
  - A QTextObject (a frame, a list, a table) given another parent than its
    document: RuntimeError.
  - A QVulkanWindow with no QVulkanInstance: RuntimeError as it is shown.
  - A model mapper of QtCharts removes a set as it is added to the series,
    and our own ritual touched it after.
  - A QQmlNetworkAccessManagerFactory whose 'create' gives nothing or raises:
    QML gets a plain QNetworkAccessManager.
  - 'QAbstractFormBuilder.saveDom' deletes the parts of a form it writes
    anew: their cute objects are empty then.
  - 'setActiveTheme' of a graph in a widget with a theme that has another
    parent: the graph has it from then on, as Qt says and does not do.
  - A QWaylandOutput whose window goes before it is initialized, one given to
    a second compositor (RuntimeError), and the container of an extension.
  - 'QObject.setParent' of a node of Qt 3D, past its own: RuntimeError.
  - A part a node of Qt 3D names, where that part is outside of the scene, or
    leaves it: a parameter, a technique, a render pass or a filter key, a
    geometry, its attributes and their buffers, an action, an axis or an
    input; and an attribute with no buffer, or a view with no geometry. 27 of
    87 ways ended the program, a plain material with a parameter among them.
    Whoever names it has it in the scene now ('cute_held_parts.cpp'), so
    'setParent' out of it gives it that one as its parent. Open: a part two
    scenes have; and 'children()' and 'findChildren()' of a QArmature, a
    QAttribute or a QGeometryView with nothing in it show the empty part that
    stands in for it (P277 too).
- P279. Built 2026-12-24, by hand: 'Signal(dict)' takes a dict whatever its
  keys are, as in PySide6: '{1: 'a'}' raised TypeException, since a map of Qt
  has text alone as its keys. Such a dict crosses as itself, also where the
  call is queued or comes from another thread ('CuteValue.carryInside'). One
  whose keys are all text crosses as a QVariantMap as before, which QML and
  D-Bus read; they are handed none with other keys that they could read.
- P278. Mended 2026-12-24, by hand: the open ends of P262 and P264, what is
  lost by an exception, and by a call that is refused. In 11 of 15 ways tried
  something was lost, or raised in the wrong place.
  - While an exception the program catches is on its way out of Qt, what else
    a turn of the loop begins with waits now as timers and queued signals do
    (P262): a key, a click, a shortcut, and the wish of the user to close a
    window, which closed without 'closeEvent' being asked. They come one by
    one and in their order. A window that is behind a modal dialog by then is
    told nothing, as Qt has it.
  - So does what a file or a socket has to say: the output and the end of a
    QProcess, and 'readyRead' of a socket, were heard by nobody, and a program
    waited for them for ever. A window that comes to the screen in that moment
    stayed empty, and is painted once more.
  - An exception raised in a thread Qt runs itself, as that of
    'QThread.create', a task of a QThreadPool or a worker's slot, came out of
    whichever thread came back from Qt first. Now the one that waits for that
    very thread raises it, by 'wait', 'waitForDone' or 'waitForFinished', and
    else the thread of the application, out of 'app.exec()'. Only for a thread
    Qt made for itself does the call the application is in raise it, as
    'window.grabWindow()' ('RaisedElsewhere', a new class).
  - Until somebody had raised it no function of the program was called in any
    thread: a worker that had nothing to do with it heard 5 of 50 signals. Now
    none is passed over, and no slot is cut short in the midst of its work.
  - Each of several threads that raise at once is told: before, all but the
    first were lost.
  - A call that is refused before Qt is reached, as 'insertTopLevelItem' with
    a number that does not fit, gives back what it was handed: an item was
    owned by nobody from then on, and a QObject kept for good. One whose slot
    raised after Qt had run it settles who holds what, as any other does.
  - Counted in three runs under load: all 5,161 exceptions that threads raised
    came out, each once, and all 42,804 signals sent meanwhile were heard.
  - Open: an object handed over in a call whose next argument is refused, as
    one that Qt has removed, is owned by nobody still: nothing tells there
    whether Qt was reached. It costs its memory. A click that waited comes in
    'processEvents(ExcludeUserInputEvents)' too.
- P277. Mended 2026-12-24, by hand: the open ends of P260, what a scene of Qt
  3D lacks and what draws takes for granted. 21 of 41 ways tried ended the
  program: 6 of 10 with a QArmature, 8 of 9 with joints, 7 of 22 with a
  QRenderTarget.
  - A QArmature whose skeleton is outside of the scene, or leaves it, on its
    own or with a node above it: the armature holds the skeleton then, as the
    settings of a scene do with their frame graph ('cute_skeletons.cpp').
  - A QJoint in a scene and in no skeleton of it, where there is an armature:
    a skeleton nobody is told of has those. In C++ Qt looks for the skeleton
    of each joint that is new or changed, and finds none.
  - A joint added to a skeleton that was drawn: RuntimeError. Qt reads its
    joints once, as its root joint (P260).
  - A QRenderTarget with no output, an output with no texture, or with one of
    no size or outside of the scene: Qt lets go of one of 64 batches of
    changes with each frame it cannot draw so, and the program ended with the
    65th. It draws into a texture of one pixel nobody is told of now
    ('cute_targets.cpp'), until there is a better one: a texture given the
    size of a window has none for a while.
- P276. Found and mended 2026-12-24, by hand: a QRenderCapture of Qt 3D that
  leaves its scene while a picture asked for by 'requestCapture' is on its
  way ended the program with one of the next frames: by 'setParent' to None
  or to a node that is not in the scene, and with a node above it, by that
  one's 'deleteLater' or 'setParent'. Its own 'deleteLater' was mended
  already (P272), and waited for ever where no picture came, as for one that
  is not drawn.
  - Why, from Qt's source: what draws looks up each capture by its number as
    its picture is there, some frames later on some systems, and uses what it
    finds, which is nothing by then.
  - Now it waits as a component does (P275), in 'cute_components_leave.cpp':
    it has its new parent at once, or none, and leaves the scene once the
    picture has come. Where none comes within 20 frames that were drawn, it
    goes without: no picture is that long on its way.
  - One that is removed on its own is drawn on for ten of these, so a picture
    asked for just before still comes. One that leaves with its frame graph
    is drawn no more: its picture comes only where it was on its way.
  - The settings of a scene hold their frame graph also where that leaves so
    ('cuteBringIntoScene').
- P275. Found and mended 2026-12-24, by hand, with the user's yes to Qt's
  private QChangeArbiter: a component of Qt 3D that leaves an entity which
  stays in the scene ended the program with the next frame, in C++ alone as
  well. Tried with a QPointLight, a QDirectionalLight, a QLayer, a
  QLevelOfDetail, a QShaderData and a QPhongMaterial; a QTorusMesh and a
  QRenderSettings ended it only in the last way.
  - The ways: 'deleteLater' of the component, with 'removeComponent' before
    it or without; 'setParent' to None or to a node that is not in the scene;
    and a component two entities have, or that was moved from one to the
    other, whose first entity goes: that is its parent, and takes it along.
  - Why, from Qt's source: 'QEntity::removeComponent' notes the change for
    the next frame, with the address of the component. A frame clears what is
    gone first and reads the notes after that. A note about a component that
    is gone is thrown away, and what draws the entity looks for it still; or
    it was read by an address that was no more, as the hook of P260 looked
    once, as the component was added.
  - Now a component waits until a frame has read the note, in the ritual file
    'cute_components_leave.cpp': one that is to be removed goes some
    thousandths of a second later, and one given another parent has it at
    once. One that leaves the scene leaves the entities that stay:
    'components()' has it no more. Where no frame comes it waits, and is
    looked for once a second.
  - A QRenderSettings waits for nothing: no entity is asked for it, and all
    of a scene are read into one place.
  - So does a component that C++ or QML made, from the moment Python meets it
    or a node above it ('QNode._startStanding'). What QML removes by itself,
    with no Python in between, goes as Qt has it.
- P274. Found and mended 2026-12-24, by hand: objects handed to where they
  cannot be. A walk hands each function that takes an object the very one it
  is called of, two to each other, what it hands out itself, what another of
  its class hands out, and an index or a selection of another and larger
  model.
  - A widget in the layout that is for it: P231 left that to Qt, which says
    so in some functions and goes around for ever in
    'QGridLayout.addWidget(w)', 'QFormLayout.setWidget', 'setMenuBar',
    'replaceWidget' and the two of a QStackedLayout; and 'setLayout' of a
    layout the widget is in already.
  - What Qt made inside of a widget for its own use, as the viewport of a
    view as the widget of a cell, or the page stack of a QTabWidget as a
    page: refused in one place for all functions that put a widget into
    another ('Ugly._isInnerPart').
  - What a widget has, handed back to it: 'setTabBar(tabs.tabBar())' and the
    scroll bars of an area, and the data proxy of a series of the two parts
    with graphs: Qt removed it, and then used it. Now it stays.
  - A page in two places of a wizard, or in two; the scroll bar or the tab
    bar of another; the handle of a QSplitter as a widget to split.
  - Two that ask each other for ever: a QProxyStyle built on itself, items of
    Qt Quick as the masks of each other, pie slices in each other, a
    QStateMachine in itself, a QCompleter on what it found itself, a tab bar
    on its own tab, two QGraphicsWidgets in each other. The last was looked
    for since P231, and was missed: the look had the name of another one that
    a QObject has.
  - A menu that was made a plain part of a widget, by
    'menu.setParent(window)' or by a layout, ended the program as it was
    opened, by 'popup' or by its button. It is a window again as it is
    opened.
  - 'QTreeWidget.setSelectionModel' of what selects in another model.
  - 'QTextCharFormat.fontFamily' of a list of no families: no text.
  - The 'invisibleRootItem' of a QStandardItemModel, put into a model or into
    an item, and items in a circle: 'QStandardItem._refuseInside'. A
    QAnimationGroup in itself, or in one that is in it.
  - The engines of a QPrinter in 'setEngines': none to print with, or one Qt
    made, of this printer or of another. The two it has are left as they are.
  - An index of another model, handed to a QIdentityProxyModel or a
    QTransposeProxyModel, as one of the source or of another proxy: Qt trusts
    it, and the source read what the other had put into it. ValueError where
    a program asks; where Qt does, as for a view, it is no index, with a
    warning, as a QSortFilterProxyModel says it.
  - 'setContent' of a QQuickView or a QQuickWidget: Qt shows a QQuickItem,
    and removes anything else it is handed, be it the view itself. TypeError;
    and ValueError for the 'contentItem' of a window.
  - Events a program sends itself: the paint of a QGroupBox outside of any,
    the menu of a QWebEngineView nobody asked for, and a QTimerEvent of the
    number 0 for a QLineEdit, which dragged for ever;
    'QWebEngineFrame.printToPdf' with a QJSValue that has no function.
  - 'QQuickFramebufferObject.Renderer.createFramebufferObject' with no OpenGL
    context: RuntimeError, as all else that needs one has it.
  - A second QQmlModuleRegistration of the same module, with which Qt ends
    the program: ValueError. One that goes gives its name back.
  ValueError says what is wrong, where there is nothing to be done.
- P273. Found and mended 2026-12-24, by hand: 'model.disconnect()' with
  nothing named ended the connections of Qt too, as in C++, where Qt warns of
  it. A view was not told any more that its model went, a page of the web
  engine not to its view, a chart not of a slice: the end of any of them
  ended the program. It ends every connection the program made now, by
  'signal.connect' and by 'QObject.connect', as 'signal.disconnect()' does of
  one signal since it is there, and leaves alone what Qt and cutienator
  connected ('QObject._endLinks'). With a signal, a receiver or a slot named
  see P298.
- P272. Found and mended 2026-12-24, by hand: two objects of which one was
  handed to the other, and one of them goes while the other is on the screen.
  P245 looked at the same with nothing on the screen. Found by a walk that
  hands a real object to each function that takes one, in five ways: what was
  handed over is removed, or nobody holds it, or the one that took it goes,
  or a second takes its place, or two share it. Then what is left is drawn,
  gets the mouse and keys, and is asked all it can tell.
  - Views: a widget in a cell ('setIndexWidget', 'setCellWidget',
    'setItemWidget'), the delegate of a row or a column, the header item of a
    second table or tree, the same QItemEditorCreatorBase in two factories.
  - Widgets: the bar of a QTabWidget, which gives way to one with the same
    tabs; a widget on two tabs; its own page stack as a page of a QTabWidget,
    for which Qt went around for ever; the menu of a QMdiSubWindow, which was
    no menu any more, so that 'showSystemMenu' ended the program with any;
    the proxy of a QFileDialog; 'QCompleter.complete' with no widget; a
    layout of two QGraphicsWidgets.
  - The application: 'deleteLater' of its style, its screens, its clipboard,
    its style hints, its input method, a device Qt found, the main thread and
    the event dispatcher: RuntimeError, as in P271. 'app.deleteLater()' in
    the loop waits for the end of the loop.
  - Charts and graphs: the chart of a QChartView; an axis or a series of
    another chart; a series, an axis, an item and an input handler of
    QtDataVisualization; the axis of a QValue3DAxisFormatter.
  - Qt 3D: an aspect in two engines; the root entity, which its engine
    shares; a QBoundingVolume whose view has no geometry; a second
    QRenderSettings in a scene, once it goes; the frame graph of another
    window.
  - Others: a QJSManagedValue without its engine; a QQuickWindow or
    QQuickView without its QQuickRenderControl, and 'prepareThread' of one
    without a window; the layout of another QTextDocument; the QOpenGLContext
    one shares with, and QOpenGLFunctions of one not created; the active
    stack of a QUndoGroup it is not in; the default way of a QHistoryState;
    the mask generator of a QWebSocket; the manager of a
    QNetworkReplyWrapper; the core of a QDesignerIntegration.
  - Databases and Wayland: the driver of a QSqlDatabase, asked to go or
    handed to a second one; the graph item of QtGraphsWidgets, whose
    QQuickWidget goes on asking the component it was made with; the extension
    of a QWaylandObject, the window of a QWaylandOutput, the surface of a
    QWaylandSurfaceGrabber and of a QWaylandView, the item a
    QWaylandQuickShellSurfaceItem moves.
  - The style of the application: a QProxyStyle built on it,
    'QProxyStyle(app.style())', took it along as it went, and a
    QGraphicsScene would; the popup of two QCompleters; the icons of another
    QFileDialog; a QRenderCapture whose picture has not come goes after it
    has.
  - A set of bars of another series, in QtCharts and in QtGraphs: Qt took it
    for both; the renderer a QGraphicsSvgItem was made with, handed back to
    it by 'setSharedRenderer': Qt removed it, and then used it.
  - The frame graph a scene of Qt 3D is drawn by, or a node it hangs on,
    taken out of the scene by 'setParent(None)': the QRenderSettings hold it
    from then on, for as long as they draw by it. A second QRenderSettings in
    a scene, taken out of it.
  - A series, an axis, an item, a theme or an input handler of another 3D
    graph, in QtDataVisualization and in QtGraphsWidgets ('_refuseShared'),
    and one axis as two of the same graph: the debug build of Qt refuses
    both. A series 'removeSeries' took out of a graph of QtGraphsWidgets went
    with that graph all the same, as Qt leaves it a child of it: it is the
    program's own now.
  - Each series, axis, item and theme of a 3D graph in a QQuickWidget, and
    the axes, the theme and the input handler such a graph, or one of
    QtDataVisualization, made for itself: the graph takes it out before it
    goes, and makes itself another where it needs one. The walks had missed
    these eleven: they never had such a graph on the screen, and they left
    out every function that takes a class of another part of Qt which nothing
    had loaded yet.
  - What is dragged or copied: the QMimeData of a QDrag or of the clipboard,
    asked to go or handed to both. A QDataWidgetMapper with 'setModel(None)'.
    The root and the aspects of a Qt3DWindow, and the texture of a sprite
    sheet.
  - Wayland: a QWaylandSeat without its compositor, and a pointer, a
    keyboard, a touch and a drag without their seat, which go together now;
    'seat.initialize()' twice; 'overrideSelection' of a compositor that was
    not created; the output of a QWaylandQuickItem or a QWaylandView.
  - The two lines of a QAreaSeries: the area is drawn without one that goes,
    and holds those its constructor is given, as those that are set. A shader
    of a QOpenGLShaderProgram, which Qt means to take out and does not.
  - The object of a QBasicTimer, which got its events after its end; a
    QEventLoopLocker without its loop or thread; the cookie jar of a
    QNetworkAccessManager, which gets an empty one, and its cache, which
    belongs to it.
  - The QWebChannel of a web page; the profile a QWebEngineView was made
    with, which waits now until the page of the view has gone, as P270 has it
    of any other page; the job of two QQuickWindows.
  - A part that Qt made inside of a widget and that a program is handed for a
    place, or finds by 'findChild': the handle of a QSplitter, the button of
    an action or of a separator in a QToolBar, a button of a QWizard, the
    QLineEdit of a QSpinBox or a QComboBox, what is in a QFileDialog, a
    QCalendarWidget, a QVideoWidget or a QWebEngineView, and in a QWizard
    beside its pages. 13 of 18 widgets tried ended the program once such a
    part was asked to go: RuntimeError ('QWidget._neededBy'). Not what a form
    was read into, nor what a function makes for the program, as
    'addToolBar'.
  - The layout Qt gives a QMainWindow, a QDockWidget, a QToolBar or a
    QMessageBox: 'window.layout().deleteLater()', as one does with that of a
    plain widget, ended the program: RuntimeError ('QLayout._neededBy').
  What belongs to one alone raises ValueError where a second is to have it
  ('CuteMixin._refuseTaken'); what goes on being used raises RuntimeError at
  'deleteLater' and 'setParent' ('CuteMixin._neededBy'); all else lets go in
  time. 'QQuickWindow.grabWindow' of a closed window (P271) asks a private
  header of Qt, 'qquickwindow_p.h', as Qt has no public way to ask.
- P271. Found and mended 2026-12-24, by hand: objects Qt made, hands out, and
  goes on using without a look. A program that asked one to go, by
  'deleteLater', ended with the next use of its owner. Found by a walk that
  removes each QObject 1,888 classes hand out while their owner is on the
  screen, and then goes on with the owner.
  - 'deleteLater' and 'setParent' raise RuntimeError for them now, with the name
    of the owner ('CuteMixin._keptByQt'): the 'popup' of a QCompleter, also one
    it was handed; the 'renderer' of a QSvgWidget; what 'start' of a QAudioSink
    and a QAudioSource gives; the 'videoSink' of a QVideoWidget; the 'context'
    of a QOpenGLWidget and a QOpenGLWindow; the 'quickWindow' of a
    QQuickWidget; the network manager of a QQmlEngine; the selector of a
    QQmlFileSelector; the 'maskGenerator' of a QWebSocket; the 'scene' of a
    graph, and the theme in use; four objects Qt 3D makes for its own; the
    model of a QWebEngineHistory. One the program made goes as before.
  - The 'rootContext' of an engine and the 'contentItem' of a window are known
    by who has them, however the program came by them.
  - A QRenderCaptureReply asked to go before its picture has come goes after.
  - 'view.close()' and then 'view.grabWindow()' of a QQuickView that was on the
    screen ended the program too: RuntimeError says to show it, or to use
    'hide' ('cute_window_state.cpp').
- P270. Found and mended 2026-12-24, by hand: a QWebEngineProfile a program
  removes while a QWebEnginePage has it ended the program with the next use of
  the page; Qt says 'Expect troubles!' and goes on. By 'deleteLater' it waits
  now until no page has it, as that of Qt Quick does; removed at once, as with
  its parent, it takes its pages along first; and the one Qt keeps for pages
  made with none stays ('CuteProfilePages' in q_web_engine_profile.cpp).
- P269. Found and mended 2026-12-24, by hand: what an object hands out and takes
  along as it goes, with nobody told. A walk gets everything each of 1,888
  classes hands out by a function that takes nothing, removes the object, and
  asks what was handed out, with freed memory overwritten.
  - The settings and the scripts of a QWebEnginePage or QWebEngineProfile, and
    the store of certificates; the 'paintEngine' of a QPdfWriter, a QPrinter
    and a QPainter; the 'painter' of a QPaintEngine, of its state and of a
    QWidget, which is Qt's own where Qt paints a widget on a device of the
    program; the printer of the three dialogs that print; the
    'iconProvider' of a QFileDialog and a QFileSystemModel; the swap chain of a
    QQuickWindow. Each is looked for before each use: the function that gave it
    is asked again ('CuteMixin._cuteOfOwn', a new way of 'SoughtUgly'). Where
    it is gone every use raises RuntimeError. One the program made and handed
    over stays its own.
  - A QAccessibleInterface, which speaks for a widget to a screen reader, and
    the eleven sorts it hands out: Qt is asked by its number ('AccessibleUgly').
  - 'binding' and its like of a QBindable whose object is gone.
  - A QLegendMarker the program removed: the legend went on painting it. A
    program removes none now. And the guard of a list looks whether each object
    is there before it watches it ('cute_guards.cpp').
  - Qt's own, and no fault here: a component taken out of a scene of Qt 3D that
    is drawn and removed at once, by 'delete' in C++ or by
    'sendPostedEvents(None, QEvent.Type.DeferredDelete)', ends the program in
    C++ alone as well. 'deleteLater' and the loop do not.
- P268. Found and mended 2026-12-24, by hand: what Qt hands a function of the
  program by its address for the length of one call, and the program keeps. Of
  an event every use after the call was refused, and of a value a copy made, but
  not of a QPainter ('paint', 'drawControl'), a QStyleOption
  ('initStyleOption'), a QMatrix4x4 ('QGraphicsTransform.applyTo'), a stream, a
  QPalette ('polish'), a QWebEngineUrlRequestInfo and 19 more classes: their use
  read, and wrote, the memory they had been in. A painter is over with the call
  now, 'Qt lent it to 'paint' for that call alone', and what Qt can copy is a
  copy of the program's own ('CuteMixin.__call_classes__').
- P267. Found and mended 2026-12-24, by hand, by the walk of everything the web
  engine hands out in a signal or a handler, asked inside of it, after it, and
  once the page is gone (812 calls, 60 ended). 'info.setHttpHeader(name,
  value)' with a name or a value HTTP does not allow, and
  'setHttpAcceptLanguage' with the end of a line, raise ValueError: Chromium
  ends the program for either. 'createStandardContextMenu()' where nobody asked
  for a menu, and a QWebEngineFullScreenRequest or
  QWebEngineRegisterProtocolHandlerRequest a program made itself, raise
  RuntimeError. 'chooseFiles' with no name takes it for an empty one, and
  raises ValueError for a type of file that is neither a suffix nor a type.
- P266. Found and mended 2026-12-24, by hand, by the walk of every function of
  QtWidgets on something being drawn (198 classes, 16,760 calls, 9 ended):
  'layout.setParent(None)' of the layout of a widget, or any other parent,
  ended the program as the widget was resized, in C++ alone too: RuntimeError
  says to use 'setLayout' or 'deleteLater'. 'item.stackBefore(other)' of items
  in two scenes read past the end of a list: ValueError. None is refused by
  'QCompleter.setPopup' and by the two functions of a QGraphicsItem for event
  filters.
- P265. Found and mended 2026-12-24, by hand, by the same walk of QtCharts: a
  chart with a QBoxPlotSeries or a QCandlestickSeries and axes that was drawn
  once and leaves its view, or loses the series, ended the program a moment
  later. Its items change their size without a word to the scene, whose index
  goes on naming them where they were; so in C++ alone. A scene with such a chart
  is searched without an index now ('QGraphicsScene.ItemIndexMethod.NoIndex',
  'cuteUnindex' in q_chart.cpp). None is refused by 'attachAxis' and
  'detachAxis' of a series.
- P264. Found and mended 2026-12-24, by hand: a QAspectEngine lived on that
  nobody held any more, once in 40 runs of the tests of P215 on a machine with
  much to do. An object that is no QObject is noted by its address as it is
  handed to Qt, and 'Ugly.call' takes the note; one made for a constructor, a
  function with no object or the elements of a list stayed. Once Qt had
  removed the object and used its memory for something else, the next call to
  hand that over took the note for its own, and an unrelated cute object held
  the one it was called on. A note goes with the call it was made for now
  ('Rituals.forgetLoose'). 46 of the 371 test files had left some, and 9 did
  still, by a call that is refused before it runs: see P278.
- P263. Found and mended 2026-12-24, by hand, by the walk of P261 over all 343
  classes of QtGui with a screen (22,218 calls, 16 of which ended the program
  or never came back): 'QActionGroup.addAction(None)' is refused;
  'QBackingStore.endPaint()' before there is anything to paint on, and
  'setDirty', 'testDirty', 'clearDirty' and 'syncState' of a QPaintEngine no
  QPainter paints with, raise RuntimeError; 'drawLines', 'drawPoints' and
  'drawRects' of a QPaintEngine with a number below 0, which Qt counts down
  for ever, ValueError.
- P262. Found and mended 2026-12-24, by hand: what was lost while an exception
  the program catches was on its way out of Qt. No function of the program is
  called meanwhile, and Qt went on with what else was due in the same turn: a
  QTimer that fires once fired for nobody, and of five queued signals, the
  second of which raised, the last three were never heard. 'app.exec()' waited
  for such a timer for ever. Found by a test of P240 on a screen, on a machine
  with much to do.
  - The timers and the posted events of that thread wait now until the
    exception is out, and then come in their order, what was posted since
    behind them ('CuteWaiting' in 'cute_loops.cpp'). So do 'timerEvent' and
    'customEvent' of a class of the program.
  - What belongs to the very event it was raised in is cut short, as before: a
    second function of the same 'signal.emit()' is not called.
  - One nobody catches comes out of 'app.exec()' as before; what waited is told
    by the next loop.
  - An exception raised in a thread of Qt's own, and a key or a click that
    comes in that very moment: see P278.
- P261. Found and mended 2026-12-24, by hand: windows, items and functions of
  OpenGL on a screen that is there. Until that night all but the rendering
  classes had been tried where Qt cannot draw: gcheap has a screen in memory,
  OpenGL and Vulkan drawn by the processor and a sound server now
  ('~/soft_gl.sh', '~/sound.sh'), and every function of 620 classes was called
  on an object that was being drawn just then ('tmp/keep/with_opengl'). Each
  of these ended the program:
  - A window shown inside of one that was never shown, as either goes: Qt's
    destructor made its window then, for an object half gone. In C++ alone too
    ('w.cpp'). The Cute++ classes of the 12 kinds of windows have a
    destructor.
  - 'QQuickFramebufferObject.createRenderer' that raises, or gives None. The
    exception comes out where Python was, and the item draws nothing, with the
    words Qt has for a QQuickRhiItem.
  - 'updatePaintNode(None, None)' of a QQuickPaintedItem or a
    QQuickFramebufferObject, called outside of a frame: ValueError.
  - 'glDrawArraysIndirect' and 'glDrawElementsIndirect' (16 places), given
    None or an offset with no buffer bound. They take memory too now, as the
    'glMultiDraw...' ones. An offset of less than 4096 with no buffer bound is
    refused by each of the functions that take one.
  - 'QOpenGLTexture.generateMipMaps' from a level the texture has not, and
    'glInvalidateTexSubImage' of a texture that is not there, both in the
    driver.
  - 'setSharedPainter' of a QCanvasPainterWidget or its item's renderer after
    it was drawn; 'QCanvasPainterItemRenderer.synchronize' by the program.
  - 'QAudioSink.start(None)' and 'QAudioSource.start(None)', which needs a
    sound card to be seen, and 'QOpenGLContext.getProcAddress(None)'.
  And one that said nothing: 'page.printToPdf(function)' of a page Qt cannot
  print, or prints already, never called the function, as Qt 6.12 does not. It
  is handed an empty document. Found as Qt WebEngine runs on gcheap now: two of
  the five tests that always failed there missed a font, and there was none.
  The third was right: 'QBarrier.done' of QtTaskTree was left out, and is a
  signal now. Behind it: 'textureTransformChanged' of a sprite sheet of Qt 3D
  and of a QTextureMaterial could be connected only where the program had
  asked for a QMatrix3x3 before.
  Open: a renderer that 'createRenderer' gives and nobody holds is P189.
- P260. Found and mended 2026-12-24, by hand, as P261: Qt 3D and the graphs of
  QtDataVisualization, where Qt does not look for what it draws by. 47 of
  4,602 calls ended the program, and none of 4,627 does now.
  - A Qt3DWindow shown with no OpenGL, whoever shows it: RuntimeError
    ('cuteMayDraw', 'cute_drawing.cpp'). An engine made by hand goes on there
    and draws nothing, but for a scene with no QRenderSettings, for which Qt
    waited for ever.
  - 'setActiveFrameGraph(None)', and the frame graph in use removed: the
    settings hold one that draws nothing then, and tell a program None.
  - A branch of the frame graph that names no surface, as one that draws into
    a texture: the window is the surface of what names none. And a frame graph
    that hangs on a node outside of the scene.
  - A QSkeleton without a root joint, a QArmature without a skeleton, a
    component whose parent is outside of the scene and which goes
    ('cute_scene_parts.cpp'). Another root joint for a skeleton that was
    drawn: RuntimeError.
  - 'QAspectEngine.processFrame' with no scene; a QRenderAspect taken out of
    an engine; 'QRenderAspect.SubmissionType.Manual', for which Qt waited for
    ever.
  - A texture format the renderer of a Qt3DWindow has not, over which Qt goes
    around for ever: ValueError, at once or as the window is shown.
  - A Q3DBars, Q3DScatter or Q3DSurface with a format of the core profile:
    RuntimeError ('cute_graph_format.cpp'); 'addSeries(None)' of the last two.
  Left open here and mended since, as P277: a QArmature whose skeleton is
  outside of the scene; a QJoint in a scene and in no skeleton, where there is
  an armature; a render target nothing can be drawn into, after 64 frames.
- P259. Found and mended 2026-12-24, by hand: a list or an object that QML
  writes into a property of 'object' came as a closed 'QVariant(QJSValue)',
  and into a slot as a list or a dict. It is a list or a dict in both
  ('CuteValue.fromScript').
- P258. Found and mended 2026-12-24, by hand: addresses where a program wants
  what lies there. 'glGetString' and 'glGetStringi' give the text (46 places
  in 28 classes); 'QMatrix4x4.data()' and 'constData()' the 16 numbers, as the
  other matrices do, and 'matrix[row, column]' reads and writes one. On the
  way: the docstring of QUrl said that 7 functions raise NotImplementedError,
  which have worked since 2026-12-01. Left as addresses: 'QOpenGLBuffer.map'
  and its like (P226).
- P257. Found and mended 2026-12-24, by hand: the numbers of numpy. 'QPoint(x,
  y)' of two numbers out of an array was refused, as was every function: 48 of
  66 everyday ways, by an example of PySide6 that draws with OpenGL. What
  gives a number by '__index__' or '__float__' is that number now, also
  'Decimal', 'Fraction' and one element of an array of torch; and what holds
  things in an order is the list a function takes: an array, 'dict.keys()', a
  range, a deque ('PlainValue'). So in the items of a list, in 'emit' and in a
  QVariant, where a view showed nothing for 'item.setData(numpy.int64(3),
  role)'. A set, an iterator and an array for one number are refused, on
  purpose. A QByteArray is taken where Qt reads or writes memory: 'read' gives
  one, and 'normalizedSampleValue' refused it.
- P256. Found and mended 2026-12-24, by hand: a class came out with parts of
  another. Python's collector ran while 'QRect' was being made, and
  cutienator's own callback made QStackedWidget in between, to hold a widget
  by its parent; the hooks of worktoy that make a class know the one they were
  given last. From then on 'QRect(QPoint(0, 0), QSize(1, 1))' was refused with
  the signatures of QStackedWidget. The hooks are given back what they were at
  ('MakingGuard'). By the same way of things 'QRenderTargetOutput.setTexture'
  refused every texture: a late class made while the body naming it still runs
  is caught up with now ('CuteSpace._catchUp'). It was the one such function
  of 2,233 classes. Since 2026-12-25 worktoy does that itself (1.3.0.dev6),
  and '_catchUp' is gone.
- P255. Found and mended 2026-12-23, by hand, on the way to P254: a class of a
  program that is a type of QML had not all its class of Qt has. An item with
  'activeFocusOnTab: true' was an error ("not available in Mine 1.0"), and
  'item.mapToGlobal(0, 0)' no function: QML takes the version of the module for
  that of QQuickItem, and hides what a later Qt added. In C++ the program names
  the version of each class of Qt below its own, by 'qmlRegisterRevision', a
  template that takes a class of C++. A class of a program offers all of it now
  ('cuteOfferAll' of cute_python_types.cpp); Qt's own types stay as they are,
  and a property of the program goes before one of Qt by the same name.
- P254. Found and mended 2026-12-23, by hand, on the way to P253: a property
  of a program that holds an object. It told Qt 'QObject*', whatever class it
  names, so that 'Host { shoe.size: 12 }' in QML, a grouped property, was
  refused ("Cannot assign to non-existent property"), and an object of any
  class was put into it by 'host.setProperty' or by QML. PySide6 can do both;
  its example of it stopped at a name of its own here, 'ListProperty', which
  hid this. The stand-in for the examples has that name now, and the example
  runs to its end.
  - '@Property(QTimer)' tells 'QTimer*' now, and '@Property(Shoe)' of a class
    of the program 'Shoe_1*', the number parting two classes of one name
    ('Signal.findObjectType', 'ritual_cute_object_type'). The type tells the
    method list of the class, which is all QML asks for that.
    'qmlRegisterType' and 'QQmlListProperty[Shoe]' use the same.
  - 'Host { shoe: Boot {} }' needs QML to know Shoe, where the program
    registers Boot alone: each class a property of a registered class holds is
    told to QML by itself, with no name ('PythonTypes._tellHeld',
    'ritual_cute_qml_held_type'). PySide6 has the program write
    '@QmlAnonymous' for it.
  - An object of another class is refused where QML or 'setProperty' writes it:
    'Host { shoe: Item {} }' is an error of the text, as in C++.
  - A class whose property holds one of its own kind works ('def child(self)
    -> 'Node''). Such a hint in quotes, in a file with 'from __future__ import
    annotations', raised TypeError in a property and a slot; it is read twice.
  OPEN: a property told by a signal of a class above it, which hands over the
  object, stays 'QObject*': Qt looks that signal up by its argument.
- P253. Found and mended 2026-12-23, by hand: what QML does past an object
  (OPEN in P250). QML keeps the function moc wrote for each class of Qt, and
  by it reads every property, and writes what an animation or the first value
  of an object gives. So 'svg.currentFrame' of a QSvgRenderer with nothing
  loaded, and 'NumberAnimation { target: mesh; property: "rings"; to: 0 }',
  ended the program: 9 of 22 ways tried, for an object the program made. A
  walk had QML read and write each property of the classes that look: 1,174
  of the first 9,086 tries ended the program before, most of them graphs with
  no widget to draw in; of all 13,162 none does now.
  - For the properties a cute class looks at first, QML is told to ask the
    object, as everything else does ('CheckedProperties.tellQml',
    'ritual_cute_qml_by_metacall', which needs QML's private header: nothing
    public reaches it). To read one takes QML 67 microseconds in the place of
    0.2, as the cute class does it; one written in Python takes 47. Where only
    the writing is looked at, it takes 0.25.
  - A QPropertyAnimation of an object Qt made itself, as a 'SphereMesh' of QML
    or the renderer of a QSvgWidget: its Cute++ class asks before it writes
    ('cuteWriteChecked'). Qt reads the property as the animation is told of
    it: RuntimeError where it cannot be read yet.
  - P250 said 'MyMesh { rings: 0 }' of a class of the program ends it. It does
    not: QML makes no object of a class built on one of the 77 that look, and
    'qmlRegisterType' says so (NotImplementedError).
  OPEN: what QML's own animations do with an object Qt made, as 'SphereMesh {
  rings: 0 }', which ends the program in C++ too.
- P252. Found and mended 2026-12-23, by hand: a member without a name.
  'Qt.DayOfWeek(300)' makes one, and so does a slip as 'Qt.DayOfWeek(day %
  7)'; where Qt looks into a table by its number, it read past the end. A
  walk handed three such numbers to every function that takes a member:
  27,058 calls, 418 of which ended the program, in about 45 functions; a
  search in Qt's source found those that read past an end in silence, and
  490 more tries those that do it later, as something is drawn or written.
  - 'CuteMixin._refuseNameless' raises ValueError in 93 functions of 36
    classes, those among them that refused the member that says how many there
    are (P247): brushes, palettes, colour spaces, regions, gradients, icons
    of a theme, writing systems, page sizes, the headers of QHttpHeaders, the
    days of a QCalendarWidget, 'setAttribute' and the corners of a window.
    Where Qt looks first, or takes numbers of the program, as
    'QEvent.Type(1001)', nothing is refused.
  - A QPaintEngine of a program that writes no 'drawPolygon', or one that
    raises, went round without an end, as each of Qt's two calls the other:
    a warning now, and what is raised is raised.
- P251. Found and mended 2026-12-23, by hand: an object Qt holds by its bare
  address goes, by 'deleteLater' or with its parent, and the program goes on.
  P245 found what a plain call reads so; this is what only a use finds. A
  search in Qt's source gave 322 functions and constructors that keep an
  address; of 120 ways tried, as a program would do it, 58 ended the program.
  - Qt3D: what an animation moves, its keyframes and morph targets, the
    animations of a QAnimationGroup, the groups and the entity of a
    QAnimationController. To remove an entity that is animated was enough.
    'QAnimationGroup.removeAnimation' removes it, which Qt's own does not.
  - A device: a stream, a reader or a writer whose QFile or socket went says
    so (RuntimeError, 'Ugly.readDevices'), as a QPainter does since P223; a
    QMovie, a QMediaPlayer, a QAudioDecoder, the sources of NMEA sentences and
    the parts of an upload let go of it.
  - A QStateMachine: animations, senders of signals, error and initial
    states, and the very state it is in.
  - The parts of a QProgressDialog, the delegate of a QDataWidgetMapper, the
    widget a QTextDocument measures by, the shared renderer of SVG items, the
    document of the models of QtPdf, the component of a QQuickView, the data,
    the formatter, the camera and the light of the 3D graphs, the document of
    a TextEdit in QML (OPEN in P247).
  - The source model of a proxy: Qt forgets its rows and tells no view, which
    drew by indexes into what was gone ('cuteTellAsSourceGoes'). What plays
    in a QAudioEngine goes before it, as each uses it in its own removal.
- P250. Found and mended 2026-12-23, by hand: a property by its name went past
  the class file (OPEN in P247). 'mesh.setProperty("rings", 0)', a
  QMetaProperty, a QPropertyAnimation and 'mesh.rings = 0' in QML end in the
  'qt_metacall' of the object, whose Cute++ class hands those a class names
  ('__checked_reads__', '__checked_writes__') to 'CheckedProperties': the
  function of the cute class reads or writes it, and what it raises comes out
  where the program called, or out of 'app.exec()'. 77 classes name some.
  - A walk read, wrote, reset and animated each property of 900 classes by its
    name: 48,245 tries. Before, 'QSvgRenderer().property("currentFrame")' and
    'QCamera().setProperty("focusDistance", 1.0)' ended the program too: a
    list of what an object has was enough.
  - Mends that live in the ritual of a setter, as that of 'setDocument' of a
    QTextEdit (P245), hold for the name too.
  - 'QWaylandCompositor.setDefaultOutput' gives an output with no compositor
    this one first: Qt went on using it after its end.
  What stood OPEN here is P253.
- P249. Found and mended 2026-12-23, by hand: 'QJsonValue([1, 2])' and
  'QCborValue({...})' raised 'IllegalInstantiation' in a program that names no
  QJsonArray, no QCborArray: the function made one of a class that nobody had
  brought in. So did 'headerDataChanged.emit(...)' of a model before the first
  QModelIndex, and the functions a program hands to 'findText' and to the two
  that ask for an icon of QtWebEngineCore. A look through all class files
  found 59 such uses, and these six come before the class is there.
- P248. Found and mended 2026-12-23, by hand, the point P242 left open, and
  wider than it said: 'model.blockSignals(True); model.clear();
  model.blockSignals(False)' on a tree of a QStandardItemModel, as many do. A
  plain QTreeView kept places inside of items that were gone and read there as
  it drew next; so did the proxies that hand on. 32 of 84 ways ended the
  program, with 'removeRow', 'setRowCount(0)', 'takeRow' and a QSignalBlocker.
  - Qt's own views and proxies are told that the layout will change before the
    rows go, and that it has as the signals are open again: what is chosen and
    what is open stays. Where nobody opens them, they are told as the program
    is back in its loop, or as a view is asked for something before. No row
    went: nothing is sent.
  - The functions of the program hear nothing: it has blocked the signals.
  - 'cute_quiet_rows.cpp', and 'ViewUgly' ('occult/_view_ugly.py'), which a
    view calls Qt by. In it too: the rows of a QTreeWidget, a proxy whose own
    signals are blocked, a QSignalBlocker, one item put in the place of
    another, and 'beginRemoveRows' of a model of the program. 164 ways tried.
  - The first of it, never committed, told the program's functions as well,
    and one that asks for the layout was called without end. A reader found
    it, and nine more; written anew.
- P247. Found and mended 2026-12-23, by hand: plain arguments that ended the
  program. A walk called every function of 1,791 classes with 0, 1, -1, 300,
  -300, empty text, an index of nothing or of another model, and None, on an
  object just made and on one with something in it: 509,237 calls, 1,386 of
  which ended the program, in 228 functions; and 7,286 calls in 58 packages
  never walked before, 509 of which did, in 78 functions. It runs under an
  allocator that puts nothing readable beside each block of memory, so that
  a read past the end, silent before, ends the program at once
  (`tmp/keep/plain_arguments/`). A wider walk after it, also of functions that
  take nothing, of inner classes, and on objects made with None: 946,556 calls
  in 117 packages, 1,386 of which ended the program, in 183 functions (the
  same number as before by chance).
  - A number that is no address is refused where Qt takes the address of what
    no cute class stands for: 'QTextStream(1)', the number of a file, and
    'QMessageLogger().debug(5)' ('CuteMixin._anAddress', 120 functions, and
    ClassGenerator writes it).
  - What Qt keeps private in a class was open through the class above it:
    'setModel' of a QListWidget, QTreeWidget and QTableWidget, and
    'QSaveFile.close()', after which 'commit()' saved nothing. RuntimeError
    says what to do.
  - A property read or written on an object of another class (TypeError), rows
    past the end of a QRangeModel (False), an index of another model or whose
    row is gone there (ValueError, RuntimeError), a part of a picture that is
    not in it for 'drawPixmapFragments' and 'qDrawBorderPixmap' (ValueError).
  - An object that is not ready says so (RuntimeError), where Qt has no answer
    of its own for it: an entry of no listing, a style, a server that does not
    listen, a component with no engine, a machine with no table.
  - 'QFileSystemModel().remove(QModelIndex())' had Qt remove the folder the
    program runs in, with all that is in it. False now, as for any index of
    nothing.
  - A painter that paints nothing, as one made on a widget outside of its
    'paintEvent', is refused wherever it is handed to Qt (RuntimeError,
    'QPainter._lookBeforeHanding'): some functions ended the program, others
    did nothing. One begun on a picture of no size, as a delegate makes for a
    row 0 high, draws nothing, as in Qt: Qt is handed another in its place
    ('_noteDevice'). A second reader found that the first of it raised there.
  - The number that says how many members there are, as 'NColorRoles' and
    'NumPresets', where Qt read past its table (ValueError); a loop over all
    members of such a class meets it.
  - An index of another model, for a QFileSystemModel, the models Qt makes for
    a QTreeWidget and its like, and the functions of views that hand it on
    without a look (ValueError). 'QRangeModel.match' from an index of nothing
    finds nothing: a QComboBox of an empty one ended the program.
  - A copy of a message of QtProtobuf had no room for its fields: 'copy.copy'
    makes one of its own class. 'QTaskTree.runBlocking' with no recipe waited
    for ever (RuntimeError).
  - The proxies of the graphs hear their model themselves, by
    'cute_model_proxies.cpp' in QtGraphs and in QtDataVisualization: a model
    given and filled in the same turn, or a column put in, ended the program. A
    sphere of 1 ring and its like, as mesh, view and geometry, raise ValueError
    ('ShapeUgly').
  - Ordinary use among them: 'sound.setSource(url); sound.pause()',
    'QHttpHeaders().intValue(...)', an axis at no side of a chart, a
    QQmlComponent that goes while it loads.
  - An exception a function of the program raised in a thread Qt has made for
    itself ended the loop of that thread since P240, and a QQmlEngine waited
    for it without an end. Such a loop is left alone ('cuteMayEnd').
  - 'query.bindValue(1, 7); query.bindValue(2, 8)' of SQLite, places counted
    from 1, ended the program in 'exec': 'Parameter count mismatch' now.
  - A check names the class it asks, 'QQmlComponent.engine(self)': by
    'self.engine()' it met what a class of the program had put there, as
    'self.engine = engine'. A third reader found it; 118 places, some of
    P232 to P246 among them.
  OPEN: the classes of QtHttpServer, QtGrpc and QtBluetooth, deferred. (A
  property by its name is P250, the QTextDocument of a TextEdit in QML P251.)
- P246. Found and mended 2026-12-23, by hand, by the walks of P244 and P245:
  17 calls that ended the program each by itself. 'QLCDNumber(0)',
  'QAudioEngine(0)', a QChart of the type 'ChartTypeUndefined',
  'QColumnView().createColumn(...)' and 'setPreviewColumnVisible' before
  there is a model, 'action.setMenu(...)' of what is no menu,
  'QQmlEngine().urlInterceptor()', 'recalculate' of the four formatters in no
  axis, four functions of QtGraphs that ask who calls them,
  'Q3DCamera.copyValuesFrom(light)', 'populateCopy' of a logarithmic
  formatter to a plain one, 'QPdfLinkModel().itemData(...)' of no row, an
  axis for a 'Q3DBarsWidgetItem' and its like before 'setWidget', and a
  window shown after 'overrideWindowFlags(Qt.WindowType.Widget)'.
  ValueError, TypeError or RuntimeError say what is wrong; what can be done
  is done.
  What it left open, a 'QItemModelBarDataProxy' and its like with a model and
  no series, is in P247.
  Found by a reader beside: with a filter on the application that hands on by
  'super().eventFilter(watched, event)', as many do, 'window.menuBar()' was a
  plain QWidget for good, made as Qt was still at its constructor. A cute
  object grows into the class its C++ object has by then ('_growInto').
- P245. Found and mended 2026-12-23, by hand: what Qt kept of an object that
  is gone. A walk hands an object to each of 1,696 functions that take one,
  removes it, and calls all the class has: 12 places ended the program.
  - What a function hands out is looked at first: C++ knows which QObjects
    there are, by the hook of P239 ('ritual_cute_is_object'), and an address
    where one was is None. So 'styleObject' of a QStyleOption, 'source' of a
    drop event, 'shareContext', 'registeredObjects', and any other.
  - The target file of QtCore is opened before that of any other part: the
    application came first, and the hook of P239 missed it.
  - A corner widget of a QTabWidget or a scroll area, a viewport, the widget
    at the side of a QWizard, its pages and buttons, the preview of a
    QColumnView, headers, scroll bars, the field of a box, the button on a
    tab, one Qt made too, and the slices and sets of charts are taken out as
    the event comes that removes them ('cute_before_removal.cpp'); an editor
    whose QTextDocument goes, alone or with its parent, goes on with one of
    its own; a QEventTransition lets go of its source.
  - 'event.child()' in a 'childEvent' is the object of the program, as it is
    made and as it goes: a list kept by it loses the child that went.
- P244. Found and mended 2026-12-23: None where Qt reads through what it is
  handed. Every function of 1,521 classes in 45 parts that takes None was
  called with it, and 762 calls ended the program, as 'stack.addWidget(None)',
  'splitter.addWidget(None)', 'chart.addSeries(None)' and
  'entity.addComponent(None)', and 'widget.event(None)' in nearly every
  class. TypeError now, as for any other wrong argument.
  - ClassGenerator takes None out of these signatures: by a table of 321
    functions ('bin/dev_tooling/never_none.txt'), and of every event and
    QPainter ('FunctionPlan.isNeverNone'). The class files were changed to
    match by a script, 303 of them; a sample run writes the same.
  - Left as they were: where Qt itself hands None on, as the event of
    'QAbstractItemView.edit', which a program passes to 'super()'. And
    'self.resizeEvent(None)' and twelve of its like, by which programs lay
    out what they have: only the 112 functions of Qt that read the event
    refuse it there ('CuteMixin._needEvent').
  Not walked: QtNetwork, QtSql, QtPrintSupport, QtWebEngine, QtBluetooth and
  the like, as before.
- P243. Found and mended 2026-12-23, by hand, the point P227 left open: a
  layout in no window yet, and a widget in it goes. The window tells its
  layout, and here nobody did: 37 of 60 ways ended the program, as
  'layout.addWidget(label); label.deleteLater()' and then 'sizeHint()' or
  'window.setLayout(layout)'. It lets go of the widget now, also of an item,
  a menu bar, the label Qt makes in a QFormLayout, and in a layout inside of
  another, whatever parent the widget has ('Ugly._hearInLayout').
- P242. Found and mended 2026-12-23, by hand: a program changes the rows of its
  model and says 'self.layoutChanged.emit()', as many do. With a
  QSortFilterProxyModel over it and anything chosen in the view, all of 28 ways
  ended the program, in C++ as well: the filter saves what the view holds at
  'layoutAboutToBeChanged', which was never sent.
  - The first of the two is sent before the second where the program did not
    and a proxy hears it: also for 'rowsInserted' and its like, which ended it
    below the proxies that hand changes on (72 of 434 ways, with other signals
    sent by hand). The selection stays where it was.
  - 'beginInsertRows(parent, 3, 1)' and its like, and numbers below 0, raise
    ValueError. One past the end goes through, as programs tell of rows late,
    all at once, or of one too many: the proxies look at that themselves.
  - A filter whose table does not fit the numbers makes it anew first, and
    looks once more as the program is back in the loop ('CuteFilterEar'). What
    a view holds of it is let go of where rows came or went in the middle of a
    change of the layout, which ended the program too.
  What it left open, rows that go while signals are blocked, is P248.
- P241. Found and mended 2026-12-23, by hand, the point P237 left open: a source
  of a QConcatenateTablesProxyModel goes, by 'deleteLater' or with its parent.
  Qt keeps its address: 32 of 41 ways ended the program, some with no source
  gone, as a header past the last row or 'removeSourceModel' of a stranger.
  - Its rows leave the proxy as it goes, with the signals of rows, so that views
    and proxies above follow. Qt asks the source for its rows then, which is no
    model any more: another object answers in its place for that moment
    ('CuteJoinedTables' in q_concatenate_tables_proxy_model.cpp).
  - Rows a source got or lost with its signals blocked are counted anew at its
    next word.
  - ValueError for a source put in twice, a stranger taken out, rows of several
    sources dragged together where the first is no model of the program, and a
    model that would show itself, by way of any proxies: 33 of 36 such circles
    ended the program.
  Two agents tried to break P241 to P246 and found 17 faults, 9 of them new
  with these, two of those crashes. All are mended, each with a test.
- P240. Found and mended 2026-12-23, by hand: an exception a slot raised, and
  the program caught, ended the application without a word. 'try:
  signal.emit() except ValueError: ...' in a slot, the same around
  'processEvents()' and 'dialog.exec()': 'app.exec()' gave 1 a moment later.
  Every loop was told to stop as the slot raised, before anybody knew who
  catches it. And after one that came out of a QEventLoop, every loop started
  later returned at once, until 'app.exec()' ran again.
  - Now the innermost loop alone is told, as its events turn, and is told to
    go on where the exception left before it ('cute_loops.cpp',
    'Rituals._stopLoop'). One nobody catches comes out of 'app.exec()' as
    before, and the functions on 'aboutToQuit' are called, which they were
    not.
  - Each thread has a place of its own for one ('Rituals._findRaiser'). What
    a worker raised inside of its own 'try' came out in the main thread, by
    whichever thread was back from Qt first, and the slots of every other
    thread were skipped meanwhile.
  - What a worker raises and nobody catches comes out of 'app.exec()' now. It
    waited for the next call of Qt to come back, and the window took no
    click any more until then.
  - A dialog or a menu whose 'exec' raises leaves the screen. Left there, it
    kept every other window waiting, for good once the user closed it.
- P239. Found and mended 2026-12-23, by hand: the program lets go of a worker
  while the thread it lives in removes it, after 'worker.done.connect(
  worker.deleteLater)', as Qt's own words on QThread have it. Python asked
  whether it is there, and used it a moment later: the program ended in one
  of 120 runs of a hundred workers each, on a machine with much to do.
  'Ugly.letGo' asks and does in one ritual now, under a lock that every
  QObject passes as it ends, by Qt's own hook, before its memory is given
  back.
- P238. Found and mended 2026-12-23, by hand, by a test of P236 that failed
  once: 'QTimer.singleShot(0, worker.work)' and 'singleShot(ms, worker,
  function)' ran in the thread of the call, where Qt and PySide6 run them in
  the thread the worker lives in. A worker moved to a thread worked in the
  window's. The method of an object Qt has removed is not called.
- P237. Found and mended 2026-12-23, by hand: a program keeps a QModelIndex
  and its row goes. Qt reads through the address a model has inside of each
  index, and 21 of 31 ordinary ways ended the program: 'index =
  model.index(2, 0); model.clear(); index.data()' of a QStandardItemModel, a
  QTreeWidget, a QFileSystemModel, a QSortFilterProxyModel after
  'invalidate()', and the proxies that hand it on. In C++ too.
  - RuntimeError now, for what reads through it and where Qt is handed it.
    'row()', 'column()', 'isValid()' and '==' go on, and so does every index
    whose row is there. One of a model that has nothing inside, as a
    QStringListModel, says what is in its row now, as before.
  - C++ notes each index the program has ('cute_kept_indexes.cpp'), its
    copies, those in lists, and the last thousand that went into a QVariant.
    An item tells of its own end by the destructor of P223; an index of a
    filter proxy is given the new address where the proxy makes its rows
    anew: it says 'row 2 of this parent'; a proxy that hands on what its
    source has asks that; of any other model of Qt a QPersistentModelIndex
    tells. One from QML, whose age nobody knows, is looked for in its model
    before it is read, at 100,000 places at most, or 1,000 where a model of
    the program answers.
  - The OPEN point of P223 is closed: an index of the model inside of a
    QListWidget knows that the widget is gone.
  - No slower: 1,000 indexes made or read take what they took, within 5%.
  OPEN: a model of a program with an 'index' of its own that uses
  'createIndex' has nobody look inside its indexes. (The other one, of a
  QConcatenateTablesProxyModel, is P241.)
  Two agents tried to break these four and found 12 faults, 5 of them there
  before. All are mended, 11 with a test; the twelfth was memory that indexes
  let go of on another thread left behind.
- P236. Built 2026-12-23, by hand, his word "await" ("I accept your
  recommendations"): a coroutine waits for a signal, 'checked = await
  button.clicked', on Qt's own loop ('CuteLoop', P224). It gives what the
  signal hands over: None, the value, or a tuple.
  - 'Signal.__await__' and 'SignalWait': connected as the coroutine comes
    there, and disconnected as it goes on, is cancelled or ends. With
    'asyncio.wait_for', 'gather' and the like.
  - RuntimeError where Qt removes the object meanwhile. A RuntimeWarning where
    no loop of Qt runs in the thread, as under 'asyncio.run(main())' without
    CuteLoop, where the signal could never come.
  - Once each time: what is emitted between two 'await' is not heard.
  - The signal of an object is a 'TiedSignal' since, the one kind that can be
    awaited: 'mock.patch.object' of a class's signal goes on as before.
  - A reader that tried to break it and P235 found 11 faults; 10 are mended,
    and one is asyncio's own rule, now in the docstring. Two of them never
    woke: 'gather' of two signals after some work, for which CuteLoop lets
    tasks just made come to their first 'await' before Qt goes on; and
    'await thread.finished' of a QThread that was quicker, which gives None
    at once now. 'await app.aboutToQuit' goes on, and the coroutine is
    cancelled at its next 'await'. An awaited index follows its row.
- P235. Built 2026-12-23, by hand, his word "truth": 'if index.data():' was
  true for an empty cell, 0 and no text as well, as a QVariant is an object.
  It is the truth of what is held now; 'isValid()' says whether anything is.
  Of a list only the length is asked for, and an object Qt may have removed
  is not looked at.
  - Found with it, and there before: 'action.data().value()' ended the
    program where Qt had removed the QObject and nobody held its cute object.
    C++ notes each QObject Python puts into a QVariant
    ('ritual_cute_held_object_went'): RuntimeError now.
- P234. Found and built 2026-12-23, by hand: what goes along with a window. A
  function that makes a scene, a tree, a list, a table, a model or a window
  with items of a class of its own ends, and Python lets go of all of it. The
  C++ object waits for its removal in Qt's loop, and until then Qt asks the
  items where they are and what they show: that raised RuntimeError ("Qt
  called 'boundingRect' of a 'Item' that Python has let go of") out of the
  next 'app.processEvents()' or 'app.exec()', in 9 of 10 ways tried, with a
  plain QGraphicsItem as well as with one built on QObject too. Qt's own
  functions answer now, as they do for the window itself since long.
  - 'Ugly.isGoingAt' says whether a QObject goes: Qt marks each that
    'deleteLater' was called for, whoever called it, as Qt itself for the
    central widget a window replaces; so does what is inside of one, and what
    nothing but such ones uses, as a model with its one view. The ritual
    'ritual_cute_top_that_stays' reads the mark.
  - Where an item is, Qt is asked: 'scene', 'treeWidget', 'listWidget',
    'tableWidget', 'model' ('__holder_ritual__'), 'parentLayoutItem' and
    'graphicsItem' of a layout in a scene. Of an item of a QLayout Qt cannot
    tell, so its Ugly noted it ('LayoutUgly.layoutAt').
  - Where the scene stays, as the program holds it or a view of it, the error
    is raised as before: that is P189. So does 'scene.render(painter)' of a
    scene the program holds whose view goes: it would draw nothing, without a
    word.
  - A first form kept a table of what goes, in Python. A reader who tried to
    break it ended the program by threads that let go of many QObjects at
    once, and showed the mark Qt sets; the table is gone.
  - Left: 'Flow(widget)', a layout made on a QGraphicsWidget that is in no
    scene, keeps the widget for good, as before.
- P233. Found and built 2026-12-23, by hand: 'left.data() < right.data()' in
  the 'lessThan' of a program, and 'index.data() > 5', raised TypeError, as a
  QVariant had no '<'. Qt 6 has none either, and 'QVariant.compare' for it;
  a QVariant is compared now as Python compares what it holds, on either side
  of '<', '<=', '>' and '>=', and what Python does not compare raises
  TypeError with the names of what is held.
  - Qt's own way was of no use: 'QVariant.compare(a, b) < 0' raised, and
    '== 0' was False whatever the two were, as Qt declares these operators
    with a class it keeps to itself. The four ordering classes compare with
    the number 0 now, as in C++.
  - 'value()' of a number or a text asks C++ twice in the place of four
    times: 17 microseconds in the place of 30.
  - Rows sorted by numbers out of a numpy array: 'lessThan' gave a 'bool' of
    numpy, and was told that it "has to give 'bool' ... but gave 'bool'". A
    single number of numpy is taken as Python's, from every function of a
    program Qt calls.
  - 'QVariant(QTransform()).value()' raised once Qt3DCore was imported, which
    has a 'QTransform' too.
  - On the way: 'self.finished = False' on a class built on QThread said
    "Attempted to overwrite read-only attribute"; it says now that 'finished'
    is a signal of QThread, and that the attribute needs another name.
- P232. Built 2026-12-23, by hand, his word "press": a function put on one
  object, 'label.mousePressEvent = self.onPress', which Qt then calls for that
  object alone.
  - What it was: worktoy's dispatcher refused it at a name with overloads,
    and at any other, as 'thread.run' or 'sizeHint', it was taken without a
    word and never called.
  - How: 'PutOnObject' (cute) is asked by '__setattr__' of every cute object.
    At a name Qt calls itself the function is handed to the object's own
    table of functions in C++, as a class of a program has it as it is made.
    The dispatcher at that one name becomes a 'YieldingDispatcher', the same
    object without '__set__', so that Python reads the object first there, as
    it does everywhere else, and 'super()' still reaches Qt's own. worktoy is
    as it was, and no other name pays: a plain call takes the time it took.
  - An attribute of a class of a program may stand at any name of Qt, as in
    'self.model = model'; Qt goes on calling its own. On an object of a class
    of Qt itself only a function may: 'label.text = 'x'' raises
    AttributeError and names 'setText'; 'rect.x = 5' did nothing before, and
    says so now.
    A script may keep a QObject there, 'window.layout = QVBoxLayout()'.
  - So 300 calls of cutienator's own, 'self.rowCount()' where Qt's function
    is not virtual, are 'QTableWidget.rowCount(self)' now, as C++ calls them
    (tmp/keep/hand_tools/static_calls.py), and so are those on other objects,
    'QObject.thread(context)'. Where it is virtual, 101 calls go through
    'CuteMixin._askVirtual', which an attribute of the program does not hide
    it from.
  - A reader that tried to break it found 4 faults and no crash, all mended:
    those calls on other objects, 'ball.x += 1' 75 times slower (now
    '__free_names__'), a layout kept on a plain widget refused, and notes
    two threads lost.
  - An object Qt made, as 'tree.viewport()', cannot call Python: RuntimeError
    names 'installEventFilter'.
  - On the way: making a QObject takes 6% less time, a QWidget 12%, one of a
    class of a program 16%. Setting an attribute takes a few tenths of a
    microsecond more.
- P224. Found and built 2026-12-23, by hand, his word "loop": a coroutine that
  works with windows: 'asyncio.run(main(), loop_factory=CuteLoop)', from
  'cutienator.native', where 'NativeTasks' stays, which awaits beside Qt's
  loop. No class of Qt was missing, so no list of Qt's names showed it.
  - It is asyncio's own loop over sockets, with a QTimer and Python's own
    selector, which says what is ready as ever, but never waits: Qt watches
    the sockets by QSocketNotifiers and wakes the loop ('CuteSelector').
    asyncio's code for tasks, streams, TLS and processes runs as it is.
  - Tasks go on while a dialog is open, also one a coroutine opened.
  - As the program quits the coroutine is cancelled and 'asyncio.run' gives
    None; where it closes the last window itself, it goes on. Its own end does
    not tell the program that it quits.
  - Ctrl+C is heard at once: Python writes a signal to a socket Qt watches.
    What it raises comes out, in 'app.exec()' as well: Python raises it as the
    next function Qt calls is entered, before any 'try' in there, and 'ctypes'
    dropped it with a line on the screen. 'Rituals._hearLost' has Python's
    'sys.unraisablehook' keep it, from Python 3.8 on.
  - A reader that tried to break it found 13 faults, all mended but one: the
    Ctrl+C above, a result lost where a task left over closed the last window,
    an eager task with a dialog, a dialog that outlives the coroutine, a
    splash screen closed before 'processEvents', the root of QAccessible.
    Left, and in its docstring: two tasks with one and the same 'context=' do
    not go on inside each other's dialogs, as Python enters a context once.
  - What it costs: a line there and back over a socket takes 0.15 ms, 0.03 on
    asyncio's own loop; 300 connections at once with 10 lines each 1.6
    seconds, 0.13 there, most of it in making the notifiers.
  - Not on Windows: processes, which asyncio has on another kind of loop
    alone; Qt's QProcess runs one there.
- P231. Found and built 2026-12-23, by hand: circles. An object given to one
  that is inside of it, or to itself, as a child: Qt looks at none of it and
  goes around for ever, or ends the program, in 12 of 21 ways tried, in C++
  as well. 'setParent' of objects, widgets, windows and the nodes of Qt 3D,
  'setParentItem', 'addToGroup', 'addChild' and its like of a row, and the
  functions that put a widget or a layout in another, as 'area.setWidget
  (window)', raise ValueError now. One of the ways was no mistake at all:
  'scene.createItemGroup(scene.selectedItems())' with a child chosen before
  its parent. It groups them now, the outermost first.
- P230. Found and built 2026-12-23, by hand: Qt's own forms and PySide6's
  own example programs, run with cutienator in the place of PySide6
  (tmp/keep/pyside_parity/uic and examples; what is only PySide6's own form
  is given by a stand-in there). Of 351 forms of Qt Designer in Qt's source,
  written as Python by Qt's 'uic', 298 run; the other 53 are no Python
  programs by themselves.
  - 'import resources_rc': the Python text of Qt's 'rcc' calls
    'qRegisterResourceData', left out with P125 as no header has it. It joins
    the tables to what 'QResource.registerResource' reads, and so calls
    nothing else of Qt. Each name and file of a resource is looked at first.
  - 'Signal(Task)', of any class of Python, also in a slot and a property:
    its objects cross as themselves; it took 'object' alone.
  - '@Slot(QPointF) def f(self, point: Union[QPointF, QPoint])': a hint may
    say more than '@Slot' writes.
  - What a list and a dict of Python have and Qt's have not: 'rows.index(x)',
    'extend', 'pop', 'reverse', 'sort(key=...)' and 'copy' of a list, and
    'get', 'pop', 'setdefault', 'update' and 'copy' of a map. Where Qt has the
    name it is Qt's: 'remove', 'insert', 'count'.
  - 'Q3DSurface()' where there is no OpenGL, as on a remote desktop: Qt
    leaves it half made, and any function of it, or showing it, ended the
    program. RuntimeError now, and 'hasContext()' says it before.
- P229. Found and built 2026-12-23, by hand: what a class statement takes.
  worktoy puts a dispatcher of its own on each class for every name with
  overloads of all it is built on: on a class of a program on QWidget over
  300, of which it writes none, and each class statement took 42 ms (18 on
  QObject, 51 on QMainWindow). 'CuteSpace.getOverloadNames' leaves out the
  names a class inherits whole, which Python finds in the class it is built
  on, as any function: 1.5 ms (0.8, 1.8). The class statements of Qt's own
  classes gain as well: all of QtCore, QtGui and QtWidgets are brought in in
  6.6 seconds in the place of 13.6 (without Python's cache of compiled
  files), with 38 MB less memory. worktoy itself could have the rule, for
  every class with overloads: for the WorkToy session, his word.
- P228. Found and built 2026-12-23, by hand: what everyday programs do with
  Python's own means. By 67 more pieces of everyday code (idioms_h.py,
  idioms_i.py), of areas not tried and of how Python's own things meet Qt's:
  'logging', 'dataclass', 'Generic', 'weakref', threads of Python, mixins.
  - Qt knew a class of a program by its name only where it had a signal, a
    slot, a property or an enumerating class; any other was a 'QFrame' to
    it, and a style sheet's 'Card { ... }' passed it by. Each class built on
    a QObject has a method list now, and 'inherits' knows its name. A class
    on QWidget with nothing of its own goes on drawing the background its
    style sheet gives it.
  - '@Slot(int) def on_box_valueChanged' was not found by its name, as in
    every form of Qt Designer: Python's int is a 'qlonglong', the signal's an
    'int'. 'connectSlotsByName' compares the types as Python has them.
  - 'combo.findData(node)', 'model.match' and 'QVariant(node) ==
    QVariant(node)' never found an object of Python. So a data set anew that
    is equal to the one there is no change to a model, as with any value of
    Qt; what cannot be compared, as two arrays of numpy, is different.
  - 'bits[2] == True' of a QBitArray was False.
  'label.mousePressEvent = self.onPress', a function put on one object, was
  left open for his word, and is built since: P232.
- P227. Found 2026-12-23 by three agents that tried to break the mends of
  P225, and mended that night, by hand: 36 findings, 23 of them new with P222
  to P225 and 13 there before, a few found by two. The rule most of them
  wanted: an object that ends while its bare address is on the way.
  - 'EndMark' remembers the ends since a moment, for whoever holds it: a list
    Qt gave ('scene.items()'), an emission with several functions connected,
    the QVariant of 'itemChange', a QTreeWidgetItemIterator. So the list
    makes nothing before it is read: 'len(scene.items())' with 10,000 items
    took 88 ms and takes 3, it was 1 before P225.
  - A slot told of an item that an earlier slot removed, and a queued one,
    get the item, which says that it is gone; they ended the program.
    'Signal(QPainterPath)' and 240 other value classes arrive, and a
    'Signal(list)' carries any object.
  - 'itemChange' is told of the very child that is being made, and may give
    an item back.
  - An index whose model is gone is handed to nothing of Qt; 'IndexUgly' is
    asked wherever one is, and the indexes of a list know their model.
  - A list with an object that went is not handed on; a QList lets go of what
    is taken out of it.
  - The functions of C of a class of a program that is no QObject are never
    let go of: an item may outlive a class written inside a function, and
    ended the program at its end.
  - An '__lt__' whose answers change while Qt sorts, as one that looks at a
    measured load, or such a 'data', led 'std::stable_sort' past its list.
    C++ remembers the answers while a sort may run ('cute_item_order.cpp'),
    each comparison apart, and forgets them before every ritual.
  - A layout item whose widget is gone raises RuntimeError where Qt reads
    through it, and its 'widget()' gives None ('LayoutUgly'). One moved to
    another layout takes its widget along, as 'addWidget' does. One is in one
    layout alone (ValueError), and one taken out goes with its cute object.
  - A command is pushed once (ValueError). Python removes one never pushed.
  - 'mimeData' of a row with an empty cell among its children: written anew,
    as Qt's own reads through null. A bit of a QBitArray holds the array.
    'QThreadPool.tryTake' of a job that has run gives False again.
  - None is refused by 'QUndoStack.push' and by 'addItem' of a box, a grid
    and a stacked layout (TypeError), as Qt reads through it.
  Seen once more that night, by one agent that tried to break these mends: 11
  faults, 5 of them new with them (test_ledger_p227_what_a_list_holds.py).
  - A list Qt gave holds what is in it again, as a list of Python: the rows
    of 'tree.selectedItems()' were lost as a program took them out one by one
    to put them in elsewhere. Of 10,000 items none is made for it.
  - A class written inside a function goes with all it closes over: the
    functions of C are shared by the class of Qt.
  - Ended the program: a row at the place in memory of one a kept list says
    is gone; a tree iterator kept after its tree, or over 'clear'; an item or
    an index inside of what a queued 'Signal(list)', '(dict)' or '(object)'
    carries; the list a 'mimeData' of the program is lent and keeps.
  - A list of indexes compares and copies them whatever became of their
    model, and is refused where Qt would read them.
  OPEN: an item 'removeItem' takes out of a scene is never removed, as every
  graphics item a program makes and drops (P65). (A layout with no window is
  P243.)
- P222, seen a third time on 2026-12-23: nine faults one agent found in it,
  mended by hand, each with a test (test_ledger_p227_halves_again.py).
  - Ended the program: a list or a map of two halves a function of the
    program gave back to Qt; 'class Rows(QStringList, QVBoxLayout)', whose
    'count' of QList was taken for one the program wrote; 'class Marks(
    QObject, QList[int])', as a specialization was not turned; and an address
    laid into an array of C ('hashInto', 'arg', 'setKeyValues'), always that
    of the first half. 'HalfAddress' is no 'int' any more, so 'ctypes'
    refuses it as an address where nobody named the class.
  - Ran in a circle: a call on an event that is the first half, once another
    class had one as its second.
  - Wrong: 'box.setRect(1, 2, 3, 4)' of a 'class Box(QGraphicsRectItem,
    QRect)' went to the QRect. The class named first is asked with all its
    forms, then converted, and the next only where it refuses the call.
  - Wrong: 'relations' of a QAccessibleInterface beside a QObject was not
    asked, nor any function of a QSSGRenderExtension beside one.
  - A class statement took from another class what it could do; and two
    containers in one class, of which the second was made in the place of
    the first, are refused with TypeError.
- P226. Found and built 2026-12-23, by hand: memory Qt lends for a while. By
  35 more pieces of everyday code, from areas not tried before
  (idioms_f.py), of which this alone stopped one. 'QSharedMemory.data()',
  'QVideoFrame.bits(plane)' and 'QResource.data()' gave a bare address, a
  number; 'QFileDevice.unmap()' took nothing and unmapped nothing; and the
  view 'QFile.map' gives ended the program where it was read after the file
  was closed. Now each gives a memoryview ('LentMemory'), a resource its
  bytes: it is released before Qt takes the memory away, by 'close',
  'unmap', 'detach' or with the parent, and raises ValueError then. While a
  piece of it is held, as 'view[2:6]', the call is refused with BufferError,
  as Python's own 'mmap' does. Left as addresses: 'QOpenGLBuffer.map' and
  the matrices' 'constData'.
- P225. Found 2026-12-23 by two agents that tried to break P222 and P223, and
  mended that night by hand, each run before and after, with a test each
  (test_ledger_p225_findings_of_two_readers.py). 23 faults, 13 of them new
  with P222 and P223, 10 there before.
  - New, and ended the program: a list as the second class ('class
    Shape(QObject, QPolygonF)'), whose functions ran on the QObject; one that
    writes a function of CuteMixin's own working anew (QTextLayout); an item
    Qt made let go of in another thread; 'appendRow([...])' where a slot
    takes the row off; 'print(index)' of a model that is gone.
  - New, and refused what works: 'postEvent', 'stream <<', 'setMenu' and
    'setStringList' with an object of two halves; one whose first half is
    gone; an item 'removeItem' or 'takeRow' gave back, one looked at in a
    slot as Qt takes it out, and a child in a branch taken out. An item was a
    bare QGraphicsItem in a slot told of its removal. A RecursionError stood
    where the error of P189 belongs. A row went in or out fifty times slower
    with many items held.
  - There before, and ended the program: a list Qt gave ('scene.items()')
    read after the items went; 'QCborArray().pop_back()'; an index of a gone
    model in a QItemSelection or a QVariant; an item 'setItem' was given for a
    cell that is not there, after the table; a runnable of 'QRunnable.create'
    after its pool.
  - There before: a 'Property(int)' was animated to 0, as Qt knows no way
    between two 'qlonglong'; the '__lt__' of an item was not asked as Qt
    sorts; 'value.value()' in 'itemChange' raised TypeError for an item, and
    so did a 'Signal(QGraphicsItem)'; two objects of a class of the program
    built on a QPolygonF could not be compared.
- P223. Found and built 2026-12-23, by hand, beside P222: an object that is
  no QObject and that Qt has removed. Nobody told Python, and its next use
  read freed memory: of 25 ordinary ways, as 'scene.clear(); item.rect()', 20
  ended the program, 4 gave a wrong answer or took it. All raise RuntimeError
  now but one, where the item keeps its scene; what two readers then found
  around them is P225. Not P189, which is about holding such an object:
  nothing more is held than before.
  - What Python makes tells of its end by the destructor of its Cute++ class,
    in 35 ritual files ('cuteEndOf...', 'Ugly.noteEnd'): the items of a scene,
    of lists, tables, trees and QStandardItemModel, layout items, commands,
    runnables, and a few more. So do a 'clone' of one, and what
    'scene.addRect' and its like make, as Qt's own lines do it.
  - An item of a view, a model or a layout that Qt makes itself, and the
    macro of a QUndoStack, is of Qt's own class. As the program first holds
    one it is given the table of virtual functions of a class built on its
    own that has another destructor and nothing else ('cuteHaveTell' in
    cute_ends.cpp, 'Ugly.haveTell'), so it tells as those of Python do,
    wherever it is by then. No class of Qt itself is built on these but
    three of toolbars and main windows, whose items are looked for in their
    layout before each use ('SoughtUgly'). (Until 03:00 a
    QPersistentModelIndex watched each row; five of the findings of P225 came
    of it.)
  - A QModelIndex knows when its model is gone ('IndexUgly'), where a cute
    object ever stood for the model.
  Faults found on the way: items taken out of a table or a QStandardItemModel
  stayed in memory for good; and handing over many items took a time that grew
  with the square of how many, 6.4 seconds for 'addTopLevelItems' of 4,000,
  0.16 now. OPEN: the renderers of Qt Quick; a QNetworkProxyFactory and a
  QSqlResult Qt has replaced.
- P222. Built 2026-12-23, by hand, the design P199 left open: 'class
  Worker(QObject, QRunnable)'. An object of a class of a program built on
  several classes of Qt has a C++ object of each, its halves, as in PySide6
  ('CuteHalves'). The first is that of the class built on QObject, wherever it
  is named; for each other one the object holds a cute object of that class,
  and to Qt the object of the program stands behind it.
  - A function of a class of Qt runs on the half of that class, called by the
    object, by 'super()' or by the class: the functions of the second class
    are turned once a program builds such a class.
  - Which half a function of Qt takes as an argument, the name of its ritual
    says ('RitualPlaces', which agrees with c++filt on 63,312 of the 63,455
    names that have one, and says nothing of the others; 'HalfAddress'), and
    for a ritual written by hand its declaration in the ritual file. Where
    nothing says it, it is refused.
  - Works in either order, with three, in QML and in threads: runnables, items
    of scenes and views, commands, native event filters, a QImage, and
    'class View(QOpenGLWidget, QOpenGLFunctions)' of Qt's own examples. Two
    classes built on QObject stay refused, as in C++.
  - 'class Star(QObject, QTextObjectInterface)' draws inside a text by
    'registerHandler', which did nothing without a word: C++ hands Qt one
    object that is both.
- P221. Found and built 2026-12-22, by hand, by 86 short pieces of everyday
  code of PySide6 (tmp/keep/pyside_parity/idioms/), each a program of its
  own; what only its names and forms do ('toTuple', 'toPython', 'clicked=' in
  a constructor, '@QmlElement') is no gap, by his word of 2026-12-17. Four
  things a program could not do:
  - Any object of Python where Qt takes a QVariant: 'item.setData(node,
    role)', 'box.addItem('a', thing)', 'setProperty'. What Qt has no QVariant
    of is carried as it is, by what P43 built for signals, once nothing else
    fits, and 'value()' gives the very object; it goes with the last copy.
    None is an empty QVariant, in a list or a dict as well: a slot giving
    '{'y': None}' to QML raised TypeError. Where Qt, QML or a device reads
    the value itself, and as an item of a list or a map of QVariant, an
    object is refused as before, but for 'QVariant(thing)'. The null of JSON
    and an empty item are None in Python.
  - 'createIndex(row, column, node)' with a node of the program, which
    'internalPointer()' gives back: the ordinary model of a tree. A tuple, a
    text or a float, made for the call, is refused.
  - 'pickle' of every value Qt can write into a QDataStream, as a QPoint, a
    QColor, a QFont and a QImage. A QObject, a QList and what Qt cannot write
    raise TypeError.
  - 'QImage.constBits', 'scanLine' and 'constScanLine' gave an address, and
    'bytes(image.constBits())' a MemoryError: views now, as 'bits' gave. And
    a fault of 'bits': the view read and wrote freed memory once the picture
    was converted, loaded or swapped. Qt's pixels are shared with the views
    now, nothing is copied, and they go with the last of both.
  - 'repr(QPoint(1, 2))' is Qt's own debug text, 'QPoint(1,2)', and
    '<Dot: QPoint(1,2)>' for a class of a program; a QObject is shown as
    before.
  - 'for match in expression.globalMatch(text)' and 'for path in
    QDirIterator(folder)', on 2026-12-23, by 38 whole programs after Qt's
    examples and tutorials: all but these two loops and one item of a table
    named by nothing (P189) ran as they are written.
  Six older tests changed with it.
  Open: a keyword is handed on as it is, 'addItem('a', userData=5)' raises
  AttributeError, as worktoy picks the form by the others alone.
- P220. Found and built 2026-12-22, by hand, by the walk of P219 with an
  application there: 653 classes of eight packages, made of nothing or of
  None, each function that takes nothing called, the inherited ones too.
  What ended the program:
  - 'endInsertRows()' and its five likes of every model with no 'begin...'
    before, or after another one: RuntimeError. A begin that Qt refused, or
    whose numbers do not fit, opens nothing.
  - 'QTextCharFormat().fontFamily()' is '', 'QTextCursor().document()' None,
    'QTextBlock().textDirection()' left to right, a QEventPoint of no device
    has no place on it, a QSvgRenderer with nothing loaded no animation, a
    QQmlIncubationController of no engine None. A QTextInlineObject that
    stands for nothing raises ValueError.
  - None for what 12 classes are made of, as 'QWidgetItem(None)' and
    'QTextList(None)', is a TypeError.
  Not walked: QtCore, QtNetwork, QtSql, QtTest and QtPrintSupport, as their
  functions remove files and open doors; and what takes arguments.
- P219. Found and built 2026-12-22, by hand, on P208 and P215: a program that
  has made no application. Of 163 ordinary calls 55 ended it, as
  'QPixmap(4, 4)', 'QFontMetrics(font).height()', 'QFontDatabase.families()',
  'QAction('a')', 'QMessageBox.information(...)' and a text drawn on a
  QImage: Qt says so in a line of its own and stops, or reads the application
  at the address 0. Every class of seven packages was tried with none. Now
  'Rituals' asks 'AppGuard' for each ritual which application it needs, by a
  table of the names of the class and the function, and C++ which there is:
  RuntimeError names the function and the application, and 0 of the 163 end
  the program. What Qt can do without one, as a QImage or the clipboard,
  goes on. A QCoreApplication does for QML alone.
- P218. Found and built 2026-12-22, by hand, on P215 and as P189 says: a
  node an item gave came back as a plain QSGNode. The ordinary
  'updatePaintNode', 'node = old or QSGSimpleRectNode()' and then
  'node.setRect(...)', failed at the second frame, where the program did not
  keep the node itself; so did 'old.firstChild()', 'node.material()' and a
  'preprocess' of the program. Now:
  - What Qt was handed by its address, a node, a material or a shader, is
    held until C++ tells that it goes ('SceneUgly.disown'), and Qt gives the
    very object back. Taken out by 'removeChildNode' it is the program's.
  - Where 'updatePaintNode' gives another node, or None, the last one goes,
    by Qt's own function: C++ writes 'delete oldNode' there, for which Python
    has no word, and it was drawn for good.
  - Refused, where Qt only asserts and the program ended: a node with two
    parents, itself or one above it as a child, None, 'removeChildNode' of a
    stranger, a node given that has a parent; 'OwnsGeometry' and the like for
    a part of a node Qt made, or for what another node owns.
  - A geometry its node does not own stays Python's, and the node holds it:
    it stayed in memory for ever. 3000 frames with 10 new nodes each do not
    grow.
  Left: a node taken out and named by nothing stays in memory (P65). A node
  that uses a geometry another one owns, once that is gone.
- P217. Found and built 2026-12-22, by hand: what ended a program at the end
  of an object, and beside it. OpenGL tried with a stand-in alone.
  - Qt removing a QOpenGLTimerQuery asked a context without a look: 9 of 11
    states tried ended the program, one never made each time; of a
    QOpenGLTimeMonitor 6 of 11. The Cute++ class of each now has a removal
    of its own (C++20): the queries go in the context they were made in,
    before it goes. The data of a QOpenGLTimerQuery never made in a context
    stays, 350 bytes: Qt deletes a pointer it never set.
  - A QOpenGLTexture and a 'QOpenGLVertexArrayObject.Binder' stay where their
    destructor would ask a context that is gone; the 'with' block of such a
    Binder raises. 'Binder(None)' is refused, and a texture made of a QImage
    knows its context.
  - Refused as well: 'recordSample' past the timers, 'isResultAvailable'
    before a sample, an attachment below 0, and a function the context has
    not, as 'glDispatchCompute' on macOS. New timers begin with no samples.
  - 'QIODevice.open' and 'setOpenMode' are refused of a closed file and of a
    QSslSocket with no socket under it, and 'startServerEncryption' of such a
    one; an int for the memory a device writes to, in 26 functions; and every request of a QRestAccessManager whose
    QNetworkAccessManager is gone.
- P216. Found and built 2026-12-22, by hand: bytes and texts of QtCore.
  - A copy of a QByteArray made by 'fromRawData' or 'setRawData' read freed
    memory (a QVariant, a list, 'left', a QMimeData: each tried). Both copy
    the bytes now, whole or not at all: one copy, in the place of memory kept
    for ever. So does 'QString.setRawData' (a size below 0 is refused), and
    so does 'QResource.uncompressedData' of memory of Python.
  - 'self.tr(text)' in a class of a program looks in the context of the
    class, then in those it is built on, Qt's last ('ProgramTr'), as
    'lupdate' writes them down. 'QObject.tr' and a 'tr' of the program stay.
  - 'QRect + QMarginsF' and '-' give a QRectF; '|', '&' and '^' convert what
    stands on the right, as 'region | rect'. 'QMargins / 0' is refused, and
    'least / -1', which ended the program.
  - One 'char' as a number or a byte: QLatin1Char, 'QChar.fromLatin1',
    'maybeQuote', the 'format' of 'number', 'setNum', 'arg' and
    'QLocale.toString', 'array + 65', 'array += 65'. 'insert' puts in a
    letter of Latin-1 as its one byte.
  - 'QString.erase' takes places, not any QChar; None is null in QCborValue
    and QJsonValue; 'QDomDocument.setContent(None)' is refused;
    'QByteArrayList.join'; the six other markers of 'qttranslation.h'. 2 new
    rituals. 65 on the left of an array stays refused ('sum' begins with 0).
  - A QTranslator a program writes that gives '', None or what
    'super().translate' gave has no translation now, and Qt asks the next
    one: '' was a translation, and every text it did not know came out empty
    ('NoText'). 'QSslPreSharedKeyAuthenticator.identityHint' gives a copy.
  Left: a QVariant of a QByteArrayView reads what the view did, once that is
  gone.
- P215. Found and built 2026-12-22, by hand: what Qt removes while the
  program still names it, which ended the program or gave freed memory.
  - The scene graph of Qt Quick. The destructor of each Cute++ class of a
    node, a geometry, a material and a shader tells Python. A node Qt makes
    for the program ('createImageNode', 'super().updatePaintNode') gets a
    child that tells as it goes, which no program sees. Any other, as a
    'parent', is looked for where it was found before each use ('SceneUgly',
    'SoughtUgly'), or known for one call alone: a node a 'QSGNodeVisitor' is
    handed, the data of 'updatePaintNode', a shader of Qt 'createShader'
    gives back. Each use afterwards raises RuntimeError. While a piece of a
    'memoryview' uses a geometry a program made, Python takes that back from
    its node; the bytes of any other geometry are a copy.
  - A row handed to 'addRows' of QtDataVisualization is looked for as well.
    'array', 'rowAt', 'textureData', 'createTextureData' give no address.
  - A root entity outlives a QAspectEngine of the program. Refused or mended:
    a nine patch with no texture or that of another, images of other sizes, a
    finger down as its handler loses the scene, no application for QWindow,
    QWidget and 6 functions. A 'QList[QImage]' holds its images.
  Not covered: 'matrix' and 'projectionMatrix' of a node are Qt's own by
  address; a program's geometry in use that a node of Qt owns: BufferError.
- P214. Found by P202 and P203 and built 2026-12-22, by hand: a cute object
  of QRhi that went on naming a C++ object Qt had removed.
  - Qt tells of the end of a QRhi by its 'addCleanupCallback': the cute QRhi
    of a window, all it gave and a QSSGRhiContext made for it then raise
    RuntimeError, after the cleanup functions of the program. One of those
    that changes the list Qt walks is refused.
  - What a class of QRhi was handed is the very object it gives back, and a
    removed one is refused where Qt would read it: attachments, targets,
    pipelines, swap chains, bindings, QPlatformTextureList.
  - A texture of a QSGTexture ends with it, and no resource Qt made is the
    program's to remove, to hand over or to register.
  - A number Qt has no name for is refused by all of QRhi and QShader.
  - A batch looks at the bytes, the layers and the levels it writes or reads,
    as it is told and as it is run, and at setters called since 'create()'.
  Open: Qt tells of the end of no resource, so 'swapChain()' of a closed
  window, a texture of a QRhiWidget or a QQuickRhiItem of another size and a
  batch of 'RenderState' are named until the QRhi goes. 'endPass' and the
  draws do not look whether a pass is under way.
- P213. Built 2026-12-22, by hand, on his word of that day ("I accept your
  recommendation for the debug tool"): QSSGDebugDrawSystem, which draws
  lines, boxes and points into a 3D scene of Qt Quick 3D, given by
  'QSSGRenderContextInterface.debugDrawSystem()', and QSSGBounds3, the box
  'drawBounds' takes. 37 rituals ('cute_debug_drawing.cpp', 'cute_bounds.cpp'),
  from two private headers of Qt. Drawn for real on gcheap by Mesa's Vulkan
  for the processor (tmp/keep/cloud/pixels_there.sh, the driver in
  ~/lavapipe there). The other six classes QSSGRenderContextInterface gives
  (P95, P197) stay left out by the same word: with it they have 109
  functions, and what they hand out reaches 176 classes, nearly all of Qt
  Quick 3D's inside (tmp/keep/eldritch/inner_render/: closure.py, reach.py).
  No example and no extension of Qt's own calls one; 3 benchmarks, a manual
  test, 2 tools that make shaders and Qt Quick 3D Physics (the triangles of a
  mesh, by 'QSSGBufferManager::loadMeshData') do.
- P212. Built 2026-12-22, by hand, on his "ad 1: yes": the items of a list, a
  set or a map of Python are converted as C++ converts them, as in
  'action.setShortcuts(['Ctrl+B', 'Ctrl+C'])', 'mime.setUrls(['file:///a'])'
  and 'model.dataChanged.emit(a, a, [Qt.ItemDataRole.DisplayRole])', which
  was refused as well. A QList goes on holding only its own class. A list
  that fits as it is comes first ('__cast_as__'), so 'drawPolyline' of
  QPoints calls the form for whole numbers; '__convert_as__' of
  CuteContainer is asked where nothing takes the call. What a function of a
  program gives back to Qt is converted the same way: a list, a value, and a
  member for an int, as in 'def type(self): return QGraphicsItem.UserType'.
- P211. Built 2026-12-22, by hand: the seven matrices of Qt other than 3 by
  3, QMatrix2x2 to QMatrix4x3 (columns first), made from QMatrix3x3 by a
  script, with their products, their QList, 'QMatrix4x4.toGenericMatrix',
  'QMatrix4x4(matrix)' and the forms of 'setUniformValue' and
  'setUniformValueArray' of QOpenGLShaderProgram. And QtCanvasPainter with a
  QRhi of the program's own: 'QCanvasPainterFactory.create' and
  'sharedInstance', 'QCanvasRhiPaintDriver.beginPaint',
  'QCanvasPainter.addImage' of a QRhiTexture, the two shaders of
  QCanvasCustomBrush and 'QCanvasOffscreenCanvas.texture'; seen to draw, by
  Vulkan on the processor. A fault met: 'QMatrix3x3(other)' copied at the
  first use. What Qt does with no look, and what is done about it:
  - The factory removes its painter, driver and canvases: each holds it, it
    holds its QRhi, and 'destroy' ends them. A QRhi of Qt's own tells it.
  - A driver of no factory, a paint outside of a frame, a thing of another
    QRhi, 'renderPaint' with nothing to draw or what it draws gone, and
    'grabCanvas' in a frame but outside of a paint are refused.
  - An image is ended as its texture or its canvas goes, which is refused
    between 'beginPaint' and 'endPaint'.
  - An int given for memory is an address, as 'constData()' gives one: 0 to
    4095, where no program has memory, ended the program, as in
    'QMatrix4x4(5)', and is refused at the 66 places outside of OpenGL that
    ask '_memoryHolds'. To OpenGL it is a place in its buffer, and passed on.
  Left out: the products that are 4 by 4, which Qt has no name for. Open: a
  canvas or painter of a QCanvasPainterItemRenderer used after its window has
  gone, and a QShader with no variant for the graphics API in use.
- P210. Built 2026-12-22, by hand: classes of a program in QML, on P128 to
  P130. (1) Each enumerating class written in the body of a class built on
  QObject goes into its meta-object, as by 'Q_ENUM', a CuteFlags as by
  'Q_FLAG': 'Item.Two', 'Item.Kind.Two', 'QMetaEnum.fromType(Item.Kind)'.
  Left with Python: one with a member that is no whole number of 64 bits. A
  QWidget class with one draws a style sheet's background only with
  'WA_StyledBackground' now, as one with a signal, and as in C++. (2) 'class
  Dice(QObject, QQmlPropertyValueSource)' and 'class Page(QObject,
  QQmlParserStatus)' are taken again, and QML calls 'setTarget', 'classBegin'
  and 'componentComplete': the two are made behind an object of QML in the
  memory it reserved, and go with it. (3) Attached properties, 'Host.level:
  5', by '@staticmethod def qmlAttachedProperties(object: QObject) ->
  HostAttached', at most 1,024 in a program;
  'qmlAttachedPropertiesObject(Host, item)' reads them. QML keeps the
  address, so one is a child of its object, and no widget or window. (4)
  'qmlRegisterUncreatableMetaObject', for what 'QMetaObject.staticMetaObject'
  gives alone, as QML keeps it. (5) 'QQmlIncubationController.incubateWhile'
  takes a ctypes.c_bool: any int was an address to Qt, and None ended the
  program. Not built: extension types ('qmlRegisterExtendedType'), as QML
  makes objects of a program's classes alone here.
- P209. Found and built 2026-12-22, by hand: faults of P197's code and of
  'ItemChangeData', which is older. What was done:
  - 'updateSpatialNode' giving None for a node Qt has left a Model or a
    Texture reading its removed memory: 'geometryNodeDirty',
    'instanceNodeDirty' or 'textureDataNodeDirty' is sent then.
  - A node kept after the program raised in it is refused, as after a return.
  - An object left the list 'extensions' of a View3D only as an extension
    below the content of a window. Any object does now, also where the View3D
    is the 'sourceItem' of another item or is in no window. A removal costs
    0.8 ms in a window of 9000 objects.
  - One new number of an id was two members for two threads.
  - 'getNodeIdType' said 'Unknown' of nodes that are there: an id that is not
    known raises ValueError.
  - 'ItemChangeData' of QQuick3DObject and QQuickItem read a number as an
    address. It holds the member written last, by the program or, in
    'itemChange', by Qt; reading another raises ValueError ('CuteUnion').
  Not covered: a View3D in no window, with nothing in it that leads to it,
  made by QML alone and never held by the program. This takes the place of
  the "Not covered" of P197.
- P208. Found and built 2026-12-22, by hand: what a program hands a graph
  of three dimensions and Qt 3D. 'addRow', 'insertRow' and 'setRow' of the
  bar and surface proxies of QtDataVisualization, 'resetArray' of its three
  proxies, and in it and QtGraphs 'setTextureData' and the constructor of
  QCustom3DVolume took any int as an address and refused a list: they take
  the rows, the points or the bytes now, copied into a list Qt owns, and no
  int. 'QBarDataRow', 'QSurfaceDataRow' and their arrays are names of
  QtDataVisualization too. Its proxies look at a place first, and 'itemAt'
  gives a copy, as the item goes with its row. A volume whose bytes are
  fewer than its sizes say gives and takes no slice, nor one of an image
  that holds less than Qt copies. An event of the mouse or of touch to a
  handler with no scene, and a QCustom3DLabel where there is no OpenGL,
  ended the program: errors now. New: 'qDefaultSurfaceFormat' of both
  packages, 'setupWindowSurface' of Qt3DExtras, 'Qt3DInput.QKeyEvent(event)'
  of an event of QtGui, and a job a program made waits for another
  ('addDependency'); jobs in a circle, whose frame never ended, are refused.
  Open: 'array', 'rowAt' and 'textureData' still give an address;
  'createTextureData' of images of other sizes ends the program.
  'QAbstractAspect.jobsToExecute' stays out, by his decision of 2026-12-08.
- P207. Found and built 2026-12-22, by hand: OpenGL. (1) A function of OpenGL
  called with no current context, or on an object never made ready, ended the
  program (signal 11), in the classes of all 26 versions, in QOpenGLFunctions
  and in 9 other classes of QtOpenGL. 'GlUgly' ('occult/_gl_ugly.py') stands
  for the objects of these classes and asks C++ before each call (one place;
  0.3 to 1.1 of 6 to 11 microseconds a call), and RuntimeError says what is
  missing. What Qt looks at itself gives False, and a texture is made by what
  sets something of it, as in C++. (2) What a context gives ('functions',
  'extraFunctions', 'QOpenGLVersionFunctionsFactory.get'), a texture, a
  vertex array object and a blitter raise once their context is gone. (3)
  That 'get' gives an object of the class of the version. (4)
  'setUniformValue(b'texture', 0)' sent a float; it takes rows of numbers for
  a matrix as well; an address handed to 'setUniformValueArray' was read as
  matrices, 4 times too far. (5) 'QOpenGLFunctions.glShaderSource' takes a
  list of texts; one text by itself is refused in every class. Tried with a
  stand-in for OpenGL alone. Left, each ends the program: a QOpenGLTimerQuery
  or QOpenGLTimeMonitor removed when its context is not current, a texture
  removed after its context while another is current, and the like of a
  'Binder'. And 'QOpenGLTimeMonitor.recordSample' called more often than
  'sampleCount' reads past its timers.
- P206. Found and built 2026-12-22, by hand: networking, XML, serial devices,
  permissions and positioning, 11 causes. One new ritual, the constructor
  'QPermission(QCalendarPermission)'; every other one was there, unused.
  - One of Qt's six permission classes is a QPermission, and every request of
    QRestAccessManager takes an object and a function: 23 templates of Qt in
    7 functions, on '_sendCalling'. None as the data of 'post' or 'put' ended
    the program.
  - What Qt marks 'Q_WEAK_OVERLOAD' was left out as a template: XML in a
    QByteArray for QDomDocument and QXmlStreamReader, a text for
    'QUuid.createUuidV3' and 'V5'. Broken XML gave a tuple, always true.
  - Ended the program, and refused now: another object as the monitor of
    'QGeoAreaMonitorSource.requestUpdate'; 'readData', 'readLineData',
    'writeData' and 'skipData' of a closed device, and the last two of one
    open for the other way alone ('QIODevice._checkOpen').
  - A list Qt fills is a QList, no address: 'importPkcs12', 'importPlugin',
    'QJSEngine.evaluate' ('CuteMixin._filledOf'). One of Python is refused.
  - A web history is saved and loaded by a QDataStream, a damaged one refused
    ('_findFaultIn'). ParseResult has 'uniqueId'. QHttpHeaderRangeSpec takes
    its numbers, its set a list, and 'QLocalSocket.writeData' bytes.
  Open: a QSslSocket opened by a program's own 'open' has no socket under it.
- P205. Found and built 2026-12-22, by hand: what a class written inside
  another left out as it names a class beside it, outside QtCore: 12 data
  members and 3 constructors of 10 such classes ('QTextOption.Tab(50.0,
  QTextOption.TabType.RightTab)', 'QInputMethodEvent.Attribute', 'type' of
  'QPainterPath.Element', 'PaintContext.selections', ...). Beside it:
  - QSGGeometry read freed memory: Qt keeps a reference to the AttributeSet.
    Each holds a copy now, one for equal sets, as Qt draws those at one go.
  - 'vertexDataAsPoint2D()[1].set(x, y)' and its two sisters: a 'CuteArray'
    of all vertices, not the first. The untyped data and the indexes are
    each a memoryview, no address. 'allocate' ends them, and so does a node
    that removes its geometry for another ('setGeometry').
  - Refused before Qt: counts there is no memory for, a type of index Qt ends
    the program for, attributes past the vertex or past those there are, a
    rectangle written into another form or into fewer than four vertices, an
    attribute Qt's renderer has no format for ('setGeometry').
  - 'drawItems' of QGraphicsView and QGraphicsScene hands an override lists
    of the items and their options, and takes them; an address no more.
  - 'QGraphicsLayoutItem.sizeHint(which)', without the constraint.
  Not covered: a geometry Qt removed with its node, which nobody tells Python
  of; indexes naming a vertex there is not, which Qt hands the graphics card.
- P204. Built 2026-12-22, by hand: the values of QtCore and their operators.
  No new ritual. What a program can do since:
  - '+', '-', '*', '/', '|' and the signs of margins; a rectangle plus and
    minus margins; QTransform with a number; 'shape * transform';
    QMediaTimeRange plus and minus another.
  - At '+', '-', '*', '/', '%', '<', '>', '<=', '>=' what stands beside a
    cute object is made one where C++ makes it by itself, in every class
    ('CuteSpace._createOperatorDoor'); '==' makes nothing.
  - One 'char' is a letter of Latin-1, a number from 0 to 255 or one byte:
    'cutienator.cute.char', in QByteArray, QByteArrayView and QIODevice.
    'number(2.0, 16)' stays base 16; 'number(2.0, 102, 3)' is the letter 'f'.
  - QJsonObject and QCborMap are made of a dict, QJsonArray and QCborArray of
    a list, also where a function takes one; 'object[key] = value'.
  - 'flags' of QProcess.UnixProcessParameters and QStringConverterBase.State,
    'decodingStatus' of QByteArray.FromBase64Result, 'QT_TR_NOOP' and its
    four likes (in Python 'lupdate' finds it and 'QT_TRANSLATE_NOOP' alone),
    QNativeIpcKey.DefaultTypeForOs.
  Faults struck: bytes were a text as the key of a QCborMap;
  QStringDecoder.appendToBuffer wrote past one QChar; QByteArray.erase took a
  text for a place; QJSPrimitiveValue(type, 5) read at the address 5.
- P203. Found by reading P197 again and built 2026-12-22, by hand: 14 faults
  of the extensions of a 3D scene and their helpers.
  - A texture registered in two windows was taken back through the context of
    one that was gone (signal 11). It is noted for each window, and taken
    back as the scene graph of that goes. One of another QRhi, or one Qt made
    (getRenderResult), is refused, as is the id Invalid. Under Qt's threaded
    loop an extension registers in the window of its object alone, and
    deleteLater() of a registered texture on another thread raises.
  - A hidden model, or one in no layer of the camera, ended the program in
    commit: createRenderables refuses it. Qt's own Recurse tells which
    models are drawn (1.1 ms in a scene of 1,000 models).
  - A window its extension names stayed for good: the item holds the
    extension, the object of a QML list what the program writes into it
    (QQmlListReference), and Python's collector takes them all.
  - Refused as well: a Skin as a material, a mode or stage with no name, a
    whole number too large for an int. Four docstrings said what is not so.
  Open: a model with no Node above it in an importScene is refused, as Qt
  does not tell whether it draws it. An item made with the root of a scene as
  its parent, and an object of a class of Python QML makes while no cute
  object holds another, stay.
- P202. Found and mended 2026-12-22, by hand: faults of P197, in what a
  program draws into a 3D scene with. (1) A 'QSSGFrameData.Result' made of
  another, or handed a texture Qt lent, gave the texture after the call; so
  did 'renderPassDescriptor' of the scene's render target. Each ends with the
  call. (2) A pipeline or bindings kept by an extension held the command
  buffer of every frame (2,408 bytes a frame for 20 bindings, now about
  100): QRhiResource and QRhiResourceUpdateBatch are of '__lent_classes__',
  as Qt keeps their address and never removes one it was handed. (3)
  'dummyTexture' refuses layers the flags have not (an array of 0 or 1, a 3D
  texture of 2, a cube of 7), which Qt wrote outside of, and asks for the
  room of every layer and mip level on the Null backend. (4) The C++ object
  of a QSSGRhiContext of the program stays, once asked for a texture or a
  sampler, until its QRhi goes, one of a window too: batches name them. (5)
  'deleteLater' and 'destroy' of a resource Qt lent or a context keeps raise
  RuntimeError, and a frame ends all it gave, whatever ended before. (6) A
  sampler description takes named values alone, and 'sampler' a filter for
  'minFilter' and 'magFilter'. (7) The id of a pass is that of a
  'RenderPass'. Open: 'QRhi.newSampler', 'newTexture' and the setters of
  QRhiSampler take numbers Qt has no name for. 'newTexture' of such a format,
  or of 'TextureArray' with no layers, ends the program when it is used.
- P201. Found and built 2026-12-22, by hand, faults and a gap of QtGui and
  QtWidgets. 'QImage(b'/tmp/a.png')' and 'QImage(5)' ended the program, as
  the bytes, or the number, were read as the addresses of the lines of a
  picture of XPM: bytes are the name of a file now, as a str is, and only a
  list, a tuple and an array of 'ctypes.c_char_p' are lines; QPixmap as well.
  'QFormLayout.getItemPosition' and its two likes took an int as the address
  of the role, and any int ended the program: they give the row and the role
  now, and (-1, None) for what the layout does not have, where Qt gives the
  first empty place. 'font.setFeature("liga", 1)', as Qt's documentation
  writes it, was refused: a QFont.Tag is made of its four letters.
  'QApplication([])' hands Qt the name of the program: Qt WebEngine ended a
  program that handed on none.
- P200. Found and built 2026-12-22, by hand: 'scene.items()', 'itemAt',
  'childItems' and their like gave a bare QGraphicsItem for an item the
  program held no more, so 'scene.items()[0].rect()' raised AttributeError.
  An item comes back as the class it is of, by Qt's 'toGraphicsObject' and
  'type' ('QGraphicsItem._cuteAnew').
- P199. Found 2026-12-22: 'class Worker(QObject, QRunnable)', a class of a
  program built on two classes of Qt of which neither is built on the other,
  has one C++ object, that of the first. A function of the second ran on its
  address: 'QThreadPool.start(worker)' did nothing, and with the bases the
  other way round the program ended. Such a class statement raises TypeError
  now ('MetaCute._checkHalves'), but for the nine classes that need no C++
  object of their own (QDBusContext, the interceptors of gRPC). OPEN: PySide6
  makes a C++ object for each base, and hands out the one a function belongs
  to; cutienator could, by a second object that hands on to the first.
  Built 2026-12-23 as P222, and struck.
- P198. Found and built 2026-12-22, by hand: calls C++ takes, as Qt declares
  a constructor without 'explicit', and cutienator refused, the first of them
  'action.setShortcut(Qt.Key.Key_F5)' and 'setShortcut(Qt.CTRL | Qt.Key_Q)'.
  Found by comparing every function and every form of PySide6's type files
  with the signatures here (tmp/keep/pyside_parity/: parity.py, 53 packages,
  30 seconds on gcheap), and every such constructor of Qt's headers with
  '__implicit_from__' (implicit.py, missing_silent.py). 18 class files name
  what was missing: a key as a QKeySequence, a QRect as a QPolygon, a QRectF
  and a QPolygon as a QPolygonF, 6 classes of QRhi and QShader, a list as a
  QGeoPath, QGeoPolygon and QGeoRectangle, and 6 more. In the core
  ('CuteSpace._isImplicitSource', '_fitImplicit'): a class written inside
  another is found by its name; bytes are a QByteArray; bytes and a
  QByteArray are a text, also where another argument of the same call is
  made into something. Of 1,553 rows the comparison left, agents sorted all,
  each cause tried on gcheap: 77 causes of a gap or a fault, the rest false
  alarms or another spelling. P199 to P211 are those causes.
- P197. Built 2026-12-22, by hand: a program draws into a 3D scene of Qt
  Quick 3D (P95's family of 'updateSpatialNode'). 14 classes and 4
  enumerating classes of QtQuick3DRuntimeRender, 4 of QtQuick3DUtils,
  QQuick3DExtensionHelpers, and 'updateSpatialNode' of 6 classes of
  QtQuick3D, whose ritual files had it already. The headers are those of
  Qt's folder 'ssg'. A class built on QSSGRenderExtension draws; one built on
  QQuick3DRenderExtension gives it to Qt. Five classes of QtQuick3D can be
  declared in QML as classes of Python now. What Qt does with no look, and
  what is done about it:
  - Qt owns an extension it was given and tells nobody of its end: the C++
    side tells Python, which holds the object of the program until then. One
    given twice, or given back after it was replaced, is refused.
  - The frame data and all it gives end with the call they are lent for.
  - An id is the address of an object of the scene. It is looked for among
    the nodes of the layer and the objects of the program first.
  - A layer keeps the first camera of a slot for ever, takes no other, and
    reads it after its removal: each camera is given a slot of its own.
  - A layer calls 'resetForFrame' of an extension Qt has removed, by its
    address: its memory is not given back, an object that does nothing
    stands there.
  - A View3D keeps the addresses of its list 'extensions' and is not told
    when one goes: an object Python made leaves the list as it goes.
  - The texture an extension registers is read by its address: it is taken
    back as the program removes it.
  Not covered: a View3D that is in no window, and lists an extension whose
  place is in another scene, keeps its address. Left out: 'renderer',
  'bufferManager', 'shaderCache', 'shaderLibraryManager',
  'customMaterialSystem', 'shaderProgramGenerator' and 'debugDrawSystem' of
  QSSGRenderContextInterface, which hand out 7 classes of the inside of Qt
  Quick 3D (headers in 'private'), whose functions name some hundred more.
- P196. Found and built 2026-12-22, by hand: 'QSqlRelationalDelegate' was not
  there, a class Qt writes whole in its header ('qsqlrelationaldelegate.h').
  Built on the cute QStyledItemDelegate, with no ritual. Found by comparing
  the names of PySide6 6.12 with cutienator's (tmp/keep/pyside_names/): of
  1,508 names in 51 packages, 134 are not here under PySide6's name; most are
  PySide6's own words for what is here ('QIntList' is 'QList[int]'). QtTest,
  HTTP, Bluetooth, NFC, QtPdf and Qt WebEngine were not compared.
- P195. Found and built 2026-12-22, by hand: 'state.addTransition(
  button.clicked, target)' and 'QSignalTransition(button.clicked, state)',
  Qt's templates of a pointer to a signal, which PySide6 takes so.
- P194. Found and built 2026-12-22, by hand: 'with QPainter(self) as p:'. Of
  9 classes of PySide6 made for a 'with' block, QReadLocker, QWriteLocker,
  QSignalBlocker, QPainterStateGuard, QOpenGLVertexArrayObject.Binder,
  QPainter and QStylePainter had none here, and QMutexLocker, a class
  template of a few lines in Qt's header, was not there. The end of the block
  removes the C++ object at once ('Ugly.removeNow'); a painter ends.
  QMutexLocker is written in Python on 'lock' and 'unlock' of the mutex, for
  a QMutex and a QRecursiveMutex. The 9th, 'QOverrideCursorGuard', no header
  of Qt has.
- P193. Found and built 2026-12-22, by hand: events nobody removed. 'clone'
  of the 45 event classes gave an object that belonged to nobody (92 bytes a
  QKeyEvent, measured over 60,000), and an event handed to 'event',
  'eventFilter' and their like was Python's no more, though Qt only borrows
  it (240 bytes). A clone is Python's own now, and QEvent is one of
  '__lent_classes__': 0 bytes each. What Qt does delete, the event of a
  'QStateMachine.WrappedEvent', is a copy ('PostedEvents.hand'); a copy of a
  WrappedEvent holds a copy of its own, where Qt's has two delete one event.
- P192. Found 2026-12-21 by the test of every class, built 2026-12-22, by
  hand. (1) A QMetaObject made by 'QMetaObject()' holds no class, and Qt reads
  it without a look: 16 of 20 functions tried ended the program, not
  'newInstance' alone. Every use of one raises ValueError. (2)
  'endPropertyUpdateGroup()' with no group begun in that thread raises
  RuntimeError. (3) Found on the way: 'QScopedPropertyUpdateGroup()' did
  nothing, as its C++ object was made at the first use and it has no function
  to use; it is made at once now, works as a 'with' block, and let go of in
  another thread, which ended the program (1 of 1, signal 11), says so and
  leaves the group open.
- P191. Found 2026-12-21, built 2026-12-22, by hand, in the core. An event of
  a class of Qt too small for its type: 'QCoreApplication.sendEvent(line,
  QEvent(QEvent.Type.KeyPress))' on a QLineEdit ended the program (1 of 1,
  signal 11), as Qt casts an event of that type to a QKeyEvent.
  'EventClasses.refuse' looks at an event of the program the first time any
  function hands it to Qt ('_addressOf' and its like), and raises ValueError
  saying what to make. A plain 'Close', 'Show', 'Hide', 'IconDrag' and
  'DragLeave' pass, as their classes hold nothing more than a QEvent; so do a
  QSinglePointEvent as 'Enter' and a QDragMoveEvent as 'DragEnter'. Refused
  as well: the types Qt has private classes for ('MetaCall', 'UpdateLater',
  'FutureCallOut', 'ZeroTimerEvent', and 'DeferredDelete' where it is posted;
  sent, it deletes the object, as before), an event made with a tag by which
  Qt reads it as one of a mouse, a type written into 't', and a
  'GraphicsSceneLeave' that names no viewport. What Qt makes passes, also
  through a 'notify' of the program. With it 'EventClasses.CLASSES' has
  'GraphicsSceneLeave', 'StateMachineSignal' and 'StateMachineWrapped': the
  'eventTest' and 'onTransition' of a program's transition are handed a
  'QStateMachine.SignalEvent', with 'sender()' and 'arguments()', where they
  got a plain QEvent.
- P190. Found and built 2026-12-21, by hand, in the core. An event a
  program posts: 'postEvent(receiver, Own(7))' arrived as a plain QEvent
  without the 7, where the program held the event nowhere; one it held read
  freed memory once Qt had deleted it; posted twice it was deleted twice;
  and None ended the program (1 of 1, signal 11). Now Qt is handed a copy
  made by Qt's copy constructor ('cute/_posted_events.py', PostedEvents, and
  the ritual files 'cute_posted_events', 'cute_posted_gui_events',
  'cute_posted_widget_events'), the event stays the program's, and a
  function of the program is given that very object where Qt hands it the
  copy. The copy tells of its end in C++ alone, never by calling Python: Qt
  deletes events with its lock closed. 'QStateMachine.postEvent' and
  'postDelayedEvent' the same. An event Qt copies none of (the graphics
  scene) is handed over itself and its use ends; one of a class of the
  program built on those is refused. Left: an event posted to a machine that
  is not running, which Qt neither takes nor deletes, stays in memory.
- P188. Found and built 2026-12-20, by hand, in the core, with P65. A
  container Python removes, as a QTreeWidgetItem or a QStandardItem a program
  made, took with it what it was handed, and a child the program still named
  stood for freed memory: 'parent.addChild(child); del parent; child.text(0)'
  ended the program 3 of 3 times, and so did 'appendRow' of one
  QStandardItem. Now an object that is no QObject, handed over by its address
  to a function of another object ('Ugly.handOver', 'Ugly.takeLoose'), holds
  the cute side of that object from its own until it goes
  ('Ugly._holdHanded', '__handed_to__'): the container stays while the
  program names a child. Taken back, as by 'takeChild', the hold stays:
  memory alone. Left: a child handed in a list ('appendRow([child])',
  'addChildren'), which is handed over as the list is made, before the call.
- P189. Found 2026-12-20 with P65, older: the Log of 2026-12-13 noted it, in
  no row. An object of a class of a program that writes functions Qt calls,
  as a QGraphicsRectItem with its own 'boundingRect' or a QUndoCommand with
  its own 'undo', handed to Qt and named by nothing of the program, loses its
  cute object: Qt's next call of what the program wrote raises RuntimeError
  ("Qt called ... that Python has let go of"), no crash. The road: the Cute++
  class tells Python as Qt removes the object (a destructor calling Python),
  so its cute side can be held until then; that is a change of
  RitualGenerator's CuteClassExpert in every ritual file of such a class,
  over 100: his word.
  HIS WORD 2026-12-20, about 02:30: "We will eventually implement a lot of
  stuff on the Python side manually such as keeping a reference to stuff that
  need it." So no RitualGenerator change: later, by hand, on the Python side,
  a reference kept where Qt needs the object.
  Seen 2026-12-23: 4 of the 231 example programs of PySide6 stop by it
  (collidingmice, dragdroprobot, elasticnodes, spreadsheet), and so does
  'stack.push(Command())'. Since P223 each of these classes tells of its end,
  so holding its cute object until then is no change of a ritual file.
- P187. Found 2026-12-19, struck 2026-12-19, by hand. A model with no parent
  that a view uses, as
  'view.setModel(model)', is kept by Ugly for the view's use
  ('Ugly.keepFor'), until the view goes or another takes its place: where the
  model names the view's window ('model.owner = window'), the window stays in
  memory for good, as a child did before P117. The road: held by the cute
  object of the view, the user, as a child by its parent's (P117), where that
  lives as long as the view.
  Built by hand 2026-12-19, in the core, and struck. A table of today's
  answers first ('tmp/keep/eldritch/used/cases.py', each case in a program of
  its own under a cap of 3 GB): of 12 ways a window is held through something
  with no parent that a child of it uses, 12 kept it for good (a model of a
  view naming the window, one of Python, a lambda on a signal of the model,
  two views sharing the model, the model of a combo box, of the view Qt makes
  for a combo box, of a completer, a completer of a line edit, the source of
  a proxy, a proxy with no parent between, an event filter on the window and
  one on a button of it); and a model two windows share, naming the first,
  kept the first for good after both were let go. Now the cute object of each
  QObject using one with no parent holds it ('Ugly._findUsers',
  '_holdByUsers', '_unuse'), where that lives as long as its QObject: one the
  program made, one kept, or the cute object of one Qt made, made and kept
  for it; the holding of P117 is shared ('_holdSide', '_dropSide'), and a
  user whose cute object goes keeps what it held where it is held then
  ('_holderGone'): by the other users, else by Ugly until the use ends. A
  lambda on a signal of one held so is held by its cute object
  ('Signal._holdOnSender', 'Ugly.isHeldBySides', which replaces
  'isHeldByParent'). '_endKeeping' hands the lambdas back to Signal while it
  still holds the cute object: else one whose last holder it let go of went
  in between, and a lambda on its 'destroyed' with it (the table showed it).
  After: 12 of the 12 go; the first of the two windows goes once the second
  is let go; the 7 checks of what still has to work (a model nothing names
  goes with its window, a model put in the place of another goes, the view
  gone first, a model of Python let go of answers its view, also a view with
  no parent, a filter let go of sees events, one removed goes) and the 12
  checks of P117 answer as before; lambdas on 'destroyed' of a model and a
  child in such a circle run. Cost: 3 more calls into Qt for each 'setModel'
  and its like (2 asks whether a user is gone, 1 for a parent), 10 to 35
  microseconds: 132 to 149 before, 157 to 165 now, the best of five rounds of
  1000, in three runs.
- P186. Found 2026-12-18, struck 2026-12-19, by hand, older: 83 functions of
  15 class files take
  memory as an object of a type Qt knows by a QMetaType, or as a container,
  an iterator or a gadget of C++: QMetaType 'create', 'construct', 'destroy',
  'destruct', 'convert', 'view', 'compare', 'equals', 'save', 'load' and
  'debugStream'; QVariant's forms of a QMetaType and memory, 'convert',
  'view' and 'create'; QJSPrimitiveValue's; QMetaSequence, QMetaAssociation,
  QMetaContainer, their iterables and their classes of
  QtMetaContainerPrivate; QMetaProperty 'readOnGadget', 'writeOnGadget',
  'resetOnGadget'; QMetaMethod 'invokeOnGadget'; QGenericArgument and
  QGenericReturnArgument; QDBusMetaType 'marshall' and 'demarshall'. Qt reads
  'sizeOf()' bytes there, or the object's own members, which for most types
  are addresses: memory of Python is such an object only where it was copied
  from one. Found while P180 looked through the functions taking memory; none
  tried.
  Cured by hand 2026-12-19, and struck, on his word of that day: "Yes, please
  build P186. I like the idea of trusting only addresses from Qt". A table of
  uses on the code before, each in a program of its own under a cap of 3 GB
  ('tmp/keep/eldritch/meta_memory/cases.py'): of 24, 10 ended the program (a
  QString made, copied, converted into or removed from memory of Python, as
  'QMetaType(QString).create(WRONG)', 'QVariant(QMetaType, WRONG)',
  'QJSPrimitiveValue', 'destroy' of a bytearray, which Qt freed; a value
  added to memory of Python as a QList, a key looked for in it as a QMap; a
  property read on memory of Python as a QGeoCoordinate), 9 read or wrote
  past the memory (a 'qlonglong' of one byte made, compared, saved, loaded,
  read as a gadget; a QString constructed or converted into three bytes; a
  size read of three bytes as a QList), one gave a wrong answer, and 4 right
  uses answered right. Now 'QMetaType._cuteHeld' looks at memory handed as an
  object of a type: for a type Qt copies, moves and removes by code of its
  own (its flags say NeedsDestruction, NeedsCopyConstruction or
  NeedsMoveConstruction: QString, QList, a gadget as QGeoCoordinate), and for
  a type Qt does not know, memory of Python is refused with TypeError and
  only an address, an int, is taken; for a type of plain values (numbers,
  QPoint, a pointer as 'QObject*') the memory holds 'sizeOf()' bytes, else
  ValueError; None where Qt reads without a look is refused.
  'QMetaType._cuteMadeByQt' takes only an address for a container, an
  iterator, and an object 'destroy' removes. 83 functions of 15 class files
  look before Qt is called: QMetaType (21), QVariant (6), QJSPrimitiveValue
  (for the bool, int, double and QString it reads), QDBusMetaType (2),
  QGenericArgument and QGenericReturnArgument (by the type they name),
  QMetaProperty's three '...OnGadget' and QMetaMethod's 'invokeOnGadget' (by
  the type of the class), QMetaContainer (16), QMetaSequence (14),
  QMetaAssociation (12), QSequentialIterable, QAssociativeIterable and the
  two of QtMetaContainerPrivate. Found beside, and cured with it: an index
  far past a list ('valueAtIndex', 'setValueAtIndex') and a value removed
  from an empty list ('removeValueAtEnd') each ended the program in the one
  run tried: IndexError now ('_cuteIndexIn', '_cuteNotEmpty' of
  QMetaSequence). After: of the 31 cases none ends the program, 26 raise
  TypeError, ValueError or IndexError, 5 right uses answer as before. Left as
  it was: what an address given as an int holds, and the steps of an iterator
  of Qt, are the program's word, as in C++. One thing that worked is refused
  now: a QString constructed into a bytearray by 'construct'; 'create()'
  gives one at an address. PySide6 takes an int alone in all of these.
- P185. Found and struck 2026-12-18, by hand, older: functions that ran for
  long, or without end, on a number far out. His word of 2026-12-18, about
  06:14: a program must not freeze or crash on a wrong value, it is to say
  ValueError or TypeError at once; so a long run is a fault too. The three
  long runs P181 and P183 had left as Qt's own were tried again, each in a
  program of its own with a limit of 20 seconds. 'QTableView.setSpan' of a
  span past the cells of the model: Qt keeps a span as given and goes through
  each row and column of it at every drawing ('drawAndClipSpans'), past the
  model too; for a span to the largest int the row after the last overflows
  and the loop never ends. A span of 2 ** 31 - 1 rows and columns, and one of
  2 ** 31 - 1 rows from row 1, of a table view of 2 by 2, and one of 2 ** 31
  - 1 rows of a QTableWidget of 3 by 3, ran past the limit when drawn; one at
  row and column 2 ** 31 - 1 overflowed Qt's last row and kept no span. A
  span set before the rows is moved past them by Qt as they come (a
  QTableWidget of no rows, a span of 2 by 2 at row 0, then three rows: the
  span stood at row 3). 'QTextCursor.movePosition(NoMove, mode, 2 ** 31 - 1)'
  ran past the limit: Qt takes each step at a time, and every 'NoMove'
  answers that it moved. Found by reading Qt's source and then tried:
  'NoMove' in a hidden block with visual navigation never ended, not even
  once, as Qt looks for a visible block by moving 'NoMove' again. Other moves
  2 ** 31 - 1 times stop where the text does (NextCharacter, Down, NextWord,
  NextCell: as before, in 0.04 s). 'QFormLayout.setWidget' at a row far past
  the last: Qt makes each empty row at the same place and moves every one it
  made before, so that the time grows with the square of their count: 10000
  rows in 0.03 s, 40000 in 0.42 s, 80000 in 1.8 s, 160000 in 7.4 s;
  'setLayout' and 'setItem' make their rows the same way. Now: a span past
  the rows or columns of the model, or set before the model, IndexError (a
  span of one cell takes one away and one below 1 is passed over, as in Qt);
  'NoMove' more than once is cut to once, and in a hidden block with visual
  navigation it is made with visual navigation off for the call; the empty
  rows of a form are made a block of 1024 at a time, by a widget of None at
  the last row of each block, which in Qt makes the rows and sets nothing:
  160000 rows in 0.03 s. After: none of the 30 cases runs long, the longest
  taking 2.2 s (a model of 3000 rows made in Python), and every other answer
  is as before. Not looked for: long runs at numbers between those the tables
  of P181 to P184 tried (0, -1, the size, one past it, the largest int, 2 **
  40 and their like below 0, with a limit of 5 seconds); the form layout's
  was found by timing rows of 10000 and more.
- P184. Found and struck 2026-12-18, by hand, older: functions of the
  packages beside QtCore, QtGui and QtWidgets that take a number Qt reads as
  a place, a count or a base without a look, the table of P181 run on the
  1404 such functions, those of the 47 packages his PC has first: 822. Of
  them 336 are 'tr', whose number picks a plural and is no place (tried with
  0, -1 and the largest int and its like below on classes of six packages:
  Qt's text, as written). Of the other 486, 450 tried, the other 36 being
  classes that reach outside the program (a reply of the network, Bluetooth,
  speech, printers, sound, a bus of D-Bus), those of Qt WebEngine, and those
  of QtPdf; 356 reached. Of 3336 calls, 68 functions ended the program, 172
  times by a crash, 11 by an abort and 14 times by running past 5 seconds.
  The narrowing of P181 had kept a number only by a name of its list:
  'rowIndex', 'columnIndex', 'gridLine', 'indexFrom', 'base' and more it left
  out: 241 functions more, and of 1344 calls 23 of them ended the program.
  P181 had not tried a base either: of the 40 readers of a whole number of
  QtCore ('QString.toUInt' and its like on QByteArray, QByteArrayView,
  QLatin1String and QStringView), the 20 unsigned ended the program with a
  base of -1, and 'QString("11").toInt(37)' with 37;
  'QTextStream.setIntegerBase(1)' ended it at the next number written. The
  same names left out in QtCore, QtGui and QtWidgets, 102 functions, 690
  calls: 'QLineEdit.cursorForward(mark, 2 ** 31 - 1)' and 'cursorBackward'
  ran past 5 seconds, Qt taking each step at a time past the end of the text;
  the steps are cut to one past the text now, where each beyond it lands as
  the last did. The 35 signals of QtWidgets that take a place, emitted with
  far numbers 276 times, ended nothing. Drawing the chart after 553 calls of
  QtCharts (setters of counts and selections, mappers and signals, with far
  numbers) found nothing more. Reading Qt's source found writes before a list
  that end nothing at once: 'QBarSet.insert(-1, value)' of QtCharts,
  'QXYSeries.replace(-1, point)', 'QBoxSet.setValue(-1, value)',
  'setVertexData(-1, data)' of a QQuick3DGeometry and its two like, the
  instances of a QQuick3DInstancing read below 0; and 'QSqlQuery.seek(2 ** 31
  - 1)' answered True for a row that is not there. Now: a place there is none
  at, read, written or put at, IndexError (the series, sets, axes and mappers
  of QtCharts and QtGraphs, the rows and items of the data proxies of three
  dimensions, the headers of QHttpHeaders, the attributes of QXmlAttributes
  and of a QQuick3DGeometry, the holes of a QGeoPolygon, the records of a
  QNdefFilter, 'QDesignerWidgetDataBaseInterface.item', the fields of a
  QSqlRecord, the bound values of QtSql below 0, a step of an iterator of a
  QDomNodeList further than the list is long, which Qt took one step at a
  time); a row of the largest int in QtSql, OverflowError; a place grown to
  past room, MemoryError; a data proxy of QtGraphs in no series, ValueError
  ('QBarDataProxy().addRow(row)' ended the program: Qt keeps the data in the
  series and reads it through an empty pointer); a RenderState Python made,
  which stands for no frame, ValueError; 'QSslSocket.skipData' of a socket
  never opened, ValueError; a base other than 0 and 2 to 36, ValueError;
  'removeRows' and 'removeColumns' of the models of QtSql, False for a part
  past the end ('QSqlQueryModel.removeColumns' answered True there: Qt looks
  only at the first column, tells the views of columns that are not there and
  shifts its offsets by the whole count); counts Qt cuts itself, cut the same
  way in Python without Qt's overflow ('QBarSet.remove' of QtCharts, the
  steps of the cursor of a QLineEdit). After: none of these functions ends
  the program, and the tables found none in their calls. Not tried: QtPdf and
  QtPdfWidgets (Chromium's start reserves more address space than the cap of
  3 GB allows, and auto mode refused a larger cap; Qt's source of them is not
  on his PC), Qt WebEngine, the 582 functions of the packages his PC has not
  (Qt3D, QtDataVisualization, QtWaylandCompositor, QtRemoteObjects, QtSensors
  and the like: only on gcheap, on his word). Not reached: the functions a
  program writes itself (the interfaces of QtDesigner, the instancing of
  QtQuick3D, a QQuickRhiItem), and classes of QtVirtualKeyboard, which only
  its plugin makes. 'readData' and its like, taking memory and a length, go
  with P180.
- P183. Found and struck 2026-12-18, by hand, older: functions of QtWidgets
  that take a number Qt reads as a place or a count without a look, the table
  of P181 run on the 586 of them: 576 tried, the other 10 being 4 classes
  that reach the system's dialogs or tray and 6 drawing functions of no
  class; 426 reached. Of 5394 calls, 52 functions ended the program, 111
  times by a crash and 3 times by running past 5 seconds. One more step after
  a far number (the widget laid out and drawn, the scene asked for its items)
  found 5 more: two forms of 'addWidget', 'addLayout' and 'addItem' of a
  QGridLayout at the largest row or column, when the widget was drawn, and
  'QGraphicsScene.setBspTreeDepth(30)', when the scene next looked for an
  item. Reading Qt's source found rows and columns below 0 written before
  Qt's list without ending anything at once: 'setRowStretch(-1, s)' and its
  three like, and 'addItem', 'addLayout' and 'addWidget' with spans of a
  QGridLayout. Places read without a look: 'QFormLayout.isRowVisible' and
  'setRowVisible', the stretch and the least height or width of a row or
  column of a QGridLayout, 'QSplitter.moveSplitter',
  'QTabBar.minimumTabSizeHint': IndexError now. Rows and columns below 0,
  there and in the 14 setters of a row or column of a QGraphicsGridLayout,
  'QGraphicsLinearLayout.setItemSpacing' and 'QHeaderView.initializeSections'
  from below 0: IndexError. A place Qt grows its lists to, counting one more
  in an int: the largest int overflowed it in all of these and in the 14
  setters of a column of a QTreeWidgetItem ('setText(2 ** 31 - 1, text)'):
  OverflowError, and MemoryError where the system has no room. Cells counted
  in an int: 'QTableWidget(2 ** 31 - 1, 2)', 'setRowCount' and
  'setColumnCount': OverflowError, 'QTableWidget(-1, 2)': ValueError; the
  grid of rows by columns of a QGraphicsGridLayout, whose 'rowCount' and
  'columnCount' count the rows and columns up to the last holding an item: a
  grid grown to 46341 columns and then rows ended the program, and the most
  it grew to is kept beside them now, OverflowError. 'QFormLayout.setWidget'
  far past the last row ran for long, Qt making the rows one at a time (40000
  rows in 0.44 s, each more slowly): OverflowError where the cells pass an
  int, MemoryError without room, the rows between made as asked.
  'QTreeWidget.setColumnCount' looks for room first.
  'QHeaderView.initializeSections(0, 0)' of a header of two sections left it
  fewer than its model, and Qt read the others: ValueError. 'setBspTreeDepth'
  above 29 overflowed Qt's count of the parts of the tree: OverflowError.
  After: none of the 57 ends the program; the table found none in its 5394
  calls. Not cured then, as Qt's own long run: 'QTableView.setSpan' of a
  span far past the model ran past 100 seconds when the table was drawn
  (cured in P185, as was the long run of 'QFormLayout.setWidget'). 1404 such
  functions of the other packages were not tried then; those of the
  packages his PC has are P184.
- P181. Found and struck 2026-12-18, by hand, older: functions of QtCore and
  QtGui that take a number Qt reads as a place or a count without a look. A
  table tried each function of the 1027 whose number is named as a place or a
  count (as 'i', 'index', 'row', 'count', 'size', 'width') and has no look in
  Python: 941 of them, the other 86 being of classes that open files,
  processes, threads, the clipboard or the screen; 621 of the 941 were
  reached. Each number was given as 0, -1, the size, one past it, the largest
  int (2 ** 40 for a 'qsizetype') and as far below, each in a program of its
  own under a cap of 3 GB of memory: of 11586 calls, 100 functions ended the
  program. Four kinds. A count Qt asks for room for ('resize', 'reserve',
  'fill', 'insert' far past the end, 'repeated', 'leftJustified', the field
  width of 'arg', the precision of 'number', 'QIODevice.read(maxlen)',
  'QBitArray(n)') ended it with an abort where the system had not so much:
  the system is asked first now, for as much as Qt may ask for, and
  MemoryError raised. A precision near the largest int ended it on a machine
  with room, as Qt counts its digits in an int and the library it writes with
  stops where that overflows: OverflowError. A base of 0 or 1 in
  'QString.number', 'setNum' and those of QByteArray divided by 0: refused
  now with ValueError, as one above 36, which read past Qt's digits. Places
  read without a look: 'QImage.color(i)' (any place of a picture with no
  table of colors), 'row' and 'column' of a QMatrix4x4 and '(row, column)',
  'elementAt' and 'setElementPositionAt' of a QPainterPath (which wrote
  outside it): they raise IndexError; 'QVersionNumber.segmentAt' below 0
  gives 0, as Qt for one past the last; 'QLatin1StringMatcher.indexIn' far
  below 0 starts from the first letter, as 'QString::indexOf'; a proxy sorts
  by no column below -1. The rows and columns of a model and the cells of a
  text table, which Qt counts in an int: 'removeRows(2 ** 31 - 1, 1)'
  overflowed Qt's own look and passed it, 'insertRows(0, 2 ** 31 - 1)',
  'setItem(2 ** 31 - 1, 0)', 'QStandardItemModel(-1, 2)' and 'splitCell' with
  -1 ended the program; the look is done in Python now (Qt's own False), more
  cells than an int holds raise OverflowError, rows below 0 ValueError.
  'removeColumns(1, 5)' of a table of 2 columns read before its first:
  IndexError. 'resize(1, 0)' of a text table removed it and went on to its
  rows: it removes the table and does no more. 'setNumColumns' of a QTextLine
  after its layout ended read what was gone: RuntimeError, as 'setLineWidth'
  warns in Qt. After: of the 100, 10 end the program still: 6 take memory
  with a length (P180), 2 are QList's helpers '_erase' and '_read' no program
  calls, 1 is Qt's own (a drop of foreign data: 'dropMimeData' and
  'decodeData' read a count from it and ask for room for that many; a program
  of C++ ends the same way, 3 of 3 times), and 1 is a long loop as asked
  ('movePosition' 2 ** 31 - 1 times, cured in P185). 1990 such functions of
  the other packages were not tried then; those of QtWidgets are P183.
- P182. Found and struck 2026-12-18, by hand, older: a QLatin1StringMatcher
  keeps the address of the letters of its pattern alone, and read them after
  Python had let go of them: 'QLatin1StringMatcher(QLatin1String(text))'
  found nothing where the text was, 3 of 3 ways (made with it, given it by
  'setPattern', a copy of one), and so did a matcher made of what 'pattern()'
  gives once the first was gone, and a copy of a QByteArrayMatcher made of a
  view. Each holds what it reads now.
- P180. Found and struck 2026-12-18, by hand, older: a function taking
  memory and a length,
  'QCborValue.fromCbor(data, len)', hands Qt the start of the memory and the
  length as given: with 3 bytes and a length of 4000, Qt read 4000 bytes,
  past what the program handed it, and gave an answer. The length is not
  compared with the size of the memory. The table of P181 found 6 more that
  end the program: 'QString.fromUtf16', 'fromUcs4' and 'fromWCharArray', two
  forms of 'QByteArray.replace' and 'QRegion.setRects'. By a rough
  count of the class files (memory taken with a number whose name speaks of a
  length, a size or a count), 2222 functions take memory that way: 2071
  functions of OpenGL in QtOpenGL, 114 in QtGui, 23 in QtCore and 14 in six
  other packages; each is to be looked through.
  Cured by hand 2026-12-18 outside OpenGL. Looked through anew: every
  function taking memory ('_memoryOf', 7351 functions) and every function
  whose declaration of Qt pairs a pointer to data with a count (154 outside
  OpenGL, of which 111 forms take the count from the program; most texts with
  a length were taken as bytes, whose length Python passes on itself). A
  table of 95 cases, each in a program of its own under a cap of 3 GB, handed
  over memory shorter than the count or than what Qt reads there by its own
  rules, None, and counts below 0: 34 ended the program (28 by a crash, 5 by
  a bus error, 1 by an abort), and 21 more answered where Qt was told to read
  or write past the memory (a QUuid and a QHostAddress of 3 bytes, a
  QMatrix4x4 of 2 numbers, the tabs of a QFontMetrics with no 0 at their end,
  a sample of a QAudioFormat, 'fromCbor' and 'fromUtf16' with -1 and no zero,
  'getChar' and 'isBlockedByModalPanel' writing into memory too small, a
  QCborStreamReader keeping a length past its bytes, and their like); 29
  refused already. Now 88 checks in 44 class files of 11 packages, with three
  helpers of CuteMixin: '_memoryHolds' (memory holding less than Qt reads or
  writes there, and None where Qt reads or writes: ValueError; an address
  given as an int is the program's word, as in C++), '_zeroWithin' (memory Qt
  reads up to a zero, which holds none), '_oneThere' (a count above 1 where
  one object a program made is handed over, as
  'QPaintEngine.drawRects(QRect(), 5)'); QImage '_cuteBytesFit' (the lines of
  a picture over memory, as Qt counts them) and '_cuteXpmFits' (a list of XPM
  shorter than its first line says, which Qt read past), QCustom3DVolume
  '_cuteSliceFits' (a slice shorter than the texture across the axis, and a
  volume with no texture data, whose size Qt read through an empty pointer).
  The devices write into memory of at least the count ('read', 'readLine',
  'peek', each 'readData' and 'readLineData', 'readRawData', 'readDatagram').
  Found beside, by the new test: 'QHostAddress(None)' and 'setAddress(None)'
  reach the form of a 'sockaddr', which Qt reads without a look, and ended
  the program: ValueError (of the 92 forms taking the address of a struct no
  cute class stands for, these 2 are reached by None alone; the others take
  an int too). Found by reading the body: 'QRawFont.glyphIndexesForChars'
  told Qt there was room for no index, so Qt always answered False; it tells
  Qt now that 'numChars' fit, as the memory holds. After: of the 95 cases
  none ends the program, 86 are refused with ValueError (the others are right
  uses, or Qt's own answer, as a null picture over None), and 35 right
  uses beside them answer (a picture of 4 by 3 over 48 bytes, a matrix of 16
  numbers, a seed of 3 numbers, a slice of a volume along each axis...).
  Left: OpenGL, 7095 functions taking memory in 28 classes of its functions
  (583 functions of OpenGL, each in every version that has it) and 28 of
  QOpenGLBuffer, QOpenGLShaderProgram and QOpenGLTexture; each needs the size
  its function of OpenGL reads or writes, by its count, its 'pname' or its
  picture. The values of a QMetaType in memory are P186.
  Cured by hand 2026-12-18 in OpenGL, and struck. What each of the 583
  functions of OpenGL taking memory reads or writes there was written down by
  a rule ('tmp/keep/eldritch/gl_memory/stems.py', 616 parameters): a count
  its name says (189), a count handed over (164), its pname (110), an offset
  where a buffer is bound for it and else memory (38), a size asked of GL at
  the call (27), bytes handed over (22), a text (21), a picture with GL's
  pack or unpack state (20), one element of a format and type (6); GL keeps
  14 for later and never reads 5. How many values each pname takes was
  measured on Mesa's OpenGL 4.6 (software, the compatibility profile) for
  every value GL's headers name, handed to each getter into marked memory:
  637 for 'glGetIntegerv' and its like, 65 indexed, and the tables of 28
  other getters, which their setters share ('probe_get.py',
  'probe_pname.py'); a pname not measured counts as the most of its table;
  three are asked of GL ('GL_COMPRESSED_TEXTURE_FORMATS' and its like). A
  table of wrong uses on that OpenGL, each in a program of its own under a
  cap of 3 GB ('gl_cases.py'): of 48, 9 ended the program ('glReadPixels',
  'glGetTexImage', 'glGetBufferSubData', 'glGenTextures', 'glCallLists',
  'glGetShaderInfoLog', 'glShaderSource' with a length, 'glGetProgramBinary',
  'QOpenGLBuffer.read'), 2 GL refused itself, and 37 answered while GL read
  or wrote past the memory. Now 7058 functions of the 28 classes of OpenGL's
  functions look before Qt is called, through the new base 'GlMemory'
  (cute/_gl_memory.py) of QOpenGLFunctions and QAbstractOpenGLFunctions,
  which holds the tables and asks GL what a look needs in one call to C++
  (the new ritual 'ritual_cute_gl_ints' of QtGui, on
  QOpenGLContext::functions()); and 23 functions of QOpenGLBuffer,
  QOpenGLShaderProgram and QOpenGLTexture ('_cuteDataFits': the picture
  'setData' uploads, by the target, the level or part and the options of the
  call). Where a buffer is bound for it, GL takes an offset: an int or None
  is passed on, and memory of Python is refused. Found beside:
  'glFeedbackBuffer' and 'glSelectBuffer' did not keep their memory, into
  which GL writes later (a bytearray made after them took 9995 bytes of what
  GL drew, 3 of 3): kept now, as the arrays are
  ('QOpenGLContext._keepArray'). Mesa's OpenGL ends the program on
  'glGetIntegerv(GL_DEVICE_NODE_MASK_EXT)', a value of an extension of
  Windows (3 of 3, by GL's own function alone too): refused with ValueError
  where the current context has not that extension. After: of the 48 none
  ends the program, 47 raise ValueError and the feedback writes into memory
  kept for it; 14 right uses answer as before (rows padded to 4 bytes, a
  pixel unpack buffer at offset None, an element buffer, a uniform of one
  float read back, 'setData' of a level by options of alignment 1...). A call
  costs 1 to 4 us more, and one that asks GL about 14 ('glTexSubImage2D' 34
  us, where it was 20). Not looked at: what a draw reads of the arrays GL
  keeps ('glVertexPointer' and its like keep their memory; its size is not
  compared with what a draw reads); a graphics card, macOS and Windows. The
  class statements of QOpenGLFunctions and QAbstractOpenGLFunctions are among
  those a class run writes anew (P86); by_hand.txt records them.
- P179. Found and struck 2026-12-17, by hand, older, as in C++:
  'fragment.glyphRuns()' of a text 'setPlainText' or 'setHtml' gave and
  nothing has laid out yet ended the program, 3 of 3 times: Qt reads the
  layout of the block without a look. 'glyphRuns' has that layout made first,
  and gives an empty list then.
- P178. Found and struck 2026-12-17, by hand, older: a QTextBlock, a
  QTextFragment, the iterators of a block and of a frame, a QTextTableCell, a
  layout made by 'QTextLayout(block)' and the list 'blockList()' gives, held
  while the text of their document is changed, stood for numbers Qt had given
  back. A table of 72 cases, each held object against each change, ended the
  program 12 times and never ended 4 times (the length of a fragment that was
  taken out); a block that was removed answered with the text of the one
  before it, a fragment with letters out of memory that is gone. Each is
  looked for in its document now before each use, through Qt's public
  functions alone: it is compared with what the document has, and not read
  before it is found. 'isValid()' says False for one that went, every other
  use but '==' and a copy raises RuntimeError, and one that only moved goes
  on. 'document.revision()' does not do for it: within 'beginEditBlock' and
  'endEditBlock' it stands still. Cured with it: a cell that is none, as
  'table.cellAt(9, 9)' gives it, 'fragment()' of an iterator at the end of
  its block, and 'QTextCursor(block)' with a block that went, which ended the
  program. As in C++, a block held while the whole text is replaced may stand
  for one of the new text: Qt gives its number to a new one. A question costs
  about 2 us more; going through 20000 blocks takes no longer than before,
  one paragraph of 10000 fragments 3 s where it took 1. 621 random runs of 60
  edits each over held objects: 614 end well, and the other 7 go wrong in C++
  too, at the same edit and with nothing held, Qt's own with tables changed
  and undone within an edit.
- P177. Found and struck 2026-12-17, by hand, older: a text block, its
  fragments and iterator, the iterator of a QTextFrame and a cell of a
  QTextTable are bare pointers into their document, and held nothing.
  'QTextDocument('abc').firstBlock()' kept alone ended the program as soon as
  Qt's loop had removed the document, and a cell did after
  'document.clear()', each 3 of 3 times. Each holds its document now, by a
  common base class ('TextPart'), and where Qt removes the document or the
  table all the same, each use raises RuntimeError. The layout
  'QTextBlock.layout()' gives is looked for in its document before each use,
  as Qt removes it with its block and says nothing: 'setPlainText' with the
  layout of a block held ended the program, 3 of 3 times. Going through 20000
  blocks takes about a quarter longer (1.0 s before, 1.25 s now, one core).
- P176. Found and struck 2026-12-17, by hand, older: QTextLayout and
  QTextLine ended the program, each 3 of 3 times, in eight uses:
  'createLine()' and 'endLayout()' with no 'beginLayout()', and 'endLayout()'
  after another text was set in between; a question to a line that is none,
  as 'QTextLine().width()' or what 'lineAt' gives past the last one; a line
  whose layout Python had let go of; 'rightCursorPosition' while the last
  line has no width, in a text of both directions ('leftCursorPosition' too,
  tried once), and in an empty text with no application. A line holds its
  layout now, and the others raise RuntimeError, which says what is missing.
  A line of a layout whose lines were taken away, as by 'clearLayout' or
  another text, read memory that was given back; it raises too.
- P175. Found and struck 2026-12-17, by hand, older: a program that ended
  while a QScreenCapture was running ended with a crash, 3 of 3 times on the
  screen of 'offscreen' as Qt's 'grabwindow' takes it: Qt's thread went on
  drawing while the program was taken down. What is started by 'start' or
  'setActive' of a QScreenCapture or a QWindowCapture, or by 'setActive' of
  what is behind them or behind a QCamera, is stopped as Python ends now
  ('RunningCaptures'). Not cured: a 'ScreenCapture { active: true }' of QML,
  which no function of Python starts, still ends the program so. Not tried: a
  capture of a real screen, and a camera.
- P174. Found and struck 2026-12-17, by hand, older:
  'QCamera().exposureTime()' and 'setFocusDistance' ended the program on
  Linux where the machine has no camera, 3 of 3 times, 2 of the 55 functions
  of QCamera tried: Qt's plugin for FFmpeg reads the device without a look
  whether it is open. The first gives -1 now, which is Qt's word for an
  unknown time, and the second does nothing, where 'QCamera.error' tells of
  an error. Not cured: 'camera.exposureTime' in a binding of QML, which asks
  Qt without Python, still ends the program.
- P173. Found 2026-12-17, open, older: 'QGeoServiceProvider("osm",
  {"osm.useragent": "me"})' is refused, as each value of a map of QVariant
  has to be a QVariant: '{"osm.useragent": QVariant("me")}' is taken. The
  same holds for 123 functions of 74 class files that take a map or a list of
  QVariant, as 'setItemData', 'createWithInitialProperties' and
  'QJsonObject.fromVariantMap'. It follows his ruling of 2026-11-22, a list
  and a map check every element, whose example was '{1: QVariant("a")}'. A
  function that takes ONE QVariant takes a plain value. What it would take:
  'CuteContainer' makes a QVariant of a plain value where the element is a
  QVariant, and refuses as today everywhere else.
  Built 2026-12-20 on my recommendation ('plain'), and struck:
  'CuteContainer._fitPlain' makes a QVariant of a plain element, key or value
  where a list or a map holds QVariant, None an empty one; an object Qt has
  no QVariant of is refused still. Three older tests held the refusal
  (changed). His word 'strict' changes it.
- P172. Found 2026-12-17, built 2026-12-26, by hand; the target file of
  QtTaskTree is to be summoned anew: the 13 constants of the namespace
  QtTaskTree, as 'sequential', 'parallel', 'stopOnError',
  'finishAllAndSuccess', 'nullItem' and 'successItem', and its function
  'workflowPolicy' ('_constants.py'). gcheap has QtTaskTree, so that each was
  tried in a group. See 'tests/QtTaskTree/test_short_names.py'.
- P171. Found and struck 2026-12-17, by hand, older:
  'QSqlDatabase.addDatabase("QSQLITE")' with no QCoreApplication ended the
  program as the result went, and a few lines of C++ do the same: Qt warns,
  leaves the driver out and reads it in the destructor. It raises
  RuntimeError now and says what is missing, and so does 'cloneDatabase'
  given a QSqlDatabase, which takes the same road in Qt's source.
- P170. Found and struck 2026-12-17, by hand, older: constants Qt declares
  were missing. Of classes, the 50 versions of QOperatingSystemVersion, which
  a program compares 'current()' with, 'sensorType' of 16 classes of
  QtSensors, and 28 of 19 more classes, as 'QDeadlineTimer.Forever',
  'QTimeZone.MinUtcOffsetSecs' and 'QPlaceContactDetail.Phone'. Of
  namespaces, 'Qt.Uninitialized' and the whole of QColorConstants, a package
  with the 20 colors and 'Svg' inside it with 147: each time one is asked for
  it is a new QColor, so 'setAlpha' on it changes no other, as with C++'s
  copies. 241 of the 262 were compared with what a program in C++ prints; the
  21 others, those of QtSensors among them, which his PC has not, were read
  in Qt's headers and source. Left out on purpose: the three of
  QLowEnergyCharacteristic (Bluetooth, deferred),
  'QJsonDocument.BinaryFormatTag' (of Qt 5), 'QLinkedListData.shared_null',
  'qfloat16.IsNative', 'QAnyStringView.detects_US_ASCII_at_compile_time',
  'RGB_MASK', those of a plugin's file format (QPluginMetaData), and the 64
  kinds of warning of QtQmlCompiler, as 'qmlComma', of use inside a plugin of
  'qmllint' alone, which is C++. Listed by
  `tmp/keep/eldritch/constants/constants.py HEADERS` and `spaces.py HEADERS`.
- P169. Found and struck 2026-12-17, by hand, older: a class of a program
  that names an enumerating class of Qt in its body, 'Policy =
  QSizePolicy.Policy', was handed every member of it as a name of its own,
  and raised TypeError where it had one of those names itself ("already holds
  something else at 'Fixed'"). The class the enumerating class is written in
  gets the names now, and no other, as 'using' of C++ has it
  ('ShortNameMeta.isWrittenIn'); no class of cutienator changed by it, 2273
  looked at.
- P166. Found and struck 2026-12-17, by hand, older: a class of Qt gives one
  of its classes, or one of another, a second name by 'using', and the cute
  class had it under the first alone. 'QLocale.Territory', the name Qt's own
  pages use, 'QMessageBox.Button', 'QHostAddress.NetworkLayerProtocol' with
  its four members, 'QTouchEvent.TouchPoint', 'QTextCodec.ConversionFlags'
  and 16 more are there, each the very class. 131 such names by
  `tmp/keep/eldritch/left_out/aliases.py`; left out are those only C++ has a
  use for ('value_type', 'size_type', 'difference_type') and
  'QHttpServerResponse.StatusCode', HTTP, deferred.
- P165. Found and struck 2026-12-17, by hand, older: 'QFile(Path("a"))' was
  refused, and so were QDir, QFileInfo, QSaveFile and QTemporaryFile. Every
  form of theirs that takes a 'std::filesystem::path' in Qt takes an
  'os.PathLike' now, a 'pathlib.Path' or an entry of 'os.scandir', and of two
  names each may be a path or a str. The text goes to the ritual that was
  there. So it is where Qt has text alone and PySide6 takes a path:
  'QUrl.fromLocalFile', 'QImage(path)', 'QPixmap(path)',
  'QQmlApplicationEngine.load', 'QQmlEngine.addImportPath' and
  'addPluginPath'. The fifteen functions giving a path
  ('QFileInfo.filesystemFilePath') gave a str; they give a 'pathlib.Path',
  and None for Qt's empty path, as Python has none. A path is no text
  elsewhere: some 150 functions take the name of a file as a str alone, as Qt
  does ('QIcon', 'QImage.save'); listed by
  `tmp/keep/eldritch/paths/count_names.py`.
- P164. Found and struck 2026-12-17, by hand, older: a ritual gives or takes
  by its address what Qt names by another name ('QFile::Permissions',
  'QLocale::Territory'), and five functions took the address for the number
  or handed the number over as the address. 'QFileInfo.permissions()',
  'QFileSystemModel.permissions(index)' and 'QTimeZone.territory()' gave a
  number that was none of theirs, another each time;
  'QFileInfo.fileTime(...)', both forms, ended the program, three of three.
  Every one of the 55,671 calls of a ritual in the class files was laid
  beside its sigil (`tmp/keep/eldritch/left_out/address_given.py`,
  `address_enum.py`): no other is so.
- P163. Found and struck 2026-12-17, by hand, older:
  'QSqlDatabase.addDatabase(None, "x")' ended the program, as Qt reads the
  driver without looking: None is refused now.
- P162. Found and struck 2026-12-17, by hand, older: a form of a function was
  missing where the class had another form of the same name, and nothing
  counted it: the counts here are of names, and the class file said it in its
  docstring alone, or gave a number ("3 a template"). 'menu.addAction("Open",
  self.open)' was refused, the most ordinary line there is, and
  'QThreadPool.start(function)', 'QShortcut(keys, window, function)',
  'QHostInfo.lookupHost(name, function)';
  'QTimeZone.availableTimeZoneIds(QLocale.Country.Denmark)' took the member
  for 58 seconds and gave the wrong zones. Written: 26 functions of 15
  classes, on four new rituals and those that were there. How it was found,
  and what finds the next: `tmp/keep/eldritch/left_out/every_form.py` reads
  each of some 47,900 functions of Qt's public headers whose name a cute
  class has, templates among them, and looks for a form with the same names
  of arguments. 1268 had none before this; the rest of them is C++'s own way
  to say what another form takes (a pointer and a length, 'bool *ok', a value
  moved in), HTTP, deferred, and P120, P165. Not written, of little use: a
  uniform of a matrix of another size than 3x3 and 4x4, whose classes
  cutienator has not, the two of QColorTransform for colors of 16 and 32
  bits, 'QIODevice.readLineInto' a piece of memory.
- P160. Found and struck 2026-12-17, by hand, older: an argument Qt's header
  fills in by a function or a name had to be written out:
  'QSqlDatabase.addDatabase("QSQLITE")', 'model.rowCount()' of a model of
  Qt's own, 'QDir().mkdir("a")', 'file.copy("b")', 'server.listen()'. Of 2820
  functions with such arguments, counted in Qt's headers by
  `tmp/keep/eldritch/left_out/exact.py`, 71 lacked a shorter call, in 37
  class files. Each has an '@overload' for it now (his rule); an abstract
  method has it in a function beside it, as a class of a program writes the
  longest one alone, and what the program wrote answers
  ('CuteMixin._callFilled').
- P159. Found and struck 2026-12-17, by hand, older: eighteen signals Qt
  alone sends in C++ ('QPrivateSignal') had no place in their cute classes
  since 2026-12-08, as their rituals went out; the cure of 2026-12-13 reached
  the 33 that still had a function. 'model.rowsInserted', 'modelReset' and
  the twelve others of QAbstractItemModel, and so of every model,
  'QFileSystemWatcher.fileChanged' and 'directoryChanged',
  'QSocketNotifier.activated' and 'QTcpServer.pendingConnectionAvailable'
  raised AttributeError. They emit by 'Signal.emitThroughMeta' now. Qt was
  asked for each of its 2199 signals here
  (`tmp/keep/eldritch/reference/missing.py`), and a test asks it: one is left
  out, 'QAbstractHttpServer.newWebSocketConnection', as HTTP is deferred.
- P158. Found and struck 2026-12-17, by hand, older, the like of P112:
  'deleteLater()' on the QWebEngineHistory of a page or a view, and on the
  QWebEngineCookieStore, the QWebEngineClientHints and the
  QWebEngineExtensionManager of a profile, ended the program at the next
  page, each tried. It raises RuntimeError now, by '__removed_with__'. Left
  as in C++, tried: the QAction that 'QWebEnginePage.action' gives, which is
  of a public class.
- P157. Found and struck 2026-12-17, by hand, older: a class of Qt takes on a
  function of the class it is built on by 'using', beside forms of its own of
  the same name, and the cute class had its own forms alone.
  'QMessageBox().open()', 'QFileDialog().open()' and 'open()' of seven more
  dialogs, 'app.palette()', 'model.parent()' of every model, 'accept()',
  'ignore()' and 'isAccepted()' of a QGestureEvent, 'widget()' of a
  QStackedLayout and 'tryLock()' of a QMutex raised DispatchException: 16
  functions, found by a look at every class
  (`tmp/keep/eldritch/requests/hidden_try.py`), and a test looks at them all.
- P156. Found 2026-12-17, struck 2026-12-18, by hand, older: an iterator of
  QCborArray, QCborMap, QJsonArray or QJsonObject, and a QCborValueRef,
  QCborValueConstRef, QJsonValueRef or QJsonValueConstRef, is a bare pointer
  and a number in C++, and Qt reads and writes at it without a look. A table
  of 472 uses (each such object held while its container is emptied,
  shortened, copied and changed, swapped or let go of, and each function
  taking an iterator handed the end, a place past it, one of another
  container, or one made with none) ended the program 125 times, 107 by a
  crash and 18 by an abort; others read memory that was gone and answered: a
  map iterator read the value of the pair taken out. 'array[3]' of a
  QJsonArray read after the array went ended the program, also in one line,
  as 'QJsonDocument.fromJson(data).array()[1].toInt()'. Each stands in the
  container it was taken from now, which it holds, and is looked for in it
  before each use that reads or writes at its place (the new base class
  'ContainerPart'): it reads what the container holds at that place now,
  raises IndexError where the container has none, as at the end, and an
  iterator of another container handed to 'erase', 'extract' or 'insert' is
  refused with ValueError. Comparing, copying and stepping read nothing and
  are taken anywhere. After: all 472 uses end well on the new code: 240
  answer, 193 raise IndexError and 39 ValueError; of the answers, the two
  that differ from before give the value at the place, where the old code
  read -5 out of memory that was gone. Cured with it: the constructors of
  JSON taking an array or an object ('QJsonArray.iterator(array, 0)',
  'QJsonValueRef(array, 0)') handed it over, and Python never removed it
  again; they lend it now. Places as numbers: 'QJsonArray.insert(i)' and
  'replace(i)' wrote outside the array where 'i' was none of its places, and
  a double free ended the program; both refuse it now with IndexError.
  'QCborArray.insert(i)' far past the end has Qt fill the array with
  undefined values up to 'i', and Qt ended the program where memory ran out
  (on 2026-12-17 a trial of mine with 2 ** 40 filled his PC's memory and swap
  before it was capped); the system is asked for the room first now, and
  MemoryError raised where there is none; a place below -1 raises IndexError.
  A use through an iterator or a reference costs about a quarter more
  ('it[j].toInteger()' 50 us where it took 41, 'array[i].toInt()' 64 us where
  51); stepping 'it += 1' takes 7.5 us where it took 20.
- P155. Found and struck 2026-12-17, by hand, older: a piece of a view did
  not hold what it views: 'QByteArrayView(b'abc').first(2)' in one line read
  memory that was gone, and so did 'sliced', 'left', 'mid' and 'trimmed' of
  it and of a QLatin1String, and a copy of one
  (`tmp/keep/eldritch/lists/view_case.py`).
- P154. Found and struck 2026-12-17, by hand, older:
  'QMetaType.fromType(QList[QShaderKey])' gave a QMetaType of nothing: 22
  lists and maps whose rituals a hand had named in its own way had none
  telling what Qt's meta-type system knows of them, and the one making a list
  was run in its place. Each has them now, found by one rule,
  'CuteContainer.getMetaRitual', and a test reads every class file for it.
  'fromType(QSet[int])' and 'QMetaSequence.fromContainer(QSet[int])' were
  refused and are not now.
- P153. Found and struck 2026-12-17, by hand, older: a list of objects held
  the address of the object where C++ wants that of one part of it:
  'scene.createItemGroup([rect, text])' with a QGraphicsTextItem, which is a
  QObject first and a QGraphicsItem second, ended the program. Lists, sets
  and maps hand over the address of the part now ('CuteContainer._partOf').
- P152. Found and struck 2026-12-17, by hand, older: a list, a set or a map
  is made of another, which is copied, and a list or a set of anything Python
  goes through, as a 'range'. 'x[1:3]' gives a piece of a list, a QString, a
  QByteArray, a QStringView, a QByteArrayView and a QBitArray; a view has
  none with a step.
- P151. Found and struck 2026-12-17, by hand, older (looked past with P86):
  QPolygon, QPolygonF, QItemSelection, QXmlStreamAttributes, QNdefMessage and
  QMqttUserProperties are the lists they are in Qt: 'class
  QPolygon(QList[QPoint])'. 'QItemSelection()' raised DispatchException and
  gives an empty one. The lists of QItemSelectionRange, QXmlStreamAttribute
  and QMqttStringPair are new.
- P150. Found and struck 2026-12-17, by hand, older: functions that take a
  place or a count Qt reads without looking. 'first', 'last', 'sliced',
  'slice', 'chopped', 'front' and 'back' of QString, QByteArray and five
  views, 'chop' and 'truncate' of the views, 'QBitArray.fill', six functions
  of QCborArray and 'point', 'setPoint' and 'putPoints' of a QPolygon raise
  IndexError for what is not there: of 368 calls tried
  (`tmp/keep/eldritch/lists/past_table.py`) 21 ended the program, and
  'setPoint(99, ...)' wrote over memory that is not the object's. 'setPoints'
  and its like raise ValueError for fewer than two numbers for each point.
- P149. Found and struck 2026-12-17, by hand, older: '[]' by a number in 19
  classes went to Qt as it was. 'text[-1]' and 'text[99]' of a QString, a
  QByteArray and their views, a QBitArray, a QVector3D, a QKeySequence and
  their like gave memory that is not the object's, and 'QJsonArray[10 ** 6]'
  ended the program; so did a loop over a QDir. 'for bit in QBitArray(2)',
  and the same over a QVector3D, a QKeySequence, a QBarSet, a QJsonValue and
  others, never ended: Python asks '[]' for 0, 1, 2 and on until IndexError
  where there is no '__iter__'. Now each counts a negative place from the end
  and raises IndexError, as QList does, and has a loop of its own; 'at' of
  the texts and 'at', 'testBit', 'setBit', 'clearBit' and 'toggleBit' of a
  QBitArray raise it too, where they read and wrote past the end. 'at' of
  JSON, CBOR and the sets of bars gives what Qt says for such a place. A loop
  over the bytes of a QByteArray reads them at once: 10 microseconds for each
  before, 0.04 now.
- P148. Found and struck 2026-12-17, by hand, older: a member of an
  enumerating class whose numbers have no sign was read as a negative one by
  a stream (P138) and a signal: 'QCborStreamReader.Type.Array' (128) came
  back as -128, 'QStyle.ComplexControl.CC_CustomBase' too. 12 classes of the
  386 Qt's meta-types know have such members. 'Signal._enumNumber' says how
  the number is read, everywhere.
- P147. Found and struck 2026-12-17, by hand, older: a member was refused
  wherever a value of any type goes: 'QVariant.fromValue(Qt.Key. Key_A)',
  'signal.emit(Qt.Key.Key_A)' of a 'Signal(object)', and one in a list or a
  dict ('QVariant([Qt.Key.Key_A])', 'item.setData([...])'). Alone it goes as
  its own type of Qt and arrives as the member; in a list or a dict it is its
  number, as C++ has it: a QSettings loses a value of the type 'Qt::Key' in
  another program. 'QVariant(member)' is an 'int', as before.
  'label.property('alignment').value()' gives the member, where it gave the
  number; 'variant.value(Qt.AlignmentFlag)' takes a combination, which was
  refused; 'value(quint8)' works; and 'QVariant().emplace(5, int).value',
  which read memory that was gone, holds the box.
- P139. Found 2026-12-16, struck 2026-12-17, by hand, older: 'QDebug <<
  Qt.AlignLeft' raised TypeError, where C++ writes 'QFlags<Qt::
  AlignmentFlag>(AlignLeft)' by the QMetaEnum of the class; 'QDebug.toString'
  did too. A member of a class Qt's meta-types do not know, as of
  'QDir.Filter', is written as its number.
- P146. Found and struck 2026-12-17, by hand, older: 'QString(QChar('a'))'
  went to 'QString(const QChar *unicode, qsizetype size)' with a size of -1,
  which reads on until it meets a zero: the letter came back with what lay
  after it in memory. It has Qt's 'QString(QChar ch)' now. The 14 other
  functions with a 'const QChar *' and a count, of QString, QStringMatcher,
  QCollator, QRawFont, QTextEncoder and QTextCodec, refuse a count above 1
  for a QChar a program made ('QChar._oneAt'); one Qt gave, as
  'text.constData()', stands in an array of Qt's and is taken with any.
- P145. Found and struck 2026-12-17, by hand, older: 'len(x)' of a QByteArray
  and of a QString raised TypeError. 20 classes that hold elements have it
  now: the texts and bytes and their views, QBitArray, the arrays and maps of
  JSON and CBOR, QModelRoleDataSpan, QKeySequence, the three vectors,
  QIPv6Address and the two lists of nodes of XML. An empty one is false in
  'if x:', as in Python; it was true. What is a QObject or a QDir has none,
  and stays true.
- P144. Found and struck 2026-12-17, by hand, older:
  'image.loadFromData(data)' while a QPainter is at work on the image gave
  True, and the painter's next line ended the program, as in C++. Every
  function changing a QImage, a QPixmap, a QBitmap or a QPicture was tried
  under a painter, those of QImage for each of its 36 formats
  (`tmp/keep/eldritch/painted/table.py`, `formats.py`): 65 of 245 calls ended
  the program. 21 functions raise RuntimeError now where they would: 'load',
  'loadFromData', 'swap' (of both), 'convertTo' another format and its like,
  'convertFromImage', 'fromImageInPlace', 'QImageReader.read(image)',
  'QImageIOHandler.allocateImage', and 'load', 'setData', 'swap' and 'detach'
  of a QPicture. What Qt changes where it lies, as 'mirror' and 'fill', is
  not refused.
- P143. Found and struck 2026-12-17, by hand, older than the ledger: two
  objects C++ calls equal were not equal, without a word. 'QString('a') ==
  QString('a')' and 'QString('a') == 'a'' were False, and so were two equal
  lists. Of the 220 classes of Qt with an operator '==' or '<' that can be
  made here with nothing, 187 answered as Qt does and 33 did not
  (`tmp/keep/eldritch/stream/equal_table.py`). Now: QString, QStringView and
  QAnyStringView compare with every class of a text, a str and bytes; a list,
  a set and a map with another and with Python's ('QMetaType::equals' where
  Qt knows the operator, else element by element); QPolygon, QPolygonF,
  QXmlStreamAttributes, QRgba64, QVulkanLayer, QVulkanExtension,
  QDBusObjectPath, QDBusSignature and QDBusVariant. As Python has it for what
  can change, none of them has a hash: 'str(text)' is the key of a dict. A
  QByteArray, a QByteArrayView and a QLatin1Char raised ValueError in '=='
  with a str of more than one letter; the first two compare its bytes now.
  LEFT: QAtomicInt, QHashSeed and QOperatingSystemVersionBase, which C++
  compares by turning them into a number; an item of a list, table, tree or
  standard model has no '==' in C++, and is equal to itself alone.
- P142. Found and struck 2026-12-17, by hand: anything but the very type an
  array or a map of D-Bus was begun for ended the program in the library of
  D-Bus, 25 of 43 cases tried (`tmp/keep/eldritch/painted/bus_write.py`), a
  plain 1 into an array of 'int' too. A QDBusArgument keeps what each array,
  map and structure was begun for: a plain int takes that size, anything else
  that does not fit raises TypeError, and so does an entry of a map ended too
  early or given too much.
- P141. Found and struck 2026-12-17, by hand, older: 24 functions of 14 class
  files raised NameError at the first use, as they read a name nothing
  brought in: 'CuteMixin' in '==' of QMetaSequence, QMetaAssociation,
  QJsonValueRef and QBluetoothUuid and in '<<' of QPicture, four text formats
  and four shapes of QtPositioning, and 'QRangeModelDetails' in the two
  members of its ConnectionStorage. Found by reading every class file with
  Python's 'symtable'; a test does it from now on.
- P140. Found and struck 2026-12-17, by hand, older: eight functions asked
  for a tag C++ fills in by itself, 'Qt::Disambiguated_t':
  'QUuid().isNull()', 'version()' and 'variant()', 'QDir.count()',
  'QMetaType.isValid()' and 'isRegistered()', 'QSqlQueryModel.query()' and
  'QSqlResult.boundValues()' were refused.
- P138. Found 2026-12-16, older than the ledger, struck 2026-12-17, by hand:
  a program could not read out of a QDataStream what it wrote. C++ fills a
  variable, 'quint16 x; stream >> x;', and a number of Python cannot be
  filled, so its type is named: 'number = stream >> quint16' (his word of
  2026-12-17: parity of what can be done, not PySide6's names). One rule for
  QDataStream, QTextStream and QDBusArgument: a type after '>>' gives a new
  value, an object is filled and the stream comes back. For a QDataStream:
  the sized numbers, int, bool, float, str, bytes, the members of enumerating
  classes Qt's meta-types know, and the 94 classes with an operator, by
  'QMetaType::load'; before it none could be read. '<<' takes all of them
  too, by 'QMetaType::save'; 68 of the 94 were refused. WHAT IS WRITTEN
  OTHERWISE NOW: 'stream << b'ab'' writes a QByteArray, where it wrote C's
  text, with a zero after it, up to the first zero in it. A QTextStream reads
  a number into memory no more: 'stream >> 5' wrote to the address 5. A
  QDBusArgument being read enters arrays, maps and structures ('beginArray'
  and the others called Qt's forms for one being written), checks what stands
  there, and comes back itself in place of a copy. With it 'qint8', the one
  size 'cutienator.cute' had not, and 'QList[quint16]', where the name
  ''quint16'' alone was taken.
- P137. Found and struck 2026-12-16, by hand, older: a QChar could be made of
  its two bytes alone. 'QChar('a')', 'QChar(0x61)', 'QChar(QChar.
  SpecialCharacter.Nbsp)' and 'QChar(QLatin1Char(b'a'))' are Qt's other
  constructors, and a str of one letter is taken wherever Qt takes a QChar,
  as C++ takes "u'a'": 'stream.setPadChar('0')', 'QString('a').
  rightJustified(5, '.')'. With it 'QString.arg' of a number with a fraction,
  of a text and of several texts, stubs before, whose rituals were there.
- P136. Found and struck 2026-12-16, by hand, older than the ledger: a number
  reached Qt as another. Where Qt has one form of a function for each size of
  a number, the class file called the first Qt declares, often the narrowest:
  'QDebug << 40000' wrote -25536, 'QString().setNum(40000)' gave '-25536',
  'QVariant(4294967295)' and 'QString.number(4294967295)' gave -1, all
  without a word; 'QVariant(2 ** 40)' raised OverflowError; 'QTextStream <<
  5' wrote the letter of that number; a float went through seven digits. In
  17 class files, found by two scripts (`tmp/keep/eldritch/narrow/scan.py`,
  by the class files' own "takes in Python what", and `scan_rituals.py`, by
  the rituals): QTextStream, QDebug, QQmlInfo, QDataStream, QDBusArgument,
  QCborStreamWriter, QByteArray, QString, QCborValue, QJsonValue, QVariant,
  QJSValue, QLocale, QDomElement, QRandomGenerator, QPoint and qfloat16.
  'CuteNumber.chooseForm' picks the form by the number. Where the size shows
  outside it is one, and a sized number says another: four bytes in a
  QDataStream ('stream << quint8(5)' is one), an 'int64' on D-Bus; both wrote
  one byte. Left: QBluetoothUuid of a number of 32 bits, deferred with
  Bluetooth. ClassText still picks the first form: a class file written anew
  by ClassGenerator keeps these by their headings.
- P135. Found and struck 2026-12-16, by hand, older: five things a program
  can do with QWebEnginePage and QWebEngineView that ended it, found by
  trying the same on QQuickWebEngineView. An action or a format of saving
  whose number has no name, as 'page.action(WebAction.WebActionCount)', is
  refused with ValueError, and so is a state of the page
  ('setLifecycleState', where Qt read past the end of its names). A page that
  is discarded is neither printed nor given to another view: RuntimeError.
  'QWebEngineView.pageAction(NoWebAction)' gives None, as 'action' of the
  page does, and 'QWebEngineView.print' refuses None. Left as it is, and said
  in its docstring: the frame of a discarded page, which nothing tells that
  it is one, ends the program where it is printed.
- P134. Found and struck 2026-12-16, by hand, older: 'page.runJavaScript(
  code, function)' was refused, so a program of widgets could run a script in
  a web page and not read what it gives. 'runJavaScript' and 'printToPdf' of
  QWebEnginePage and QWebEngineFrame and 'printToPdf' of QWebEngineView take
  a function of Python, as Qt's function templates take one of C++, and
  'printToPdf' takes the name of a file alone, as Qt does.
- P133. The 35 functions written 2026-12-16, at about 23:26, by
  hand, and with them 'qSetFieldWidth', 'qSetPadChar' and
  'qSetRealNumberPrecision', which Qt writes in its header alone, and
  'qmlInfo', 'qmlWarning' and 'qmlDebug', the only ones giving a QQmlInfo,
  found by asking the libraries for what belongs to no class and no
  namespace. A QTextStream, a QDebug and a QQmlInfo take Qt's functions
  ('stream << Qt.hex << 255 << Qt.endl'), and the two last a value of a class
  of Qt, as 'debug << QPoint(1, 2)'. 'QtAudio' is there as the newer name of
  'QAudio'. The package QtTest, and QTestTable of P95 with it, is deferred
  by his word of 2026-12-17: some testing was written in worQt before, and
  he is not ready to abandon that yet. Found 2026-12-16, older than the
  ledger: P125 took the
  functions of no class of five packages and, of the namespaces, those of
  'Qt' alone. Found by what the Qt libraries of his PC export in a namespace
  a public header declares (`tmp/keep/eldritch/scripts/spaces.py`), with no
  ritual: 'QtWebEngineQuick::initialize', written the same day;
  24 for a QTextStream, as 'Qt::endl' and 'Qt::hex' ('stream << Qt.endl');
  'QPasswordDigestor::deriveKeyPbkdf1' and 'deriveKeyPbkdf2' of QtNetwork;
  'QtWebView::initialize'; 'QQuickOpenGLUtils::resetOpenGLState';
  'QAudio::convertVolume'; 'QWebEngineGlobalSettings::setDnsMode', with the
  struct it takes; 'Qt::codecForHtml' and 4 of QBinaryJson, of QtCore5Compat.
  And QtTest: cutienator has no such package. PySide6 has one, with 'QTest',
  by which a program presses keys and clicks in its own tests; QTestTable of
  P95 is in it. Left out, as they help C++ alone: 'QtPrivate',
  'QtSharedPointer', 'QQmlPrivate'. Not looked at: functions written in a
  header alone, and the packages his PC has not.
- P132. Found and struck 2026-12-16, by hand, older: a program whose object
  was made before the application and still held at its end could crash
  there. Qt removes such an object after Python is gone, and ending its
  connection called a function of Python ('CuteSlotKeep' of
  `cute_slot_object.cpp`).
  'Signal.endCalls' tells C++ now, the last thing of Python's end
  ('ritual_cute_end_connections').
- P131. Found 2026-12-16, struck 2026-12-19, by hand. Each QQmlPropertyMap
  and each
  QDBusInterface tells Qt itself what it has, in a method list of its own
  beside that of its class. A class of a program with a signal or slot has an
  extra method list, which is handed to Qt in the place of that one: with
  'said = Signal(int)' in a class built on QQmlPropertyMap QML reads
  'undefined' for every entry of the map. Without one it reads them. Qt's own
  road for the map: its constructor for derived classes is handed the method
  list of the class, and builds the map's on that. A property does not do it:
  in these two classes it stays with Python ('Property.__telling_classes__').
  Built by hand 2026-12-19, and struck. A table of today's answers first
  ('tmp/keep/eldritch/telling/cases.py', each in a program of its own under a
  cap of 3 GB; the D-Bus cases on a bus of their own, 'dbus-run-session'):
  with a signal or a slot QML read None for an entry of the map (5 cases), a
  write of QML to one was lost, a property of the class was never read; on a
  QDBusInterface with a signal, Qt and QML found no method, signal or
  property of the other program ('GetId is not a function'). The map: a map
  of a class of a program with signals, slots, properties or class infos is
  made by Qt's constructor for derived classes, 'QQmlPropertyMap(DerivedType
  *derived, QObject *parent)', which takes the address of
  'DerivedType::staticMetaObject': that of CuteMapOfClass gives the extra
  method list of the class ('ritual_cute_qml_property_map_of_class',
  q_qml_property_map.cpp, and the class file's '__init__'). What is put into
  the map stands after the list, as for a class moc wrote; the Cute++ class
  answers for the properties of the list, so 'Property.__telling_classes__'
  is QDBusInterface alone and a property of such a class is read and set by
  QML. The interface: each object of a class built on QDBusInterface gets a
  list built on the method list it tells Qt, with the same lines
  ('Signal._findObjectList', '__object_list__', '__based_lists__' keyed by
  the address of that list and its count of methods, as Qt removes the list
  of an interface with no name with it and may make another at the same
  address); the Cute++ class hands Python only the methods after that list.
  C++ itself hides the interface where a class built on QDBusInterface
  declares a signal (moc's list replaces it); cutienator no longer does.
  Properties of such a class stay with Python. Found beside, not P131: QML
  makes no object of a class built on QQmlPropertyMap (P128's bases); QML's
  Connections takes no handler 'onNameOwnerChanged' for a signal of a capital
  letter, plain QDBusInterface too ('bus.NameOwnerChanged.connect' works).
- P130. Found 2026-12-16, struck 2026-12-19, by hand, with P128. What C++ or
  PySide6 has for QML
  and cutienator has not: a property of a class of Python that is a list
  QML adds to ('QQmlListProperty' made by a program, as PySide6's
  'ListProperty'), so that 'Book { Page {} Page {} }' fills it; the names of
  a signal's arguments, which QML may use in a handler with no parameters
  (PySide6's 'Signal(int, arguments=['number'])'; 'onTurned: (number) => ...'
  works);
  'qmlRegisterAnonymousType' and 'qmlRegisterInterface'. And reading a QML
  list out of a QVariant, 'made.property('many').value()', raises TypeError:
  'QQmlListReference(made, 'many')' reads it.
  Built by hand 2026-12-19, and struck, on his picks of that day. A table of
  today's answers first ('tmp/keep/eldritch/qml_list/cases.py', each in a
  program of its own under a cap of 3 GB): 'Property(list)' QML refused
  ('Cannot assign multiple values to a singular property'; inside a book,
  'unknown type QVariantList'); 'Property(QList[QObject])' and
  'Property(QQmlListProperty)' were refused as the class was made. Asked for
  the spelling, he picked '@Property(QQmlListProperty[Page])' over a getter
  giving a list of Python, and 'Signal(int, str, arguments=['number',
  'text'])'. Now: 'QQmlListProperty[Page]'
  (QQmlListProperty.__class_getitem__) is the type 'QQmlListProperty<Page_1>'
  P128 makes for a class of a program, told to Qt by name at once
  ('ritual_cute_python_list_type'), and for QObject Qt's own
  ('ritual_cute_object_list_type'); Qt reading the property is handed a
  struct ('ritual_cute_python_list') whose six functions come back to Python
  ('_cuteListCall', set by 'ritual_cute_set_python_list'), on the list the
  getter gives; the property has no WRITE for QML, as in C++. 'Book { pages:
  [Page {}, Page {}] }', 'Book { Page {} Page {} }' with the class info
  'DefaultProperty', 'book.pages.push(...)' from JavaScript, and QML reading
  a list Python filled all answer right; a QtObject in a list of Page is
  refused by QML itself, a getter giving no list with TypeError. A list of
  another class of Qt, as 'QQmlListProperty[QQuickItem]', is refused with
  TypeError: Qt names that type inside its own code alone, and QML, which
  looks the type of a property up by its name, took the property as read-only
  (tried); 'QQmlListProperty[QObject]' takes such items. The names of a
  signal's arguments go to Qt after a tab of its line ('cuteMakeClassMeta',
  'setParameterNames'): 'onTurned: last = number + text' reads them (Qt says
  such injection is deprecated, its own words).
  'qmlRegisterAnonymousType(Note, uri, 1)': QML reads a Note through a
  property and refuses 'Note {}'. 'made.property('many').value()' gives a
  QQmlListProperty around a copy of the struct
  ('ritual_cute_qml_list_property_copy', '_drop'). Not built:
  'qmlRegisterInterface', which registers an interface of C++
  (Q_DECLARE_INTERFACE); a class of Python declares none, and Qt registers
  its own interfaces of QML (QQmlParserStatus, QQmlPropertyValueSource)
  itself.
- P129. Struck 2026-12-16, on his word "Please implement
  QDynamicMetaObjectData", by road (b) below: the struct CuteObjectMeta of
  `cute_slot_object.cpp`, one for each method list, put into
  'd_ptr->metaObject' of an object whose class has properties. The 13 classes
  go on answering themselves: what QML puts in front of an object it made
  asks the object alone. A property of a class of Python is one of Qt in
  every class built on QObject but for two, P131. On his word "Property
  should be a subclass of Field I think" 'Property' is a 'Field' of worktoy
  since: 'GET', 'SET', 'DELETE' and the hooks, beside the way PySide6 writes
  it. As it stood:
  Found 2026-12-16, open, older. A property of a class of Python is one
  of Qt only where the Cute++ class answers for it in its 'qt_metacall',
  written by hand in the 13 classes a type of QML may be built on. In a class
  built on QWidget it is not: 'QPropertyAnimation(dial, b'angle')' and a
  style sheet's 'qproperty-angle' do not find it, and QML reads 'undefined'.
  Two roads. (a) The same lines in the other 915 ritual files: a change of
  RitualGenerator's CuteClassExpert, and a Summon of everything. (b) One
  object for each class of Python, of the struct QDynamicMetaObjectData, put
  into 'd_ptr->metaObject', the way QML's own engine does it: one ritual file
  and no other, all classes at once; but the struct stands in Qt's private
  header 'qobject_p.h'. Tried outside of `src`
  (`tmp/keep/eldritch/types/every.cpp`, `every.py`): a QPushButton with a
  property animated, set by a style sheet and read and written by QML.
  Recommended: (b). His word, as it is a private part of Qt.
- P128. Struck 2026-12-16, on his word "Include instruction to make Python
  classes usable as QML types". 'qmlRegisterType',
  'qmlRegisterSingletonType', 'qmlRegisterSingletonInstance' and
  'qmlRegisterUncreatableType' take a class of Python, and
  'qmlRegisterSingletonType' a function giving a QJSValue. QML
  makes the objects in memory of its own: the Cute++ class of each of 13
  classes of Qt can be placed there ('ritual_cute_place_...'), and the class
  of Python is called around it ('CuteMixin._placeUglySide'). With it
  'Property' is a property of Qt in a class built on one of the 13, in its
  extra method list ('cuteAddProperty'), with 'notify', 'constant', 'freset'
  and the other words of 'Q_PROPERTY': before, QML read 'undefined' and a
  write went nowhere. The 13: QObject, QTimer, QAbstractItemModel,
  QAbstractListModel, QAbstractTableModel, QSortFilterProxyModel,
  QIdentityProxyModel, QQuickItem, QQuickPaintedItem, QQuickRhiItem,
  QQuickFramebufferObject, QQuickWindow, QCanvasPainterItem. Scripts in
  `tmp/keep/eldritch/types/`. As it stood:
  Found 2026-12-16, open, older. 'qmlRegisterType' of cutienator takes
  a file of QML. In C++ it is a template as well, for a class of C++ that QML
  then makes objects of: 'qmlRegisterType<Page>("Own", 1, 0, "Page")'; so are
  'qmlRegisterSingletonType', 'qmlRegisterSingletonInstance',
  'qmlRegisterUncreatableType', 'qmlRegisterAnonymousType' and
  'qmlRegisterInterface'. PySide6 takes a class of Python in four of them. A
  program of today hands QML its objects by 'setContextProperty', which
  works. The road: the struct 'QQmlPrivate::RegisterType' is filled by hand,
  with the extra method list a class of Python has ('ritual_cute_class_meta')
  and a function of C++ that makes the Cute++ object where QML wants it and
  asks Python for its cute side. 'QQmlPrivate' stands in a public header and
  is what the public templates fill; whether a ritual may fill it is the
  question of P88 again (`project-private-exceptions.md`): his word.
- P125. Struck 2026-12-16, on his word "Please write the functions": 117
  functions, by hand, each in a file of its own, laid out from tables
  (`tmp/keep/eldritch/functions/`): 69 of QtCore, 4 of them of the namespace
  'Qt', 23 of QtGui, 8 of QtWidgets, 12 of QtQml and 5 of QtWebEngineCore;
  and 'qmlAttachedPropertiesObject' before them. 133 rituals, one file
  'functions_of_no_class' for each package. Each stands in a small class of
  'MetaCute' as forms of '@overload', so bytes, members by name and the like
  are taken as by every cute function. Left out, as they help C++ alone or
  Python has them: the functions on C's texts and memory ('qstrcpy',
  'qMallocAligned'), the templates for values ('qMin', 'qAsConst',
  'qPopulationCount'), 'qRegisterMetaType' (cutienator does it itself);
  'qRegisterResourceData', which no public header declares
  ('QResource.registerResource' takes a file of resources); the three for the
  permissions of NTFS, on Windows alone; 'qmlRegisterType' and its like for a
  class of Python: P128. As it stood:
  Found 2026-12-16, open, older than the ledger: no row counted them.
  Qt has functions that belong to no class: 'qVersion()',
  'qInstallMessageHandler', 'qCompress', 'qEnvironmentVariable' of QtCore;
  'qRgb', 'qRed' of QtGui; 'qmlRegisterType', 'qmlContext', 'qmlEngine',
  'qmlAttachedPropertiesObject' of QtQml; 'qDrawShadeRect' of QtWidgets;
  those of a namespace too, as 'Qt::mightBeRichText'. Tried:
  'from cutienator.QtCore import qVersion' raises ImportError, and so 26 of
  26 tried. Counted roughly (`tmp/keep/eldritch/kept/no_class.py`): some 85
  that the Qt libraries of his PC export and a public header declares, and
  those written in a header, as 'qRgb'; PySide6 offers about 80. The road: by
  hand, each a function in a file of its own, under the name Qt has, brought
  in by `__init__.py` as a class is. 'qmlAttachedPropertiesObject' is needed
  by the two attached classes of P95: only by it does a program reach the
  attached object QML itself uses. It is written since the same day, the
  first of them, with those classes
  (`QtQml/_qml_attached_properties_object.py`): the model for the others.
- P124. Struck 2026-12-16, on his word "feel free to optimize Signal": C++
  gives the numbers of the signals of a name in one question
  ('ritual_cute_meta_object_signals_named', 'Signal._askIndexes'), and what
  Qt says of a type built into it is asked once ('Signal._askMetaType').
  'QPushButton.clicked.connect' takes 0.33 ms, 3.0 before;
  'QLineEdit.textChanged' 0.33, 3.2 before; 'QObject.destroyed' 0.44, 1.5
  before; 'QTimer.timeout.emit()' 0.13, 0.60 before. As it stood:
  Found 2026-12-16, open, older. One 'connect' takes 1 to 3.5 ms:
  'Signal._findMethods' asks every method of the meta-object of the sender
  for its type and its name, each time anew; three quarters of the time go
  there. A window with 200 connections waits half a second. It also makes
  'view.setModel(model)' slow, which connects to 'destroyed'
  ('Ugly._noteUser'). The road: remember the methods found, by meta-object
  and name. A change in Signal: his word.
- P123. Found and struck 2026-12-16, by hand, the core. A label put into a
  window by a layout, or a bar set into a series, is kept by Python until Qt
  removes it (P115). Its cute object stayed for good where C++ made the next
  one at the same address, and until some later call elsewhere. And each
  object made with a parent had every one kept asked whether it is gone:
  4000 labels in a window took 16 seconds. C++ tells now which are gone, and
  what one is kept for no more: 'CuteKeptObjects' in `q_pointer.cpp` (4
  rituals), asked by 'Ugly.releaseGone', which runs wherever one more is kept
  until Qt removes it. 4000 labels take 0.6 seconds, and 20000 children cost
  as much each as 500. Of more than 512 kept, C++ looks at 512 in each call:
  one Qt removed is let go of a few objects later. A window that filters a
  field is free at the moment a layout puts the field into it.
- P122. Found and struck 2026-12-16, written by hand, in QtGraphs. A program
  removes an object ('edge.deleteLater()') that another one has and Qt goes
  on reading: the edges of a QAreaSeries, a QBarSet, a QPieSlice, the
  component of a delegate, of the labels of an axis too. Each is let go of
  as it goes now, while it is whole: 'CuteHeldUsers' in
  `q_abstract_series.cpp` is the model for what one object of Qt has of
  another. Found with it, each tried and each ending the program before:
  - a slice inside of a slice that goes by any way in a graph: Qt tells the
    graph of those of the pie alone ('CutePieNotes');
  - a graph making items of a QCustomSeries by the last delegate it had,
    gone or taken away: a blank one takes its place;
  - a series that changes while its model mapper has no model, or after the
    model is gone; 'setSeries(None)' of two of the three mappers, which left
    them with the old series; and a bar set changed after Qt had made the
    sets of a mapped series anew, as in 'for one in bars.barSets():
    one.setLabel('z')': the first is changed, and the others are out of the
    series, which the docstring says;
  - 'QBarSeries.insert', 'QCustomSeries.insert' and 'remove' at a place that
    is not there: IndexError;
  - 'take' of a slice of a pie in a graph, which removes a part of it, in
    QML alone too: refused; and 'deleteLater' of a slice where 'sliceData'
    says which there are: refused.
  A fault of the same morning was mended with them: 'replace' of a pie in a
  graph lost the slice after the one replaced (`dee80cd07`). Not covered: an
  object of QML a program reaches by 'findChild' or 'children' alone, where
  no function of the one that has it handed it out.
- P121. Found and struck 2026-12-16, written by hand, in QtGraphs. A series
  that goes while it is in a graph tells the graph of it in the destructor
  of QAbstractSeries, when it is no QLineSeries any more, so that what draws
  it goes on reading it: the next move of the mouse over the graph ended the
  program, for a line, an area, bars, points, a spline and a pie. Each
  series leaves its graph while it is whole now ('cuteLeaveGraph'). With
  it: a pie taken out of a graph went on reading its slices, which Qt
  removes; a QSplineSeries made in Python ended the program as it was drawn,
  its curve not found; an axis that goes was read by a series in no graph;
  and 'dataPointCoordinatesAt', 'mapX' and 'mapY' asked a graph or an axis
  that is not there. The pie, and an area that takes itself out of its graph
  in its own 'clicked', end a program of QML alone too: the latter is left
  as it is, and 'removeSeries' says so.
- P168. Found and struck 2026-12-17, by hand, older: a signal connected to
  one Qt alone emits, 'button.clicked.connect(timer.timeout)', raised
  TypeError as it was sent, where it hands over more than that one takes:
  Python did not know how many that is. Its meta-object says it now
  ('Signal._findSlotForms').
- P167. Found and struck 2026-12-17, by hand, on his word ("No, just design
  and build"): what QML writes into an object was not on the Python object.
  The rule: what a C++ object has beyond its cute class is found on it by its
  name, after all that the class and the program have. 'item.start()' calls a
  function and gives its value, 'item.told.connect(f)' is a Signal as any
  other, 'item.count' reads a property and 'item.count = 5' sets it, as
  'player.Volume = 0.5' does of a QDBusInterface. "Beyond" is every class of
  the meta-object before the first one the cute class stands for, so Qt's own
  properties stay functions ('label.enabled' is none), and the private
  classes Qt hands out have theirs: the Button, Slider and TextField of Qt
  Quick Controls, which no cute class stands for, are used so. In a class of
  a program every attribute is its own, but where QML made the object. One
  question to C++ for a name ('ritual_cute_meta_object_beyond'), some 50
  microseconds; setting an attribute a program has costs half a microsecond.
  Not there: a 'property list<Item>', which 'QQmlListReference' reads.
- P120. Found 2026-12-16, struck 2026-12-17, by hand:
  'QMetaObject.invokeMethod(item, "start")' was refused, as every form with a
  name asked for ten QGenericArgument as well: a program had no way to call a
  function it wrote in QML. Qt's public templates of 6.5 are there now, with
  any number of arguments up to 20 and what the function gives: 'done, total
  = QMetaObject.invokeMethod(item, "add", qReturnArg(int), 3, 4)'; so are
  'QMetaObject.newInstance', 'QMetaMethod.invoke' and
  'QMetaMethod.invokeOnGadget'. In C++ the types of the arguments pick the
  function; here the function says what it takes and each argument is made
  that ('cute/_named_call.py'), and Qt does the call, by six rituals of
  `cute_named_calls.cpp`. Where none fits Qt gives False and writes its own
  warning. Two wrong uses Qt does not look at are refused: a method called on
  an object of another class, and more arguments than it takes. Looked at:
  every method of the 658 classes with a meta-object that stand here, 3686
  methods (`tmp/keep/eldritch/named/types_scan.py`): there is a way to hand
  over all but 16 of their 3003 parameters, among those 'int *', a map of
  QXYSeries and a 'std::chrono::seconds'; of the 49 types they give Python
  reads 48 (`results_scan.py`), not QPdfSelection, of which Qt makes no empty
  one.
- P119. Found and struck 2026-12-16, written by hand, in the core. An object
  Qt hands out as a QObject is of the cute class its meta object names
  ('CuteMixin._findRealClass'). 39 names of QtGraphs are names of QtCharts or
  QtDataVisualization too: an 'AreaSeries' QML made of QtGraphs was handed
  out as the QAreaSeries of QtCharts, the first of the two, and 'color()' or
  'upperSeries()' of it ended the program. The class of a name two packages
  have is now the one whose own meta object it is ('CuteMixin._isClassOf').
  Tried for 47 of the 78 classes of those names, those a program can make
  here, with either package asked first: each is of its own package. Those
  of QtDataVisualization are not built here.
- P118. Found 2026-12-16, struck 2026-12-19, by hand. Beside its parent a
  constructor may
  be handed another QObject, as the model of 'QCompleter(model)': that one is
  kept until Qt removes it, as before P115. 284 constructors. They are left
  because the objects made may hand it on, as a QQmlComponent its engine to
  what it creates, so that nobody can tell from outside for how long it is
  needed. 'QPropertyAnimation(window, name)' is mended: Qt watches its target
  and minds the end of it.
  Built by hand 2026-12-19, in the core and 40 class files, and struck. A
  table of today's answers first ('tmp/keep/eldritch/constructed/cases.py',
  each case in a program of its own under a cap of 3 GB; the list by
  'list_ctors.py'): 287 arguments of 258 constructors in 173 classes; in 13
  of 13 cases tried what was handed stayed for good, but where Qt makes it
  the parent of the object made (QItemSelectionModel, QAreaSeries) or gives
  it one (QProxyStyle). Now a QObject made with another QObject beside its
  parent uses it until Qt removes the QObject made, held by its cute side
  where that can hold it, as 'setModel' keeps a model since P187
  ('Ugly.settleMade', called at the end of 'CuteMixin._createUglySide'): 153
  arguments of 88 classes, as 'QCompleter(model)', 'QGraphicsView(scene)',
  'QQuickView(engine)'; one Qt gives a parent is held by that parent; the
  parent itself, or an ancestor, is not kept, as before. A value made with
  one holds it for as long as it lives itself ('_madeOnAddress'): 61
  arguments of 34 classes, as QTextCursor, QListWidgetItem, QTreeWidgetItem,
  QSignalBlocker, QQmlProperty and the accessible events. Read by the
  constructor alone ('_lentAddressOf'): QFileInfo, QSerialPortInfo,
  QTextDocumentFragment, and QBackingStore, whose docstring said it does not
  keep its window, which '_addressOf' kept for good. Kept for good as before:
  the engine of QQmlComponent, now given to Qt so ('_giveAddress', 7
  arguments), as what the component creates goes on using it (tried: once the
  engine went, a binding of an object it made gave 0 where 10 is right); what
  an event is made with (34 arguments of 21 classes), as Qt may keep a posted
  event; QWidgetItem and QWidgetItemV2, which a layout takes, QSqlDatabase,
  which takes its driver, and QSqlResult, which a query takes; the 18
  extensions of QtWaylandCompositor (21 arguments; no QObjects in cutienator,
  and the package is not on his PC); three of HTTP (deferred by his word).
  After: in the 13 cases, what was handed goes once the object made does, and
  the 8 checks of what has to work answer as designed: a copy of a cursor
  turns null as its document goes, a model naming its completer goes with it
  in the circle, a model two completers use stays until both are gone, the
  model of a completer of a window goes with the window, a model the program
  holds stays, all in one line, the root object of a view made with an engine
  goes with the view (AttributeError). Found beside it, in the core, and
  mended: an exception kept from a function Qt called (see
  'Rituals.keepException') was taken by the ritual that the callback of P117
  runs before each collection of Python's ('Ugly._beforeCollect'), where
  Python prints it and drops it; Rituals counts that callback as a finalizer
  now ('Rituals.noteFinalizer'), so the exception stays kept for the next
  ritual the program calls. The suite found it, in a test whose collection
  came after one of a window that now holds its render control.
- P117. Found 2026-12-16, struck 2026-12-19, by hand. A child with a
  parent is kept by cutienator
  until Qt removes it. Where the child holds its window by a name of Python,
  or a button has 'lambda: window.close()' connected, the window is held by
  what only goes with it, and stays. Tried: 'panel.owner = window' and the
  lambda stay; 'clicked.connect(window.close)' does not, as a method is held
  weakly (`tmp/keep/eldritch/handed/more_windows.py`). The road: a child held
  by the cute object of its parent in the place of by the module, so that
  Python's collector sees the circle. What is in the way: Qt gives a child
  another parent without a word, as a layout does, and its cute object would
  go with the old one.
  Built by hand 2026-12-19, in the core, and struck. A table of today's
  answers first ('tmp/keep/eldritch/circles/cases.py', each case in a program
  of its own under a cap of 3 GB): of 11 ways a window is held by what is in
  it, 8 kept it for good (a child naming it, both naming each other, a
  grandchild, a QObject child, a lambda of a button, a lambda of a timer, a
  child of the viewport Qt makes, a model a view uses), and 100 windows in
  such circles stayed, 100 of 100. Now the cute object of a child with a
  parent is held by that of its parent ('Ugly._keepWhereHeld', '_findHolder',
  '_holdIn', '_unhold'; the parent's cute object holds '__held_sides__', its
  Ugly '__held_uglies__'), where that lives as long as the parent: one the
  program made, one kept, or the cute object of a parent Qt made, made and
  kept for it. A lambda connected to a signal of a sender held so is held by
  the sender's cute object ('Signal._holdOnSender'), also where the sender
  got its parent after the connection ('Signal.senderHeld'), and held by
  Signal again where no parent holds the sender any more
  ('Signal.senderLoose'), so that a lambda on its 'destroyed' runs; a
  function connected is told apart for 'disconnect' weakly ('_findIdentity').
  Python's collector then sees the circle and takes the window. Qt gives a
  child another parent without a word, as a layout set on a widget moves its
  widgets: C++ notes the parent of each one kept and tells which have another
  since ('ritual_cute_next_moved' of QtCore, q_pointer.cpp); Python asks it
  before each of its collections ('Ugly._beforeCollect' among 'gc.callbacks',
  'settleMoves'), and a parent whose cute object goes keeps each child it
  held where Qt holds it then ('Ugly._holderGone'): by Ugly until Qt removes
  it, as Qt removes the parent soon, or by its new parent. A child whose cute
  object went with the circle has the functions the program wrote anew taken
  back from C++, and Qt's own run as Qt removes it, as for the window itself.
  After: 10 of the 11 go, 100 of 100; the 7 checks of what still has to work
  (a child nobody names answers as written and keeps what was set on it, a
  child moved by 'setParent' or by a layout answers after its first window
  went, also where that one went in a circle, lambdas on 'destroyed' run)
  answer as before. Costs: making 4000 children as before (about 1 s); with
  4000 kept, one collection of Python's took 61 to 224 microseconds more in
  two runs, and a window drawn 60 times a second 10 ms more in 3 s (28
  collections). A window the program holds only through its own children,
  shown, now disappears at the next collection of Python's, where it stayed
  for good before. Found beside: P187.
- P116. Found and struck 2026-12-16, written by hand. A program with a filter
  of its own on the application, 'app.installEventFilter(Own())', ended in a
  crash, 3 of 3 times: Qt removes the application after Python is gone, and
  still asks the filter. As Python ends, after the removals of
  'CuteMixin._finishDeletes', every function of the program a QObject still
  there was handed is taken back from C++ ('Ugly.endTaken').
- P115. Found and struck 2026-12-16, written by hand, in the core. One
  QObject handed to Qt was kept until Qt removed it, whatever Qt did with it.
  That held for the window itself: 'QPushButton('x', window)', a layout,
  'sendEvent', a question to the style, each kept a window in memory for
  good, as the program let go of it, and so all in it. Now Qt is asked once
  the call has run ('Ugly.handOver', 'Ugly._settleHanded'):
  - it has a parent: kept until Qt removes it, as before;
  - it is the parent, or an ancestor, of the one it was handed to, or of the
    one made with it: not kept, the program alone holds it;
  - C++ calls the function const, as 'QStyle::drawControl': read for the call
    alone, not kept;
  - a function 'set...', 'add...', 'insert...', 'install...' and the like of
    a QObject: kept until that one is gone, or 'setModel' puts another in its
    place, or 'remove...' takes it away;
  - anything else, where nobody can tell: kept as before.
  By hand, 41 class files: the functions with no object ('QMessageBox.about
  (window, ...)', 'sendEvent', 'QTimer.singleShot') lend what they are
  handed; six const functions that keep it all the same give it away.
  Tried as a table, each in a program of its own: 224 functions. None ends
  the program, but for 24 where the program itself removes what is in use, as
  the scroll bar of a view: so on the code before. Each object goes once what
  used it is gone, but for the widget a QMdiSubWindow is handed another in
  the place of, which stays, as before (`probe_all.py` in
  `tmp/keep/eldritch/handed/`). The table found two faults of Qt's own in
  QMediaPlayer, where an audio output replaced by another calls the player
  after its end: 'setAudioOutput' takes the one before away first now, and
  what 'setAudioBufferOutput' is handed stays.
  Measured here, one core: a child of a window 0.7 ms (was 1.4), a question
  to the style 55 us (was 347), with 200 children about.
- P114. Found and struck 2026-12-16, written by hand. 'QScxmlCompiler(
  other)', and 'copy.copy' of one, ended the program as the two went, 3 of 3
  times: Qt's class does not forbid its copy, and both remove the same
  object. The copy raises TypeError now. Looked for in all of Qt's headers
  (`tmp/keep/eldritch/device/copy_scan.py`): 8 classes have that shape.
  QBindingStorage, QOpenGLFunctions, QDBusContext, QGestureEvent and the two
  touch sequences of QTest do not end the program; a QFuture shares its
  state by Qt's own count.
- P113. Found and struck 2026-12-15, written by hand. A QIODevice Python
  made and handed to Qt was never removed, with all it held:
  'pixmap.save(QBuffer(), "PNG")' left the picture in memory for good. 82
  functions handed one over as an object Qt may keep and remove
  ('CuteMixin._addressOf'). 68 of them lend it now:
  - 25 for the call alone ('_lentAddressOf'): 'save' and 'load', 'addData',
    'setContent', certificates and keys;
  - 43 whose object goes on using it: it holds the device until it is handed
    another one, or goes ('CuteMixin._heldAddressOf' and '_holdDevice', new;
    the two of QtRemoteObjects '_keptAddressOf').
  Two leaned on the fault, and hold what they read now: a QScxmlCompiler its
  QXmlStreamReader, and a QXmlSimpleReader that reads on later its
  QXmlInputSource. In the core, what a C++ object was made on is let go of
  after it, so that 'QPainter(QPdfWriter(device))' ends its file.
  Left as they are, 14: 'QHttpServerResponder.write' (2), which takes the
  device over by Qt's own word; 'insert' of QAbstractNetworkCache and
  QNetworkDiskCache, handed a device of the cache; and, deferred with HTTP,
  CoAP and MQTT, QRestAccessManager (5), QCoapClient (2), QMqttClient,
  QHttpPart and QFormDataPartBuilder.
- P112. Found and struck 2026-12-15, written by hand. 'deleteLater()' on an
  object Qt hands out and goes on using ended the program at Qt's next use
  of it: the QPlatformVideoSink of a QVideoSink, the QPlatformCursor of a
  screen, the QPlatformNativeInterface and the QGraphicsEffectSource of an
  effect, each tried; the QPlatformGraphicsBuffer of a window by reading
  Qt's source. It raises RuntimeError now: a class says by
  '__removed_with__' what Qt removes its object together with, and
  'QObject.deleteLater' asks. Left as in C++, not tried: the public objects
  of the application, as 'QGuiApplication.clipboard()' and a QScreen.
- P111. Found and struck 2026-12-15, written by hand. A QRhi handed to
  'QVideoSink.setRhi' stayed in memory for good, with what it holds of the
  graphics card: it was handed over as an object Qt may keep and remove. Qt
  only reads it. It is lent now, held until another one or None is set or
  the sink is gone, also where Qt made the sink, as that of a QVideoWidget.
  Left: 'QQuickGraphicsDevice.fromRhi' and 'QSGTexture.
  commitTextureOperations' hand a QRhi over the old way. For the first it
  is what keeps the QRhi alive under a window drawing with it.
- P110. Found 2026-12-15: worktoy's, for the WorkToy session (not in the
  chat that evening). An exception and the frame it went through hold each
  other where a local name keeps it, until Python's collector runs, and the
  frame holds the function that made the call with all its objects. Two
  places: 'raised = callException' of the function 'dispatch' in
  'Dispatcher._createCachedFunction', so any exception out of an overloaded
  method a program catches; and 'missing' of 'AbstractNamespace.__getitem__',
  at every name a class body reads and never bound. Shown with worktoy alone:
  `tmp/keep/lent/knot.py`. The road there: 'finally: raised = None' and
  'missing = None'. cutienator mends the second for its own classes
  ('ReadSpace') and the first where it catches the exception itself
  ('CuteSpace._tryOnce'); both can go once worktoy does it.
- P109. Found 2026-12-15, not begun: his word, as the road is a change of
  ClassGenerator. 'a.swap(b)' hands 'b' over as an object Qt may keep, so
  Python never removes the C++ object of 'b' after it: 255 functions 'swap',
  less the few of the classes of P106. Nothing goes wrong but the memory.
  The road: 'self._valueOf(other)' in the place of 'self._addressOf(other)'
  in ClassGenerator, where the argument is the 'other' of 'swap'.
  Recommended: do it with the next change of ClassGenerator. Little is lost
  until then, as Python swaps two names by 'a, b = b, a'.
  Built 2026-12-20 on my recommendation, and struck: FunctionPlan hands the
  other of 'swap' as a value ('_planReference', '_valueOf'), which stays
  Python's own; 256 calls of 255 class files changed by script, each laid out
  as ClassText lays a call (checked: the script lays all 257 as they were,
  before the change; a sample run of QUrl writes the same text).
  QDirListing's, written by hand on 2026-12-12 so that Python removes neither
  listing after a swap (the iterators of each read what the other holds
  then), stays as it was: the script had changed it too, and the suite caught
  it. His word 'undo' changes it.
- P108. Found and struck 2026-12-15, written by hand. A call that converts
  what it is handed, as 'painter.setPen('blue')' or
  'button.setIcon(pixmap)', kept every object of the function that made it
  until Python's collector ran (4 of 16 kinds of call tried, at every call);
  and so did the first use of any cute class in a function. A painter in
  'paintEvent' went on painting after it had returned, and Qt said at every
  repaint that the painter was still active. The exception the first try of
  the call raised, and worktoy's 'KeyError' for a name a class body never
  bound, are let go of now with the frames they hold ('CuteSpace._tryOnce',
  'ReadSpace').
- P107. Found and struck 2026-12-15, written by hand. A QPainter the program
  still held after 'paintEvent' ended the program within 'grab()', or once
  Qt had removed the widget, 3 of 3 times each; so did one that 'begin' put
  on a QImage, where the collector took the image first. Now a painter left
  open on a widget is ended as 'paintEvent' returns or raises
  ('QWidget._paintToTheEnd'), one whose device Qt has removed raises
  RuntimeError ('Ugly.readFrom'), and it is removed before its device. With
  it: a QStylePainter was never removed, and the widget it was made on never
  let go of; and None for a device or a widget ended the program in 8 forms
  of QPainter and QStylePainter, and for the painter of a
  QPainterStateGuard: refused.
- P106. Found and struck 2026-12-15, written by hand. An object of Python
  handed to
  Qt by its address is Python's no more ('CuteMixin._addressOf'), as Qt may
  keep it or remove it. Where Qt only reads it for the call, nobody removes
  it: 'icon.paint(QPainter(image), rect)' leaves 6 KB behind each time, so
  a program that paints icons in its 'paintEvent' grows with every repaint
  (tried: 1000 calls, 6 MB, again and again;
  `tmp/keep/eldritch/effect/painter_case.py`). 'render' of a QWidget was
  mended by hand before ('_lentAddressOf'). Counted by
  `tmp/keep/eldritch/effect/lent_census.py`: 1,980 functions hand over an
  object of one of 913 classes Python removes; 85 of them a QPainter, some
  70 a QStyleOption or one built on it, 64 a QDataStream. Qt keeps none of
  these three, but for the painter of a QPainterStateGuard, which has to
  hold it. An event or an item it may keep.
  Struck by a table of 22 classes of Qt in CuteMixin ('__lent_classes__'),
  which Qt never removes and reads for the call alone; some 360 functions
  hand one over. Beside the three: QByteArray and QString (the 100 KB a
  QBuffer or a QDataStream was made on stayed, whole), QImage
  ('QImageReader.read(image)', 360 KB for a picture of 300 by 300),
  QRegularExpressionMatch (2 KB each search), QOpenGLFramebufferObject
  ('blitFramebuffer', 1 MB each),
  QTextStream, the three of CBOR, QJsonParseError and the small ones Qt
  writes its answer into. Where Qt keeps the address, the object that keeps
  it holds the other, and is removed first: 'QBuffer.setBuffer',
  'QTextStream.setString', a copy of a QDebug, QPainterStateGuard. Two keep
  the old way on purpose, as nobody can tell when Qt is done: a QString
  under a QStringRef, and the one of Qt Designer's promotion dialog.
  Measured: growth 0 in each of 14 trials (`tmp/keep/lent/`).
- P105. Found and struck 2026-12-15, written by hand. 'sourcePixmap' of
  a QGraphicsEffect put on a widget ended the program, 3 of 3 times, when it
  was asked outside of a drawing: Qt reads the painter of the drawing
  without looking ('QWidgetEffectSourcePrivate::pixmap'). Refused since
  then with RuntimeError, which names 'QWidget.grab()'. For an item Qt needs
  no drawing, and gives the picture as before. And the QPoint handed to it
  stayed in memory for good: it is Python's own now. 'draw' of a
  QGraphicsBlurEffect asks for that picture, and is refused the same way; of
  the other three effects of Qt none did.
- P104. Found 2026-12-15, not begun: his word, as it is a change in Signal.
  A signal that hands over a QObject, connected with
  'Qt.ConnectionType.QueuedConnection', calls its function later. Where Qt
  has removed the object by then, the program ends, 3 of 3 times, with
  'Signal(QObject)' of a program and with 'QQuickWindow.closing', whose
  object goes as the signal returns
  (`tmp/keep/eldritch/close/queued_case.py`). C++ hands the function such a
  dead address as well. The road: a second, direct connection that makes the
  cute object as the signal is emitted, so that it is watched; the function
  is then handed one that raises RuntimeError when it is used. Recommended:
  do it. HIS WORD 2026-12-20, about 00:23, for this and every question of
  section 2 of remaining_ledger.md: build what I recommended; he says later,
  once its effects are seen, which to change.
  Built 2026-12-20 on my recommendation (his word of 00:23), and struck. A
  connection Qt may queue ('QueuedConnection', 'AutoConnection') of a signal
  handing over a QObject gets a second, direct one ('Signal._watchQueued'),
  which notes at each emission the cute object of each such QObject, held
  until its call; the queued call takes them in order ('_takeNoted'). Where
  Qt removed the object meanwhile, the function gets that cute object, which
  raises RuntimeError: before, 3 of 3 kinds ended the program (a QObject the
  program named or not, the close event of 'QQuickWindow.closing'). Calls
  pending as the connection ends still get what was noted; the direct
  connection ends at its next call after. An emission over 'AutoConnection'
  costs about 8 us more (67 to 75 us, best of 5 rounds of 2000);
  'DirectConnection' nothing. His word 'like C++' changes it.
- P103. Found 2026-12-15, not begun: his word. A class of a program built
  on QAbstractItemModel whose 'data' gives None, for a role it has nothing
  for, raises "'data' has to give 'QVariant'": it writes 'return QVariant()'
  today. PySide6's own hints have 'data' give Any, and programs written for
  it give None there, as far as I know (not run here). The same holds for
  every function of a program
  Qt wants a QVariant of, as 'headerData'. Taking None is a change in one
  place ('CuteMixin._handBack'); the price is that a forgotten 'return' is
  not told any more. Recommended: take it.
  Built 2026-12-20 on my recommendation, and struck: None given back where Qt
  wants a QVariant, as from 'data', is an empty QVariant
  ('CuteMixin._handBack'). His word 'strict' changes it.
- P102. Found and struck 2026-12-15, written by hand. What Qt hands a
  function of Python as a value, a list or a map is C++'s own and lives for
  the call alone, and a program that kept it read freed memory after: the
  index 'createEditor' is handed, and the index of 'setData', gave numbers
  like -1924694736 for their row, and a kept list of 'mimeData' ended the
  program, 3 of 3 times each (`tmp/keep/value_copies/`). 348 functions in
  140 class files hand something so. Since then, as the call ends, what the
  program keeps of it is the program's own, a copy made by Qt's copy
  constructor; nothing is copied where nothing is kept, and an object that
  was the program's before is left alone ('CuteMixin._settleSides',
  '_standAlone', '_copyToKeep'). An event nobody copies: one that is kept
  raises RuntimeError at its next use ('_endLoan', 'Ugly.endLoan'). Signals
  handed a copy all along. A call of Python by Qt takes about 3% longer
  (134 to 138 microseconds for 'data' behind a proxy). Left as they are, as
  in C++: objects handed by their address that are neither a QObject nor an
  event, as the QPainter of 'paint'; nothing tells how long such a one
  lives.
- P101. Found and struck 2026-12-15, written by hand. OpenGL notes where
  an array begins and reads there as it draws. 'program.setAttributeArray(0,
  [...], 2)' with a list, or with an array nothing else held, drew nothing,
  3 of 3 times each, and so did 'glVertexAttribPointer' (Mesa's software
  OpenGL, `tmp/keep/gl_arrays/array_case.py`). 'QOpenGLContext._keepArray'
  keeps memory of Python for each context, vertex array object and
  attribute until OpenGL is told another place, for 33 functions of 7
  classes. Left as they are, on purpose: 'glSelectBuffer' and
  'glFeedbackBuffer', where OpenGL writes and a program holds the memory to
  read it; and the functions of the older version classes, which take an
  address alone.
- P100. Found and struck 2026-12-15, written by hand. Three more functions
  of Qt go on reading memory they are handed: 'QResource.registerResource'
  with the bytes of a resource file (the program ended 5 of 6 times once
  they were gone), 'QTranslator.load' with the bytes of a translation
  (nothing was translated, 3 of 3) and 'QGlyphRun.setRawData' (other glyphs,
  3 of 3). Trials in `tmp/keep/resource_memory/`. What else takes memory was
  listed (`tmp/keep/image_memory/memory_users.py`) and looked at: the rest
  copies, or cutienator keeps it already.
- P99. Struck 2026-12-15, the same evening: written by hand in
  `_q_image.py`, with two rituals. A QImage made of Python's memory kept
  that memory for as long as it lived itself; 'QImage(image)',
  'QPixmap.fromImage(image)' and the value of a QVariant holding it showed
  garbage after, 3 of 3 times each. The memory is kept now until Qt calls
  the cleanup function of the image, as the last one sharing it goes. A
  picture left in QPixmapCache goes when Python is gone already, so Qt
  calls a function of C++, which calls Python's only while Python runs.
- P98. New 2026-12-15. A QHttpServerResponder a handler was handed, and
  that Python's collector removes after its QHttpServer is gone, ends the
  program: its destructor calls the stream of the request, which went with
  the server. Found as '+' (P97) moved the moment the collector runs: the
  committed code before it does the same with 'gc.collect()' there
  (`tmp/keep/bytes/http_gc.py collect`). The road: where
  `_q_http_server.py` gives the responder its delete ritual, have the
  removal ask first whether the server is gone. HTTP, so it waits with P60.
- P97. Struck 2026-12-15, the same afternoon: written by hand, without
  a ritual, see the Log. As it stood (and 'QString += QString' did not
  work either, against what it says): New 2026-12-15.
  'QByteArray(b"a") + QByteArray(b"b")' and
  'QString("a") + QString("b")' raise TypeError, while '+=' and 'append'
  work. Qt has a plain 'operator+' for both, which its header hides where
  QT_USE_QSTRINGBUILDER is set, as the ritual files are compiled; there
  'a + b' is a QStringBuilder, a class template. The road, by hand: a
  ritual for each class that gives 'QByteArray(a1 + a2)', with '__add__'
  and '__radd__'; bytes and a text then go with it.
- P96. Struck 2026-12-15: mended as the road says, see the Log. As it
  stood: New 2026-12-15, found testing 'QWindow.handle' and older than
  it. A class of a program built on a QObject that writes 'event' anew:

    class Dialog(QDialog):
      def event(self, event):
        return QDialog.event(self, event)

  Once the program lets go of such an object, and nothing of Qt holds
  it, Python has Qt remove it by 'deleteLater()'. Qt then sends it one
  last event of the type 'DeferredDelete', C++ calls the 'event' the
  program wrote, the cute object is gone, and the RuntimeError "Qt
  called 'event' of a 'Dialog' that Python has let go of" comes out of
  whatever runs a ritual next, or is printed as the program ends. A
  QObject, a QWindow and a QDialog each did so; one that writes
  'paintEvent' or 'closeEvent' alone did not. An object the program
  removes by 'deleteLater()' while it holds it is right.
  The road: as Python lets go, 'CuteMixin._letGoOf' takes each function
  of the program back from C++ ('ritual_take_...' with no address sets
  the place empty, and the Cute++ class then runs Qt's own), before
  'deleteLater' is posted. The Ugly has to know which were handed over.
  No ritual is new. Until then the tests remove such an object
  themselves.
- P93. Struck 2026-12-14, the same evening: written by hand and run
  on gcheap, see the Log. As it stood: New 2026-12-14, found writing
  'QtTaskTree.Storage'. The cute
  Forever, Do, Then, Else and GroupItem of QtTaskTree cannot be made
  of a list of items from Python, as C++'s 'Forever { first, second
  }': RitualGenerator wrote the ritual of each constructor taking
  'const GroupItems &', and the class files leave it out ("not
  written on it yet", the list's rituals being by hand since
  2026-12-07), or have the copying constructor alone. Group had the
  same and is written by hand since 2026-12-14.
- P94. Struck 2026-12-14, the same evening: cause found and mended,
  see the Log. As it stood: 'QAnyStringView('%1').arg(ref)', 'ref' a
  QStringRef of 'two', gave ' \\x00' once in 37 runs; cause not
  found.
- P91. Struck 2026-12-14, the same afternoon: linked and run on
  gcheap, 6 of 6. As it stood: New 2026-12-14, with the work on row
  6.
  'QSensorBackend.setReading' is written by hand (11 more rituals, the
  cute function) and neither linked nor run: his PC has no QtSensors.
  Its ritual file compiles here for syntax against the header folder
  (`tmp/scratch/cgsplit/work/headers`), with no access to private
  parts. To strike: a Summon of QtSensors on gcheap, and
  `tests/test_ledger_row6_set_reading.py` there, whose last test runs
  a backend written in Python.
- P92. Struck 2026-12-14, the same evening, on his word "do the
  stubs.": see the Log. As it stood: New 2026-12-14, found
  measuring row 6. 52 stubs in 25 class
  files stand for function templates Qt declares private, its own
  inner steps, as 'QJsonObject.atImpl' and 'QString.removeIf_helper':
  names no program may call in C++ either. They are no gaps, and were
  not there before the full class run of 2026-12-13 (247bfd498). The
  cause: `bin/dev_tooling/_ritual_generator.py`, where it reads the
  members of a class ('kind == FunctionTemplateDecl', line 1302),
  notes every function template as "a template: a pattern and no
  single function" without looking at 'access', which the same loop
  keeps and a plain function is held to. The sorter counts them as
  "Function Templates" (53 printed, 1 a gap), so that line is not row
  6. To mend: that branch leaves out a template under 'private', and
  a class run writes the 25 class files anew. His word (a generator).
- P86. Struck 2026-12-16, by hand, on his word "Fix those five classes": the
  class statements of the 5, and of a sixth, QCanvasPainterItemRenderer (Qt
  builds it on QQuickRhiItemRenderer), found by comparing every cute class
  with every header of Qt (`tmp/keep/eldritch/attached/bases.py`).
  Not looked at: the 6 Qt builds on a QList (QPolygon, QPolygonF,
  QItemSelection, QXmlStreamAttributes, QMqttUserProperties, QNdefMessage),
  which are built on no QList in Python.
  The six files are kept by hand whole: their headings name no tool, so
  ClassGenerator gives them back as they are. As it stood:
  Cause read from the code on 2026-12-14, not run: a cute class
  is built on the cute class of its base in another package only where
  the tree has that package among those its own package needs
  ('ClassGenerator._isMadeBefore', on 'DependencyTree.getNeededParts',
  which 'HeaderFolder.getPartNeeds' reads from Qt's build as "the parts
  Qt names for whoever uses the part"). For these 5 it has not: Qt's
  build names QtQuick, QtWidgets and QtWebChannel for their packages
  only under a condition, as it builds QWaylandQuickItem only where
  Qt Quick is there. To mend: either the needs of a package take in
  those Qt names under a condition (tooling, and the full class run to
  see what else it moves), or the 5 class statements by hand, which
  ClassGenerator has no way to keep yet. His word.
  Seen again 2026-12-16: a 'WebChannel' QML made comes to Python as a
  QWebChannel, as the cute QQmlWebChannel is no QObject: its
  'registeredObjects' is the map of that class, and not the list.
  Found with P63. 5 cute classes are built on
  CuteMixin alone though their class of Qt is built on a class that has
  a cute class, each in another package: QWaylandQuickItem and
  QWaylandQtShellChrome (Qt builds both on QQuickItem),
  QCanvasPainterItem and QCanvasPainterWidget of QtCanvasPainter, and
  QQmlWebChannel of QtWebChannelQuick. So 'isinstance(item,
  QQuickItem)' is False for a QWaylandQuickItem, and it has none of
  the functions of QQuickItem, though its Cute++ class takes them
  over. Counted on the Cute++ classes that take 'QObject::event' over
  (927) against the cute classes built on CuteMixin alone.

## The ledger (2026-12-08 after the finishing class run, stubs_detail_20261207c.tsv; baseline 2026-12-02)

| #  | Missing                                            | Public | Private | Total | Public 12-02 | Total 12-02 | State |
|----|----------------------------------------------------|-------:|--------:|------:|-------------:|------------:|-------|
| 1  | Leans on something Qt's library does not export    |      1 |   2,802 | 2,803 |           19 |       2,818 | open  |
|    | and that has no code to copy                       |        |         |       |              |             |       |
| 2  | Qt's code does not compile copied out of its .cpp  |      2 |   1,131 | 1,133 |           80 |       1,215 | open  |
|    | file                                               |        |         |       |              |             |       |
| 3  | Lists, maps, sets of types not made yet            |     13 |     263 |   276 |          319 |         941 | part  |
| 4  | Smart pointers (QSharedPointer, unique_ptr,        |     19 |     355 |   374 |           84 |         615 | part  |
|    | ...Ptr)                                            |        |         |       |              |             |       |
| 5  | Not exported by Qt's library, and no code of it    |     52 |     524 |   576 |           66 |         593 | open  |
|    | can be copied                                      |        |         |       |              |             |       |
| 6  | Function Templates: a pattern, no single function  |     13 |     294 |   307 |          221 |         516 | open  |
| 7  | Other classes with no cute class yet               |     68 |     248 |   316 |           70 |         333 | open  |
| 8  | Other templates with no cute class (QMatrix3x3,    |      1 |     253 |   254 |           13 |         261 | open  |
|    | ...)                                               |        |         |       |              |             |       |
| 9  | Abstract classes whose abstract methods cannot all |     48 |      61 |   109 |          100 |         223 | open  |
|    | be handed over: no constructor                     |        |         |       |              |             |       |
| 10 | The compiler refuses the ritual as written         |     14 |     167 |   181 |           36 |         213 | open  |
| 11 | Enums with no class to name them, or of a class    |      0 |      42 |    42 |           61 |         206 | part  |
|    | the generator fails to name                        |        |         |       |              |             |       |
| 12 | C++ iterators (stubs that stay say Python's way;   |    105 |      56 |   161 |          150 |         198 | part  |
|    | 25 of them sort as unsorted; 43 steps and reads    |        |         |       |              |             |       |
|    | of iterators Python cannot walk, no stub, counted  |        |         |       |              |             |       |
|    | since 2026-12-06)                                  |        |         |       |              |             |       |
| 13 | QQmlListProperty                                   |      0 |     161 |   161 |           16 |         177 | open  |
| 14 | QBindable (bindable properties)                    |      0 |       0 |     0 |           91 |         169 | done  |
| 15 | Standard-library types (std::string, vector,       |      2 |      86 |    88 |           38 |         131 | open  |
|    | optional)                                          |        |         |       |              |             |       |
| 16 | Methods Qt calls that Python cannot take over:     |     12 |      29 |    41 |           27 |          81 | open  |
|    | cause not recorded                                 |        |         |       |              |             |       |
| 17 | Callbacks (std::function, function types)          |      2 |      21 |    23 |           47 |          74 | open  |
| 18 | Pairs and tuples                                   |      3 |      43 |    46 |           27 |          70 | open  |
| 19 | Raw memory (void *, char *, uchar *)               |      5 |      11 |    16 |           33 |          63 | open  |
| 20 | A number by reference or pointer (int &, qreal *)  |     10 |      10 |    20 |           31 |          56 | open  |
| 21 | QSpan (a view of memory)                           |      0 |      36 |    36 |           19 |          55 | open  |
| 22 | Vulkan handles and lists                           |      6 |       8 |    14 |           45 |          53 | open  |
| 23 | Pointers to pointers, references to pointers       |      1 |      25 |    26 |           15 |          44 | open  |
| 24 | Values moved in (&&)                               |      4 |      61 |    65 |            2 |          36 | open  |
| 25 | Native handles of the system (EGL, GLX, Wayland,   |      1 |       4 |     5 |           20 |          30 | open  |
|    | X11, Windows, macOS, Android)                      |        |         |       |              |             |       |
| 26 | Whole classes with no cute class (stand-ins, in    |      4 |      19 |    23 |            6 |          25 | open  |
|    | classes; 2 made real classes on 2026-12-12)        |        |         |       |              |             |       |
| 27 | Single odd cases (8 operators counted since        |      1 |      12 |    13 |            8 |          17 | open  |
|    | 2026-12-06)                                        |        |         |       |              |             |       |
| 28 | Futures (QFuture, QPromise)                        |      2 |      13 |    15 |            4 |          16 | open  |
| 29 | QDBusReply<T>                                      |      0 |       2 |     2 |           10 |          12 | done  |
| 30 | Conversion operators and '!' (operator int(),      |      2 |      35 |    37 |            - |           - | open  |
|    | operator QPointF(), operator!()): no stub, so not  |        |         |       |              |             |       |
|    | counted before 2026-12-06; operator QVariant()     |        |         |       |              |             |       |
|    | covered by QVariant by hand since 2026-12-06       |        |         |       |              |             |       |
| 31 | A Qt enum where Qt takes 'int' (int role, int      |      0 |       0 |     0 |            - |           - | done  |
|    | alignment): never a gap. The door of CuteSpace     |        |         |       |              |             |       |
|    | hands a member over as its number (since           |        |         |       |              |             |       |
|    | 2026-11-18); counted by mistake on 2026-12-06      |        |         |       |              |             |       |
| 32 | A static overload called through an object         |      1 |       0 |     1 |            - |           - | done  |
|    | (info.exists(path)): worktoy reaches static        |        |         |       |              |             |       |
|    | overloads only through the class where bound ones  |        |         |       |              |             |       |
|    | share the name; not counted before 2026-12-06.     |        |         |       |              |             |       |
|    | ClassText writes a bound twin since 2026-12-07,    |        |         |       |              |             |       |
|    | in the class files since that night; the one left  |        |         |       |              |             |       |
|    | is kept by hand (isAnyOfType)                      |        |         |       |              |             |       |
| 33 | Not a gap, not in the total: a function Qt calls   |      - |       - |     - |            - |           - | not a gap |
|    | itself, or a stub, naming a class Qt keeps out of  |        |         |       |              |             |       |
|    | its public API (QAbstractFormBuilder's Dom*,       |        |         |       |              |             |       |
|    | QtResourceSet, QRhiCommandBuffer); counted apart   |        |         |       |              |             |       |
|    | since 2026-12-12, before in row 16 and others      |        |         |       |              |             |       |
| 34 | Constants of enums with no name of cute classes    |      - |       - |     - |            - |           - | open  |
|    | (QGraphicsItem.UserType, QGraphicsPathItem.Type,   |        |         |       |              |             |       |
|    | QWheelEvent.DefaultDeltasPerStep); counted since   |        |         |       |              |             |       |
|    | 2026-12-12, with '--work'                          |        |         |       |              |             |       |
|    | Total                                              |    392 |   6,772 | 7,164 |        1,658 |       9,241 |       |

Row 14 (QBindable) is done by hand; its count above is what the
sorter still finds by its words (none). Row 24 did not grow: the
sorter was given a wider rule on 2026-12-03 (a '&&' anywhere in the
type, as inside a list); the count of 2026-12-02 sorted by today's
sorter gives 90 (28 public), so the row went 90 -> 65. Row 12: 49 public sort
as iterators and 25 more (reverse iterators and key-value ranges
whose stubs now give Python's way) sort as unsorted; since
2026-12-06 the 43 iterator operators with no stub (see the Log) are
in it too, so the sorter prints 81 public, the row 106. Rows 12, 27
and 30 hold 198 items the 2026-12-02 columns never counted, rows 31
and 32 another 231 (row 31 was a mistake, see the Log of
2026-12-07). After batch 4, and again after the finishing class run of
2026-12-07, the sorter leaves 34 public items unsorted;
they are counted by hand in the rows they belong to: 24 reverse
iterators, ranges and QFuture's iterators in row 12, 4 functions Qt
declares and defines nowhere in row 5, 3 QFuture function templates
over a callable in row 6, QFuture's takeResult and unwrap in row 28,
one odd case in row 27. Not measured, so in no row: two class files of
QtDataVisualization (BarRenderItem, BarRenderSliceItem, private) raise
TypeError at import (see the Log).

## Left out on the four systems (scrolls, 2026-12-08)

What Summon left out of the target files, read from the scrolls of the
full four horsemen run 47950941158 (0c5a4b39d, the finishing class run
of 2026-12-07). Linux, macOS and Intel Mac green, Windows red. Target
files built: Linux 147, macOS 144, Intel Mac 144, Windows 144 (the run
before, 47707590728: 147, 145, 145, 145). Not built: QtWidgets on macOS
and Intel Mac, QtNetwork on Windows (S10, S11, S12); Windows' bridges'
tests then failed, for want of QtNetwork. Rituals left out: Linux 128,
macOS 110, Intel Mac 110, Windows 321 (before: 128, 111, 111, 111);
the rituals of a target file not built are not counted in it. QtCoap,
QtMqtt and QtOpcUa are built on none of the four (no Qt there has
them), so their ritual files are still never compiled. 'part' in a
column: the whole target file of a part was not built there. Counted
apart from the table above, which counts stubs.

| #  | Left out                                         | Linux | macOS | Intel | Windows | State |
|----|--------------------------------------------------|------:|------:|------:|--------:|-------|
| S1 | Method lists of private classes: Qt's library    |   120 |   103 |   103 |      96 | accepted |
|    | exports no 'staticMetaObject'; the first object  |       |       |       |         |       |
|    | gives the list instead (cycle 0)                 |       |       |       |         |       |
| S2 | QPulseAudioDevices.findAudioInputs and           |     - |     - |     - |       - | gone  |
|    | findAudioOutputs (QtMultimedia)                  |       |       |       |         |       |
| S3 | ritual_take_QAxFactory (QtAxServer)              |     - |     - |     - |       - | gone  |
| S4 | Copied code, inline copies after the whole .cpp  |     - |     - |     - |       - | gone  |
|    | copied by hand                                   |       |       |       |         |       |
| S5 | Copied code the compiler refuses (qCbrt,         |     - |     - |     - |       - | gone  |
|    | loadRulesFromFile, q_jp_unicode_conv, ...)       |       |       |       |         |       |
| S6 | The tooling did not keep code taken out of a     |     - |     - |     - |       - | gone  |
|    | ritual file by hand                              |       |       |       |         |       |
| S7 | Functions Qt declares and defines nowhere:       |     7 |     7 |     7 |       7 | accepted |
|    | QQuickTimeLine::sync, QQmlJS::                   |       |       |       |         |       |
|    | LoggerCategoryPrivate == and !=,                 |       |       |       |         |       |
|    | QWindowSystemInterface::handleExtendedKeyEvent   |       |       |       |         |       |
|    | (QInputDevice), QDesignerWidgetItem::            |       |       |       |         |       |
|    | subjectToStretch, ToolBarEventFilter::           |       |       |       |         |       |
|    | withinHandleArea, QQmlSignalNames::              |       |       |       |         |       |
|    | changedHandlerNameToPropertyName(QUtf8StringView)|       |       |       |         |       |
|    | (the seventh, left out since 2026-12-05 and      |       |       |       |         |       |
|    | missed then)                                     |       |       |       |         |       |
| S8 | Rituals RetakeExpert added on 2026-12-06 without |     - |     - |     - |       - | gone  |
|    | the copy of Qt's code they need (Qt's library    |       |       |       |         |       |
|    | does not offer it): QQStyleKitDelegateContainer  |       |       |       |         |       |
|    | delegateStyle and updateImplicitSize,            |       |       |       |         |       |
|    | RenderWidgetHostViewQtDelegateQuickAccessible::  |       |       |       |         |       |
|    | viewAccessible                                   |       |       |       |         |       |
| S9 | ritual_method_list_QBluezConst, written by hand  |     - |     - |     - |       - | gone  |
|    | on 2026-12-06 (QtBluetooth's                     |       |       |       |         |       |
|    | cute_namespace_meta_objects): its header is on   |       |       |       |         |       |
|    | Linux alone, and no library of Qt offers the     |       |       |       |         |       |
|    | meta-object even there; taken out                |       |       |       |         |       |
| S10| QtNetwork's whole target file (Windows):         |     - |     - |     - |   part  | fixed by hand |
|    | q_network_interface_manager.cpp held two lines   |       |       |       |         | 2026-12-08, |
|    | of Qt's code CopyExpert took along with          |       |       |       |         | waits for the |
|    | postProcess, 'QT_IMPL_METATYPE_EXTERN', defining |       |       |       |         | four horsemen |
|    | what Qt's library exports; lld-link refused the  |       |       |       |         |       |
|    | second copy once ritual_meta_type_               |       |       |       |         |       |
|    | QNetworkInterface used Qt's. Lines taken out     |       |       |       |         |       |
| S11| MetaTypeExpert's ritual_meta_type_X needing what |     - |  part |  part |     218 | fenced by hand |
|    | Qt's library there does not export: copies and   |       |       |       |         | 2026-12-08, |
|    | moves of Qt3DRender's GenericState (22 files),   |       |       |       |         | waits for the |
|    | of QtDesigner's MetaEnum (5),                    |       |       |       |         | four horsemen |
|    | QAbstractScrollAreaPrivate (QTableWidgetPrivate);|       |       |       |         |       |
|    | the linker names no ritual, so Summon left each  |       |       |       |         |       |
|    | file out whole (218 rituals), and on macOS the   |       |       |       |         |       |
|    | whole of QtWidgets (S12). Each such ritual is in |       |       |       |         |       |
|    | '#if !defined(Q_OS_WIN)' now, QTableWidget-      |       |       |       |         |       |
|    | Private's also '!defined(Q_OS_DARWIN)'; its      |       |       |       |         |       |
|    | sigil stays                                      |       |       |       |         |       |
| S12| Summon gave up a whole target file where the     |     - |     1 |     1 |       1 | fixed |
|    | linker named the object file on a line Summon    |       |       |       |         | 2026-12-08, |
|    | did not read: lld-link's '>>> defined at x.o',   |       |       |       |         | waits for the |
|    | Apple's 'ld' naming the object file alone        |       |       |       |         | four horsemen |
|    | (Exorcist.readLinkerRefusal reads both now)      |       |       |       |         |       |
| S13| ritual_own_..._QRhiGles2::beginOffscreenFrame    |     1 |     - |     - |       - | open  |
|    | (QtGui, the words of 2026-12-07): Linux's QtGui  |       |       |       |         |       |
|    | does not export it                               |       |       |       |         |       |

Also on macOS and Intel Mac, nothing left out by it: QtBluetooth's
common header and one include of q_bluetooth_service_info.cpp
(qbluetoothserviceinfo_p.h, which includes 'darwin/btraii_p.h', a header
Qt does not install) are dropped; the file compiles without it.

## One example of each (public)

1. `void QCanvasCustomBrush::detach()`
2. `void QCborStreamReader::preparse()`
3. `QVector<float> QMorphingAnimation::getWeights(int)`
4. `void QAbstractAspect::scheduleSingleShotJob(const QAspectJobPtr &)`
5. `QGeometryFactoryPtr QGeometryView::geometryFactory() const`
6. `QAbstractAspect::registerBackendType`
7. `void QCoapMessage::setType(const Type &)`
8. `QMatrix3x3 QAbstractSpriteSheet::textureTransform() const`
9. `QAbstractTextureImage::QAbstractTextureImage(QNode *parent)`
10. `Qt3DInput::QMouseEvent::QMouseEvent(const ::QMouseEvent &)`
11. `QCborSimpleType QCborStreamReader::toSimpleType() const`,
    `QFile::Permissions QFileInfo::permissions() const`
12. `const_reverse_iterator QAnimationClipData::crbegin() const`
13. `QQmlListProperty<QObject> QAbstractSeries::seriesChildren()`
14. `QBindable<int> QAbstractAnimation::bindableCurrentLoop() const`
15. `std::string QByteArray::toStdString() const`
16. `int QCommonListViewBase::verticalScrollToValue(int,
    QListView::ScrollHint, bool, bool, const QRect &, const QRect &)`
17. `void QProcess::setChildProcessModifier(const std::function<void ()> &)`
18. `QPair<qreal, qreal> QXYSeries::bestFitLineEquation(bool &ok) const`
19. `uchar *QFileDevice::map(qint64, qint64, MemoryMapFlags)`
20. `int &QPoint::rx()`
21. `QSpan<const QRect> QRegion::rects() const`
22. `VkResult QPlatformVulkanInstance::errorCode() const`
23. `void QAbstractConcatenable::convertFromAscii(char, QChar *&out)`
24. `void QNativeIpcKey::move_internal(QNativeIpcKey &&)`
25. `wl_display *QWaylandApplication::display() const`
26. `QtGui/_q_t_f_t_vector_.py` (QT_FT_Vector_), `QtTaskTree` classes
27. `QBitArray QBitArray::inverted_inplace()` (only on a value about to be
    thrown away), `QMessageLogger::noDebug(const char *, ...)`
28. `QFuture<QStringList> QHelpEngineCore::requestIndex(const QString &)`
29. `QDBusReply<QString> QDBusConnectionInterface::serviceOwner(...)`

## Known limits of the sorting (check before working a gap category)

- The gap categories are a first pass by the words of the reasons and the
  types. Before a gap category is worked, its items are looked at and the
  real cause named (his rule: say WHAT the problem is, and if it is
  one of our own assumptions, change that).
- Gap category 7 holds some enums and flags the generator fails to name, as
  `QCoapMessage::Type` and `QChartView::RubberBands`: they belong to
  gap category 11 once checked.
- Gap category 16: the class file does not say why a function Qt calls is left
  out; the generator's `_planCallback` knows. To be asked of it.
- Gap categories 12 and 14 have a Python way already (iterating a class with
  'at' and 'size'; a property's getter and setter); whether they stay
  stubs is his call.
- Gap categories 1, 2, 5 are mostly private classes: code Qt keeps in its
  libraries without a name. The road is copying from Qt's source
  (CopyExpert), his rule "supply virtuals, never drop".

## The procedure

Set up 2026-12-02 on his word: "stop everything, and begin setting up a
systematic procedure for fixing the remaining items".

Work goes in CYCLES. One cycle takes several gap categories from open to done.
Nothing runs on gcloud outside the gcloud step of a cycle, and no
cycle starts before the one before it is committed.

### 1. Triage (here, no gcloud, once for all gap categories, then kept current)

For every gap category of the table, written into the "Triage" section below:

- the real cause, in Python terms, from looking at its items (not from
  the words of the reasons alone);
- the fix, one of: RITUALGENERATOR (named by its expert, as
  CuteClassExpert), CLASSGENERATOR (ClassGenerator or ClassText), HAND (fewer
  than about 100 items: by hand, recorded in by_hand.txt), DECISION
  (his: a design question, written as one question with the options),
  NONE (stays a stub, with why);
- its samples: a few classes whose items it fixes, to check it by.

The DECISION questions go to him together, in one message.

### 2. Plan a cycle (here)

He picks the gap categories of the next cycle from the triaged ones. The cycle is
written in the "Cycles" section below: number, gap categories, what is expected
to change, before it starts.

### 3. Fix (here, no gcloud)

The fixes of the cycle's gap categories are made in bin/dev_tooling and by hand.
Each is checked here on one core where it can be (unit tests, the
cute tests, a check script in tmp/keep/example).

### 4. The gcloud step (one per cycle, announced to him first)

Announced in the chat and to him by name: "cycle N on gcloud: samples,
class run, build, checks, about 2 hours". In this order, each stopping
the cycle when it fails:

1. samples: the sample classes of each gap category written with the new
   tooling (smoke runs, minutes), their items checked gone;
2. the full class run with retake (about 65 minutes);
3. every module imported (2 minutes);
4. the Linux build of every part (15 to 35 minutes);
5. the checks: cute tests, hand check, example checks, and each
   check script of the cycle (as dbus_check.py).

Then everything is brought back and the VM stopped. A failure is fixed
here and the gcloud step run again from where it failed.

### 5. Close the cycle

- measure again (the two commands above), write the new numbers into
  the table and the State of each gap category;
- a line in the Log: the cycle, its gap categories, before and after;
- the commit message, for him to commit;
- after his commit: he dispatches the four horsemen once, for the
  cycle; their scrolls are read before the next cycle's gcloud step.

### Rules kept from before

- Say what a problem is in Python terms, and where it is one of our
  own assumptions, change that.
- Quick checks here on one core; compiles, summons, class runs on
  gcloud only in step 4.

## Triage

- Gap category 4, smart pointers (his go 2026-12-06; 575 items by
  the sorter of today, 79 public). In Python every name already is
  what a smart pointer is in C++ (his own words: "in Python we have
  only pointers"), so a smart pointer to an object of a cute class is
  the cute object itself. Real causes, in groups:
  (a) QSharedPointer / std::shared_ptr / QWeakPointer / std::unique_ptr
      / QPointer to a class with a cute class, also under a second name
      (Qt3D's QAspectJobPtr, QTextureImageDataPtr): HeldValueExpert held
      them whole, and FunctionPlan had nothing for a held value. Fix:
      RITUALGENERATOR (new SmartPointerExpert, 2026-12-06) with
      CLASSGENERATOR (FunctionPlan._planSmart/_planGivenSmart, ClassText)
      and the runtime (CuteMixin._cuteShared, _sharedOf, _cuteTaken):
      a shared pointer given is the object, which holds a copy of the
      pointer as long as it lives; taken, the copy it holds is passed,
      or for an object Python owns alone a first one is made, which
      takes it over; a unique pointer given by value hands its object
      to Python, taken hands it to Qt. Most of the 575 (QQmlJSScope's
      ConstPtr, QQmlDataBlob::Ptr: QDeferredSharedPointer,
      QQmlRefPointer) are other smart pointers of Qt's own and private:
      not yet.
  (b) Qt's pointers to its own data ('data_ptr()', 'd()':
      QArrayDataPointer, QSharedDataPointer,
      QExplicitlySharedDataPointer, about 15 public): NONE, the
      inside of a class, nothing for Python.
  (c) A pointer to an object it may not change
      ('QSharedPointer<const QQmlJSScope>'), lists and maps of smart
      pointers, a unique pointer with its own deleter: not yet.
- Gap category 12, C++ iterators (his pick 2026-12-05; 194 items in
  stubs_detail_20261204c.tsv, 150 public, 21 public classes). Real
  causes, in three groups:
  (a) about 85: the iterator HAS a cute class already, with rituals
      built on all four systems (QCborMap.Iterator and .ConstIterator,
      QCborArray's, QAssociativeConstIterator, QSequentialIterator,
      QtMetaContainerPrivate's, QDirListing.const_iterator,
      QDomNodeList.It, ...), and the functions giving it have rituals
      too (QCborMap begin/end/find/insert/erase). The stub comes from
      FunctionPlan: it looks up the second name the class gives the
      iterator ('QCborMap::iterator' is 'typedef Iterator iterator',
      'QAssociativeIterable::const_iterator' a 'using') without
      following it to the class, and then refuses everything named
      '...iterator' (_findHeldReason). So QCborMap.insert(key, value)
      is a stub only because it gives back an iterator. Done by hand in
      the public files (2026-12-05). The cause, found with clang's own
      record: 'typedef Iterator iterator' is recorded as 'Iterator' alone,
      as written, so the second name led to no class. Fixed in the
      tooling 2026-12-05 (his order): RitualGenerator._findInScope looks
      the type up from inside the scope of the second name, innermost
      first, as C++ does; takes effect at the next class run. Not
      covered: QAssociativeIterable's and QSequentialIterable's
      const_iterator are QTaggedIterator<...>, a class template, and
      QDirListing::const_iterator cannot be copied (done by hand).
  (b) about 60: rbegin/rend/crbegin/crend and the iterators of text
      and bytes: 'std::reverse_iterator<...>' or a plain pointer
      ('QString::iterator' is 'QChar *'). No C++ class to give a cute
      class. DECISION: give each class '__reversed__' (and '__iter__'
      where missing) and keep the functions as stubs saying so, or make
      cute classes of std::reverse_iterator specializations.
  (c) 16: key_value_iterator and asKeyValueRange (QKeyValueIterator<>,
      QtPrivate::QKeyValueRange<>, class templates): same DECISION as
      (b), the Python way being pairs of key and value.
  (d) about 30, private (QV4, QmlIR::PoolList, std::vector and
      QMultiHash iterators of private classes, sortedInsertionIterator):
      NONE for now.

## Cycles

- Cycle 0 (begun before the procedure, NOT VERIFIED, unstaged): gap
  category 16 part and the D-Bus findings. Option A ('qt_metacall'
  alone) was replaced the same day, on his go "Do Qt's own route", by
  one extra method list for each Python class: the Cute++ class of
  every QObject (2,089 ritual files, CuteClassExpert.writeClassMeta,
  put in by tmp/keep/finish/gen/class_meta.py) answers 'metaObject()'
  with the list of its Python class and emits a signal of it called by
  index; the hand ritual file cute_slot_object makes the lists
  (ritual_cute_class_meta) and hands them over
  (ritual_cute_set_class_meta); MetaCute makes the list AS THE CLASS
  IS MADE (Signal.settleClass), a subclass's on its parent's, as moc
  does, on Qt's method list from a new ritual of each QObject,
  ritual_method_list_X (CuteClassExpert.planMethodList; 2,088 files
  given it by tmp/keep/finish/gen/method_list.py). The per-object
  CuteDynamicMetaObject is gone. Check: tests/test_cute_signal.py
  (test_one_list_for_each_class) and tmp/keep/example/dbus_check.py
  (before: 10 of 13; 2b expected to pass after; 2a, a Python method as
  a D-Bus slot, still fails: slots are not in the lists yet). Nothing
  built yet: needs the gcloud step of cycle 1.

- Cycle 1, gap category 3, part (his order 2026-12-02 "start with
  fucking QSet then"; NOT BUILT, unstaged): QSet<T> as a kind of list.
  RitualGenerator: ListExpert knows 'QSet<...>' (container 'QSet', tag
  'QSet_<T>', rituals 'ritual_qset_ROLE_T': make, add (insert), size,
  at (std::next), drop; RitualFileExpert includes qset.h). ClassGenerator
  and ClassText name it 'QSet[T]', 'QSet[str]', 'QSet[int]' and write
  'QSet.createKind' at the end of the element's class file. By hand:
  QtCore/_q_set.py (cute QSet: len, for, in, insert; made of a set,
  frozenset, list or tuple), q_set_of_numbers.cpp and q_set_of_text.cpp
  (by_hand.txt), tests/test_cute_q_set.py (8 tests, made-up rituals, OK
  here on one core). 75 stub lines name a QSet; most elements are cute
  classes, text or numbers. Needs: a RitualGenerator + ClassGenerator
  run, then build and tests, in the cycle's gcloud step.

- Cycle 1, gap category 3, the 328 functions Qt calls with a list
  (his "go" 2026-12-02; NOT BUILT, unstaged): a Python override may now
  take and give a list or set. ListExpert.handOver/handBack (by the
  address of the C++ list; a list given by reference, as 'const
  QStringList &', is still refused); ClassGenerator.findHandedWhere
  writes where the kind is ('QList|QtCore:QUrl', 'QList|text',
  'QSet|number:quint32'); CuteMixin._findListKind, _cuteOfHanded and
  _handBack take 'list', and a list, tuple, set or frozenset of Python
  is taken back too. Test: test_lists_handed_over_and_back (47 of 47
  CuteMixin + QSet tests OK here on one core). Of the 328: 243 pass a
  list by value or const & and close where the kind exists and nothing
  else blocks; 33 are maps (MapExpert has no handOver yet), 12 a list
  to fill (non-const &), 2 give a list by reference, 21+ misfiled
  QByteArray. Needs the generator run of the cycle's gcloud step.

- Cycle 1, more (his "more more more!" 2026-12-02; NOT BUILT, unstaged;
  the generator parts need the cycle's gcloud run to be seen at all):
  - Maps handed to and from a Python override (33 of gap category 3):
    MapExpert.handOver/handBack, ClassGenerator._findMapWhere
    ('QMap|str|QtCore:QVariant'), CuteMixin._findMapKind; a dict is
    taken back too. Test test_maps_handed_over_and_back.
  - A list, set or map Qt takes to change ('QStringList &result'):
    FunctionPlan._planFilled, kind 'filled': passed by its C++ list,
    given back after the result as Qt left it (as 'QString &' is), so
    a list of Python works too. Was "names 'QStringList', which has no
    cute class yet" (the reason was wrong).
  - Gap category 11, enums at the top of a part, inside no class or
    namespace (48 enums, ~130 items: QtMsgType, QCborTag, QDtlsError,
    QSSG*): new TopEnumGenerator writes PART/_top_enums.py, which
    PackageGenerator lists ('from cutienator.QtCore import QtMsgType',
    as PySide6); CuteName.findEnumEntry/findWhere name them.
  - Names a class has from a base, as 'QFile::FileTime' for Qt's
    'QFileDevice::FileTime' (~19 items):
    RitualGenerator._followAliases asks _findInheritedName.

## Log

- 2026-12-22, 08:10: P197 built, by hand: how a program draws into a 3D
  scene. 24 new files in the packages, 4 new ritual files (127 rituals), 14
  rituals more in 6 ritual files, 7 class files edited, and in the core a
  member without a name that is kept only while it is used ('passing=True').
  Summoned on gcheap: QtQuick3D, QtQuick3DRuntimeRender and QtQuick3DUtils,
  nothing left out. Qt's own examples 'stenciloutline3d' and 'rhirendering'
  written in Python draw real pixels by software Vulkan. 35 cases, each a
  program of its own, none ends the program
  (tmp/keep/eldritch/extensions/cases.py); 100 rounds of 5 extensions made
  and removed leave nothing behind. New test:
  test_ledger_p197_render_extensions (14 tests);
  test_gaps_20261212_small_parts said a program could not write
  'updateSpatialNode', and says now that it can. The suite on gcheap: 289 of
  297 test files passed. Three of the other eight were set right and pass;
  the other five are known to fail on that machine, and pass here. The test
  of every class, on the three packages: 27 classes, none ends the program.
  The 5 example checks OK.

- 2026-12-22, 00:20: P191 and P192 built, and P193 to P196 found on the way
  and built, all by hand, in class files and the core: no ritual file is
  changed, so no Summon. 64 class files (45 of them for 'clone' alone), two
  new ones (QMutexLocker, QSqlRelationalDelegate), 5 files of the core. New
  tests: test_ledger_event_types (19 tests), test_ledger_p192_nothing_there
  (6), test_ledger_p194_with_blocks (7), test_ledger_p196_relational_delegate
  (4). A new event that is sent takes 86 microseconds, 73 before. The suite
  on his PC, 18m37s: 295 of 296 test files pass; the other,
  test_ledger_eldritch_window, handed a window a plain 'QEvent(Enter)',
  which is refused now, and passes with a QEnterEvent. The 5 example checks
  OK. The test of every class, on the 61 class files changed or new: 288
  functions of 72 classes, none ends the program or hangs.

- 2026-12-21, 23:32: QPostEventList and QPostEvent (private header
  'qthread_p.h'), which Qt hands 'QCoreApplication.compressEvent' (his order
  of 2026-12-14, no word needed), so a class of a program built on
  QCoreApplication, QGuiApplication or QApplication writes 'compressEvent'
  anew; '__virtual_left_out__' of QCoreApplication is gone. Two class files,
  a ritual file, and the three ritual files of the applications by hand. Qt
  asks with the lock of its list closed: anything posted then, as the
  'deleteLater' of a QObject Python's collector finds, would wait for ever.
  So the lock is open while Python runs ('CuteOpenPosts'), and what may have
  changed is looked at before Qt goes on: the event dropped by Qt's own, the
  receiver gone or in another thread, the list itself. An event Qt posted
  comes as a new QEvent of its type; one of the program as itself. Found and
  built on the way: P190. Found: P191. In the core, '_cuteAt' makes a new
  cute object where the one that stood there is being let go of right now.
  Summon of QtCore, QtGui and QtWidgets on gcheap, on his word "Do it on
  gcheap instead": 858 of 858 ritual files, no ritual lost. Test
  tests/test_ledger_posted_events.py, 17 tests OK;
  test_gaps_20261212_core1 no longer wants 'compressEvent' left out. The
  suite on gcheap: 292 test files, 282 pass; each of the other 10 passes on
  his PC: 3 need the QtDesigner target file of today, which gcheap has not;
  one wanted the old 'postEvent' and is changed; 6 fail on gcheap with the
  committed code as well (fonts, WebEngine, memory). The 5 example checks
  OK. The test of every class, for the four packages changed, finds what it
  finds with the committed code, and the two new classes; P192 came of it.

- 2026-12-21, 10:35: QResourceBuilder and QTextBuilder of Qt Designer
  (private headers 'resourcebuilder_p.h' and 'textbuilder_p.h'), which a
  program makes and QAbstractFormBuilder's 'resourceBuilder' and
  'textBuilder' hand out (his order of 2026-12-14, no word needed). This
  sets right the Log of 02:48, which counted them private: a class of a
  program built on QFormBuilder is handed them, and a program can make
  one. A class file and a ritual file each, by hand, with a Cute++ class:
  a class of a program writes anew 'loadResource', 'toNativeValue',
  'saveResource', 'isResourceProperty', 'isResourceType', 'loadText',
  'saveText', and Qt calls them as 'load' and 'save' run (a DomProperty
  Qt hands is lent for the call; the one 'saveResource' or 'saveText'
  gives is Qt's, None says none). The four functions of
  QAbstractFormBuilder giving and taking them, the last it lacked but for
  the 4 Qt deletes and the private 'toolbarAreaFromDOMAttributes', are
  written: Qt deletes the builder it held, whose cute object ends
  (RuntimeError), and owns the one handed, which the form builder holds,
  so that a builder of a program nothing else names is still there as Qt
  calls it (P189 by hand, his word of 2026-12-20); None and one another
  form builder holds (deleted twice) are refused. Found on the way, a
  fault of my Dom classes of 590a51615: 'take...' of a DomProperty, a
  DomBrush or a DomLayoutItem leaves the kind naming the child it took,
  Qt reads that child without looking, and Qt's 'clear' that would mend
  it is private; 'loadText' of one ended the program (1 of 1, signal 11).
  Now such a node is noted as it loses its child, and every cute function
  handing Qt a Dom object (68 calls in 58 functions of the form builders
  and two interfaces, besides the new ones) refuses one holding it first
  (_dom_children.domCheckWhole, ValueError); out of a Dom object Qt lent
  for a call, that child is not taken. Summon of QtDesigner: 101 of 101
  ritual files, 2,121 rituals (2,087 before), none lost. Test
  tests/test_ledger_form_builder_resource_text.py, 6 tests OK; 11 other
  test files of QtDesigner and of by_hand.txt OK.

- 2026-12-21, 05:47: the functions giving or taking a Dom class, after
  the Dom classes (his order of 2026-12-14, no word needed): every one of
  QAbstractFormBuilder, QFormBuilder, QDesignerExtraInfoExtension,
  QDesignerFormWindowToolInterface and QDesignerDnDItemInterface, written
  by hand; '__virtual_left_out__' of the four first is gone. A class of a
  program writes anew each function Qt calls (30 of QAbstractFormBuilder,
  as 'create', 'createDom', 'computeProperties', 'layoutInfo'): a Dom
  object Qt hands it is lent for that call alone, as Qt deletes the form
  it read when 'load' ends, so what the program keeps of it, and what it
  read of it, raises RuntimeError after (CuteMixin._settleSides, with Qt
  copying none; _dom_children.domAdopt for what the program put in it);
  one it gives back is Qt's from then on and its use ends
  (_dom_children.domHandBack), refused before Qt where it is None and Qt
  reads it without looking (the window 'save' writes), of another class,
  not the program's own (one Qt lent, one in a tree: deleted twice), or
  the same one twice in a list. 'domUi' of a drag item gives the
  program's own DomUI, which it keeps. The 27 protected helpers of
  QAbstractFormBuilder taking or giving a Dom class (load...ExtraInfo,
  save...ExtraInfo, toVariant, propertyMap, setupBrush, setPixmapProperty,
  ...) have rituals of their own ('ritual_cute_q_abstract_form_builder_
  ...'). In the core, '__virtual_turns__' may name a function for one key
  C++ knows a function of Qt by: Qt's six 'createDom' each want another
  class back. Qt asks 'createDom' apart for an item of a layout, a layout
  and a spacer: the item is handed as a QLayoutItem and no more, as in
  C++; a program writing one for a QLayoutItem writes those for a QLayout
  and a QSpacerItem before it (the class docstring says why). Summon of
  QtDesigner: 99 of 99 ritual files, 2,087 rituals (2,044 before), none
  lost. Test tests/test_ledger_form_builder_dom.py, 7 tests OK;
  test_gaps_20261212_designer (two tests checked the refusals, now
  taken) and test_integrate_20261212_other1 (a stand-in of
  _createTakenCall) brought up to date. Not written yet: QResourceBuilder
  and QTextBuilder, which 'resourceBuilder' and 'textBuilder' give.

- 2026-12-21, 04:09: his word "script": the Dom classes of Qt Designer's
  private header 'ui4_p.h' written by a one-off script
  (tmp/keep/eldritch/dom/dom_script.py, no tool of the dev tooling) that
  reads the header: 58 classes (not 116, as I told him: my count took each
  name twice), 1,048 functions besides a constructor and a destructor
  each, a class file and a ritual file each, 1,202 rituals ('ritual_cute_
  dom_...'). Their children are kept by QtDesigner/_dom_children.py,
  written by hand: a child handed out lives inside its parent and holds it
  alive; one Qt deletes (a setter replacing it, 'clear...', 'read' anew, a
  DomProperty, DomBrush or DomLayoutItem given another kind of element) is
  emptied first, so using it raises RuntimeError naming why; 'take...'
  gives it to the program. Refused before Qt, where Qt's own code
  (ui4.cpp) ends the program at 'write' or deletes twice: None for a child
  (Qt notes the element as there and 'write' reads through no object);
  'take...' of an element not there (Qt flips its note with '^=', the
  same); a child of another tree, the same child twice in a list, a tree
  put inside itself. As in C++, a list setter leaves the children it
  replaces undeleted. Summon of QtDesigner on his PC: 99 of 99 ritual
  files, 2,044 rituals (842 before). Test tests/test_ledger_dom_classes.py
  (5): a form read and written back, children emptied, take and give,
  the refusals, a child holding its parent; the 6 other test files of
  QtDesigner pass. Next, by hand, no word needed: the functions of
  QAbstractFormBuilder and QFormBuilder that give or take Dom objects (the
  2026-12-08 course dropped them), so that QFormBuilder hands them out, as
  objects lent for the call where Qt deletes the tree after 'load'.
- 2026-12-21, 03:20: QPdfLink and QPdfSelection on his PC. Their ritual
  files read QtPdf's private headers, which Summon looked for under the
  version of Qt ('QtPdf/6.12.0/QtPdf/private'); his PC keeps them under
  QtPdf's own version, 6.140.0, the version of Qt WebEngine and QtPdf that
  go with Qt 6.12.0, so the code taken from their source is of the same
  release (the note of 2026-12-14, "not forced", had taken 6.140.0 for
  another release). 'System.getPrivateFolders' (and MacOS's) now take the
  one folder of a version a part has where it has none of Qt's version
  ('System._findPartVersion'); test 'test_private_folders_of_a_part_of_
  its_own_version'. Summon of QtPdf on his PC: 206 of 206 rituals (165
  before), nothing left out. QtPdfQuick, QtPdfWidgets and the three parts
  of Qt WebEngine keep their headers the same way and had left nothing
  out. The tests of QtPdf now run whole on his PC: the marks of a search
  dot for dot as Qt draws them (tests/test_ledger_qtpdf_draw.py; its
  second place scrolled to moved from 300, where no result is in view, to
  560), and 'getSelectionAtIndex' (tests/test_ledger_qtpdf_guards.py).
- 2026-12-21, 02:48 (set right 03:40, on his "I am sure I have decided
  what happens to private objects"): P95's last step. His definition
  decides, never the header (CLAUDE.md), and his order of 2026-12-14
  says an eldritch class is written by hand without asking. A survey of
  the headers in /usr/include/qt6's part folders
  (tmp/keep/eldritch/private_named/survey.py, survey.txt): 1,047 names
  declared there and defined in no such header; 340 named in a line of a
  function; 253 of them Qt's d pointers ('XPrivate', ruling (b)); of the
  87 left: eldritch, a program is handed them today, to be written:
  QSSGRenderGraphObject ('QQuick3DObject.updateSpatialNode', protected),
  QPostEventList ('QCoreApplication.compressEvent', protected), the Dom
  classes of ui4_p.h (116; about 20 handed out by QAbstractFormBuilder's
  protected functions and QFormBuilder's, the rest through them);
  to be looked at for their access: QQuickGraphsBars, Scatter, Surface,
  QPlatformAudioInput, Output, BufferInput, QOpenGLTextureHelper.
  Private, no program is ever handed one: QtResourceSet, QtResourceModel,
  QtGradientManager, QDesignerDialogGuiInterface, QDesignerIntrospection
  Interface, QDesignerPluginManager, QResourceBuilder, QTextBuilder (Qt
  Designer's own form editor alone hands them out, and QDesignerComponents
  is a stand-in in cutienator), QGeoMappingManagerEngine (a plugin's),
  QJSList and QQmlV4Function (code Qt's QML compilers write), the
  internals of Qt WebEngine and of QML that only private constructors and
  Qt's own code take. Nothing to write: QQuickAnchors, QQuickItemLayer,
  QQuickPalette reach Python as the QObject they are built on. Not Qt's:
  the handles of Wayland, xcb, Android, OpenCL, sockets. Deferred by his
  word: QTestTable, QWaylandIntegration, QPlatformOpenGLContext, HTTP.
  PySide6 6.12 has none of them.
- 2026-12-21, 02:07: his word "reach" to my question of 01:54. The zoom
  of a QPdfView is refused (ValueError) where the pages of its document,
  one under another as Qt places them, would reach past 134,217,727 dots
  (2 ** 31 - 1, over 16: Qt counts where each page lies in whole numbers
  of 32 bits, and the drawing of 01:34 draws pages that far), down or
  across; the ceiling of 654 MB a page drawn whole is gone from
  'setZoomFactor'. Two pages of 300 x 200 points: zoom 1000, refused
  before, is taken and drawn (the whole program 153 MB at most); the most
  is 251,658. 'jump' (both) and 'update' of the view's QPdfPageNavigator
  ask the same of the view first: Qt hands their zoom to the view's
  'setZoomFactor' in C++, past Python. By hand
  (tmp/keep/qtpdf_draw/reach_edits.py, two lines in by_hand.txt); test
  'test_zoom_of_a_view' of tests/test_ledger_qtpdf_guards.py. Left as it
  is: a document set or loaded after the zoom is not measured (pages past
  the reach are then left undrawn, nothing fills memory), and 'back' and
  'forward' replay zooms 'jump' and 'update' took.
- 2026-12-21, 01:34: his word "draw" to my question of 2026-12-20, 06:30
  (after his "it should not be 54MB"). A QPdfView Python makes draws only
  what lies of each page on the screen, by Qt's public
  'QPdfDocument::render' with a clip, and keeps one picture of the
  screen (8 MB at 1920 x 1080 dots), which it moves while scrolling,
  drawing only the strip coming into view; Qt's QPdfView drew each page
  shown whole at the zoom and kept the last 21 (qpdfview.cpp lines 209,
  681). Where the pages lie is worked out as Qt's
  'calculateDocumentLayout' does (lines 234-307), the marks of a search
  as its 'paintEvent' draws them (706-728), all from public functions.
  Qt's 'render' with a clip scales the page by the clip's 'right() -
  left()', one dot short of its width (qpdfdocument.cpp 949-971): drawn
  as Qt means it, 4,969 of 720,000 bytes of a strip came out wrong; the
  clip is given one dot wider and higher. By hand in the Cute++ class
  CuteQPdfView (tmp/keep/qtpdf_draw/edits.py, a line in by_hand.txt);
  Summon of QtPdfWidgets on his PC, the same 65 rituals. Test
  tests/test_ledger_qtpdf_draw.py: what the view shows is each page
  drawn whole, dot for dot (no byte off by more than 1 of 255), at 12
  places scrolled to, in the three ways of zooming and both of showing
  pages, with a Python class drawing over it; scrolling through three
  pages of A4 at zoom 4.0 in a view of 1000 x 800 dots, the program took
  3 MB more (on the old target file 160 MB more). The marks of a search
  are compared dot for dot only where QPdfLink can be read from Python
  (not on his PC, where QtPdf is of another version than Qt). Left open
  then, settled at 02:07: the zoom refusal of a608fa891 (a page drawn
  whole over 654 MB) no longer guarded memory, Qt still works out each
  page's whole size in dots at the zoom, as an int, and
  'QPdfPageNavigator.jump' hands its zoom to the view in C++.
- 2026-12-20, 06:22: his word "Make it Eldritch" to my question of 05:36,
  on two constructors of Qt that take the address of Qt's own private
  object as a number, where any number crashed the program.
  QCollatorSortKey is eldritch ('QCollator.sortKey' and 'defaultSortKey'
  hand keys out); 'copy.copy' of a key still makes one, by the ritual of
  Qt's copy constructor, as calling the class is refused. QHelpEngineCore
  stays public (a program makes one from a collection file): its
  protected constructor taking 'QHelpEngineCorePrivate *' is taken out,
  and 'QHelpEngineCore(12345, parent)' raises DispatchException, a
  TypeError. Both by hand (tmp/keep/eldritch/address_ctors/edits.py, two
  lines in by_hand.txt). Test tests/test_ledger_address_constructors.py:
  on the old files 2 of 3 fail and the program then crashes; on the new,
  3 OK. Still open of 05:36: QPdfView draws each page whole at the zoom
  (Qt's qpdfview.cpp line 681) and keeps 21 (an A4 page at 400 %, 54 MB);
  his word: "it should not be 54MB". Seen beside it: 'copy.copy' of a
  QTextItem or a QPaintEngineState raises EldritchError, as their
  '__copy__' calls the class; the refusal is right, its words are not:
  Qt's copy of one keeps only the outer part, and its functions read
  the larger object of Qt's behind it ('QPaintEngineState::pen' reads
  QPainterState, qpainter.cpp line 7785), past the copy.
- 2026-12-20, 05:04: Qt WebEngine guarded the same way, its code (6.12)
  and Chromium's under it read for every function taking a number or a
  size. Refused before Qt now: a world of scripts above 255 in every
  function taking one (Qt's words say "Must be between 0 and 256", but a
  script keeps its world in 8 bits: 256 became 0, the page's own world,
  on his PC; Chromium's process of the page refuses one from 2 ** 29 up
  for 'runJavaScript'); an item of a
  history that is not valid in 'QWebEngineHistory.goToItem' (Chromium's
  GoToIndex CHECKs the place and ended the program: 'goToItem(backItem())'
  with nothing before); a size of icon below 0 or over 1024 dots a side in
  'requestIconForPageURL' and 'requestIconForIconURL' (Chromium makes the
  icon into a picture of exactly that size first: 50000 would be 10 GB).
  QWebEngineDownloadRequest is eldritch: its one constructor took the
  address of Qt's private object as a number. Safe as they are, by their
  code: the zoom (Chromium keeps it within its range), 'backItems',
  'forwardItems', 'itemAt', 'goBackOrForward', the history models, the
  choice of a client certificate. Found beside it, the same flaw in
  QtCore's QCollatorSortKey and QtHelp's QHelpEngineCore (a constructor
  taking the address of Qt's private object as a number): not changed,
  for his word. Eight class files by hand,
  tests/test_ledger_webengine_guards.py and one test more in
  tests/test_ledger_eldritch_web_view.py.
- 2026-12-20, 04:53: QtPdf guarded where its code crashes or fills memory
  for a number or a size, every class of QtPdf and QtPdfWidgets read in
  Qt's code (6.12) and PDFium's where Qt hands it on. Measured first, in
  one program: Python and cutienator 40 MB, Qt up 124, a PDF made by
  QPdfWriter 173 (QtGui's fonts, not QtPdf), QtPdf started 180, a PDF of
  2 or of 100 pages loaded 180; each page drawn at screen size is a
  picture of 3.4 MB while it is kept, and nothing stays: 100 pages drawn
  one by one, 182. Refused before Qt now: a picture of a page over 654 MB,
  a Legal page at 1200 dots per inch, as a page is printed ('render',
  'QPdfPageRenderer.requestPage', and the zoom of 'QPdfView', which draws
  each page shown whole); a selection asking for over a
  million characters (Qt zero-fills room for them first); a page the
  document does not have; 'resultsOnPage(-1)' and an index of another
  model in 'QPdfBookmarkModel.index', 'parent', 'rowCount' (both ended
  the process, signal 11). Five class files by hand,
  tests/test_ledger_qtpdf_guards.py (7; all 7 failed before). Not
  guardable from Python, Qt's own: 'getAllText' leaves a page without text
  loaded each time it is asked (an early return without closing it), and
  'QPdfView' keeps the last 21 pages drawn whatever their size. The guard
  of trials now counts what a trial adds after its mark ('WHOLE+ADDED').
- 2026-12-20, 03:37: QtPdf and QtPdfWidgets brought back, his word ("please
  bring back QtPdf"), exactly as before e667ce36e, after I agreed to try them
  under a limit on the memory a trial really uses
  ('tmp/keep/hand_tools/mem_guard.py LIMIT_MB COMMAND', every process of the
  trial summed, looked at every 20 ms), not on the addresses it reserves: the
  limit of 3 GB on addresses stopped QtPdf at its start, as the engine of
  Chromium in it reserves addresses it never fills. Measured: Qt with a small
  PDF made 144 MB at most, QtPdf started 132, a PDF of 2 pages loaded and a
  page drawn 162. Next: the functions of QtPdf and of Qt WebEngine that take
  a number or a size, read in Qt's code first; where Qt would crash or fill
  memory, cutienator refuses before Qt is called.
- 2026-12-20, 03:07: QtPdf and QtPdfWidgets left cutienator, his word ("yeet
  QtPdf! If a project has both C++ and Python, then it is not Python's job to
  stop memory retardation from yeeting our computers into the fourth
  dimension"). Read first in Qt's code (6.12, fetched to
  tmp/keep/qt_source/qtpdf_src/): page numbers Qt guards itself, but
  'QPdfDocument.getSelectionAtIndex' zero-fills room for 'maxLength'
  characters before reading any (2 billion: 4 GB), 'render' and
  'QPdfPageRenderer.requestPage' make and fill a picture of any size asked
  (50000 by 50000: 10 GB), and 'QPdfSearchModel.resultsOnPage(-1)' reads
  before a list. Gone: the two packages (13 class files), their ritual files
  (22), the tests of them (the class TestPdfModelRoles, and
  'test_pdf_document' of test_ledger_devices_handed_over), the two in the
  loop of the four horsemen; HeaderFolder leaves both out
  ('__left_out_parts__'), so no class run writes them again. QPdfWriter,
  which writes PDF files, is of QtGui and stays.
- 2026-12-20, 02:03: the twelve questions of section 2 of
  remaining_ledger.md, built on my recommendation (his word of 00:23, "Please
  implement your recommendation for each of the twelfe"; question 1 his
  pick): P161, P104, P58, P173, P103, P109 struck; P65 designed and half
  built (ClassGenerator, 16 class files by hand; the 172 class files wait for
  a sample run on gcheap); P22, P82 and the two of no number left as they
  are; the QtPdf trials tried once under a cap of 12 GB of address space,
  which auto mode allowed: QtPdf still stops at its start (exit 133), as
  under 3 GB. Found and built: P188. Found: P189. One new test file, 15 tests
  (13 fail on the code before, 1 by a crash); 9 older tests of 7 files
  changed, each holding a refusal cured or the old shape of a record; 16
  by_hand lines. QtCore summoned (4 rituals more). The suite here: 283 of 284
  test files pass (56 skip something), 16m51s; the one failing,
  test_gaps_20261212_core3, held the swap of QDirListing written by hand,
  which my script had changed too: put back, and that file and the new one
  pass alone after it. The five example checks.
- 2026-12-20, 00:18: P47, by hand, on his word to start gcheap:
  QAbstractTextureImage and QTextureImageDataGenerator made from Python (rows
  8 and 9 of the remaining ledger): a program writes 'dataGenerator' and the
  generator's '__call__', 'id' and '__eq__'; a generator is kept as long as
  Qt holds it by its shared pointer. One new test file, 9 tests (7 need Qt3D
  and skip on his PC). Summoned and tried on gcheap (00:03 to 00:17,
  stopped): the Summon of every package, 77 target files, verdict OK,
  Qt3DRender with the six new rituals and none fewer; the new test file
  there, 9 of 9; the suite there, 283 test files, 5 of which fail the same on
  the committed code there (gcheap's fonts and Qt WebEngine), and one older
  test held the two stubs (changed: test_gaps_20261212_small_parts). Here:
  keep check "same text True" for the 2 class files; 14 test files near the
  change pass. Six target files brought home (Qt3DRender and five whose
  ritual files changed after gcheap's last Summon). Not tried: Qt's own
  thread calling a generator, which needs a Qt3D that draws.
- 2026-12-19, 23:43: P118, by hand, in the core and 40 class files: what a
  constructor is handed beside its parent stayed in memory for good (287
  arguments of 258 constructors). A QObject made with it uses it until Qt
  removes that ('Ugly.settleMade'), as 'setModel' does with a model; a value
  made with it holds it for as long as it lives ('_madeOnAddress', 61
  arguments); QFileInfo, QSerialPortInfo, QTextDocumentFragment and
  QBackingStore read it in the constructor alone. Kept for good, said so: the
  engine of QQmlComponent (what it creates goes on using the engine), what an
  event is made with, and what Qt takes (QWidgetItem, QSqlDatabase,
  QSqlResult). Found beside it and mended: an exception kept from a function
  Qt called was dropped by the callback Python's collector runs. One new test
  file, 19 tests (13 fail on the code before); 40 by_hand lines. Checked on
  his PC, one core, with the display hidden: keep check "same text True" for
  the 40 class files; the suite, 282 of 282 test files pass (55 skip
  something), 24m07s; the five example checks. No ritual changed, so no
  Summon. Not checked: another system than Linux; the classes of packages his
  PC has not (the extensions of QtWaylandCompositor, Qt3D,
  QtDataVisualization, QtSensors).
- 2026-12-19, 22:09: row 8, by hand: 'QRangeModelImplBase.
  blockDataChangedDispatch' gives a 'QScopedValueRollback[bool]', a new cute
  class for Qt's QScopedValueRollback<bool> (the only one Qt hands out), used
  as a 'with' block; it holds its QRangeModel, and writes nothing once Qt
  removed it. Found beside it, a fault: 'getImplementation' kept its model
  for good, and an implementation used after Qt removed its model read freed
  memory (4 of 4 such cases ended the program, and 'getImplementation(None)'
  too); now the implementation holds its model and asks for it before each
  use (RuntimeError), and None is refused. QWaylandIntegration deferred with
  its package (P95), and 'QCanDbcFileParser.messageValueDescriptions' of
  QtSerialBus (files of the CAN bus), under his rule for Qt's wrappers of
  outside systems. One new test file, 16 tests (14 fail on the code before, 3
  of them by ending the program); one older test held the stub. Suite: 281 of
  281 test files pass (55 of them skip something), in 18m24s; the five
  example checks exit 0.
- 2026-12-19, 21:25: P187, by hand, in the core: the cute object of a QObject
  with no parent that others use, as a model by its views or an event filter
  by its window, is held by the cute objects of those, so that Python's
  collector takes a window the program holds only through what its children
  use. P187 struck. One new test file, 16 tests (11 fail on the code before).
  Suite: 280 of 280 test files pass (55 of them skip something), in 16m01s;
  the five example checks exit 0.
- 2026-12-19, 18:56: P117, by hand, in the core: the cute object of a child
  with a parent is held by that of its parent, and a lambda connected to a
  signal of such a child by the child's, so that Python's collector takes a
  window the program holds only through what is in it; children Qt moves
  without a word are found by C++ before each collection of Python's. New
  ritual of QtCore: 'ritual_cute_next_moved'. P117 struck; P187 found (a
  model a view uses, naming the window). One new test file, 16 tests (12 fail
  on the code before); one older test changed (test_ledger_kept_until_gone
  counted where children were kept). Suite: 279 of 279 test files pass (55 of
  them skip something), in 15m05s; the five example checks exit 0.
- 2026-12-19, 17:21: P131, by hand: a class of a program with a signal or
  slot built on QQmlPropertyMap is made on its extra method list by Qt's
  constructor for derived classes, and QML reads the map, the signals, slots
  and properties; one built on QDBusInterface gets a list for each method
  list its objects tell Qt, built on it. New ritual of QtQml:
  'ritual_cute_qml_property_map_of_class'. P131 struck. One new test file, 8
  tests (5 fail on the code before), and 'd_bus_p131_check.py' on a bus of
  its own; one older test changed (test_ledger_p129_properties_everywhere
  held the old state). Suite: 278 of 278 test files pass (55 of them skip
  something), in 18m50s; the five example checks exit 0.
- 2026-12-19, 16:35: P130, by hand, on his picks: a property
  '@Property(QQmlListProperty[Page])' over a list of Python QML fills;
  'Signal(int, arguments=['number'])' names the arguments for QML;
  'qmlRegisterAnonymousType'; a list of QML read out of a QVariant. New
  rituals of QtQml: 'ritual_cute_set_python_list', 'ritual_cute_python_list',
  'ritual_cute_python_list_type', 'ritual_cute_object_list_type',
  'ritual_cute_qml_list_property_copy', '_drop'. P130 struck. One new test
  file, 11 tests, all failing on the code before at import. Suite: 276 of 277
  test files pass (55 of them skip something), in 20m42s; the one failing,
  test_ledger_p167_beyond, held the refusal P130 cures (the test was wrong):
  changed, it passes alone, 19 of 19; the five example checks exit 0.
- 2026-12-19, 15:41: P186, by hand, on his word: memory of Python handed to
  Qt as an object of a type it knows is taken only for a type of plain
  values, of 'sizeOf()' bytes; for a type Qt copies, moves and removes by
  code of its own, a container, an iterator and what 'destroy' removes, only
  an address Qt gave ('QMetaType._cuteHeld', '_cuteMadeByQt'); 83 functions
  of 15 class files; an index past a list and a removal from an empty one
  refused. P186 struck. One new test file, 18 tests, of which 17 fail on the
  code before. Suite: 276 of 276 test files pass (55 of them skip something),
  in 11m36s; the five example checks exit 0.
- 2026-12-18, 09:13: P180 of OpenGL, by hand: the base GlMemory
  (cute/_gl_memory.py) of QOpenGLFunctions and QAbstractOpenGLFunctions, with
  the measured tables; the ritual 'ritual_cute_gl_ints' of QtGui; 7058
  functions of 28 classes of OpenGL's functions and 23 of QOpenGLBuffer,
  QOpenGLShaderProgram and QOpenGLTexture look before Qt is called;
  'glFeedbackBuffer' and 'glSelectBuffer' keep their memory. P180 struck. One
  new test file, 28 tests, of which 27 fail on the code before. The suite:
  275 of 275 test files pass (55 of them skip something), 14m32s; the five
  example checks exit 0.
- 2026-12-18, 07:57: P180 outside OpenGL, by hand: CuteMixin '_memoryHolds',
  '_zeroWithin' and '_oneThere', QImage '_cuteBytesFit' and '_cuteXpmFits',
  QCustom3DVolume '_cuteSliceFits' (QtGraphs and QtDataVisualization); 88
  checks in 44 class files of 11 packages. No ritual file changed. P186
  found. One new test file, 25 tests, of which 25 fail on the code before.
  The whole suite: 274 of 274 test files pass (55 of them skip something), in
  15m55s; the five example checks exit 0.
- 2026-12-18, 06:51: P185, by hand: QTableView '_cuteSpanFits', QFormLayout
  '_cuteRowsTo'; 5 checks in 3 class files of QtGui and QtWidgets. No ritual
  file changed. One new test file, 9 tests, of which 6 fail on the code
  before. The whole suite: 273 of 273 test files pass (55 of them skip
  something), in 14m22s; the five example checks exit 0.
- 2026-12-18, 06:09: P184, by hand: 'CuteMixin' has '_oneMoreFits' and
  '_readBaseOf', QAbstractDataProxy of QtGraphs '_cuteSeries',
  QSGMaterialShader::RenderState '_cuteFramed' and
  QDomNodeList::const_iterator '_cuteSteps'; 186 checks in 44 class files of
  13 packages. No ritual file changed. One new test file, 14 tests, of which
  13 fail on the code before. The whole suite: 272 of 272 test files pass (55
  of them skip something), in 14m50s; the five example checks exit 0.
- 2026-12-18, 03:51: P183, by hand: 'CuteMixin' has '_growTo', and
  QGraphicsGridLayout '_cuteGridFor'; 58 checks in 11 class files of
  QtWidgets. No ritual file changed. One new test file, 16 tests, of which 14
  fail on the code before. The whole suite: 271 of 271 test files pass (55 of
  them skip something), in 14m36s; the five example checks exit 0.
- 2026-12-18, 02:34: P181 and P182, by hand: 'CuteMixin' has '_roomFor',
  '_digitsFor', '_cellsFor', '_partThere' and '_baseOf'; 131 checks in 22
  class files of QtCore and QtGui, and the matchers hold their patterns;
  QtCore's 'cute_containers.cpp' has 'ritual_cute_room'. Summon of QtCore:
  OK, 1 new name, none lost. One new test file, 24 tests, of which 22 fail on
  the code before. The whole suite: 270 of 270 test files pass (55 of them
  skip something), in 14m54s; the five example checks exit 0.
- 2026-12-18, 00:34: P156, by hand: the new file '_container_part.py', and
  QCborArray, QCborMap, QJsonArray, QJsonObject, QCborValueRef,
  QCborValueConstRef, QJsonValueRef and QJsonValueConstRef of QtCore, with 13
  ritual files; P180 noted. Summon of QtCore: OK, 18 new names, none lost.
  One new test file, 22 tests, of which 18 fail on the code before. The whole
  suite: 269 of 269 test files pass (55 of them skip something), in 15m10s;
  the five example checks exit 0.
- 2026-12-17, 23:17: P178 and P179, by hand: '_text_part.py', QTextBlock,
  QTextFragment, QTextFrame, QTextTable, QTextTableCell, QTextLayout and
  QTextBlockGroup of QtGui, and five ritual files. Summon of QtGui: OK, 8 new
  names, none lost. One new test file, 28 tests, of which 19 fail on the code
  before. The whole suite: 268 of 268 test files pass (55 of them skip
  something), in 14m40s; the five example checks exit 0.
- 2026-12-17, 21:58: QVulkanFunctions and QVulkanDeviceFunctions of QtGui, by
  hand: class files, ritual files and sigil files, the new file
  '_vulkan_calls.py', and 'functions', 'deviceFunctions',
  'resetDeviceFunctions', 'create' and 'destroy' of QVulkanInstance. Summon
  of QtGui: OK, 231 new names, none lost. One new test file, 17 tests. The
  suite: 266 of 267 test files passed in 15m51s (55 skip something); the one
  that did not, 'test_ledger_p75_package_layout', found the two names in
  another order in '__all__' than in the table of class files; put right, it
  passes, with the 34 other test files that read such lists. The five example
  checks exit 0.
- 2026-12-17, 21:11: QTextEngine of QtGui, by hand: class file, ritual file
  and sigil file, and 'QTextLayout.engine'; P176 and P177, for which
  QTextLayout, QTextLine, QTextBlock, QTextFragment, QTextFrame, QTextTable,
  QTextTableCell and QTextDocument were changed by hand, with the new file
  '_text_part.py'; P178 noted. Summon of QtGui: OK, 60 new names, none lost.
  One new test file, 31 tests. The whole suite: 266 of 266 test files pass
  (55 of them skip something), in 14m37s; the five example checks exit 0.
- 2026-12-17, 20:04: what Qt has behind a QMediaCaptureSession, by hand: the
  class files, ritual files and sigil files of QPlatformMediaCaptureSession,
  QPlatformVideoSource, QPlatformCamera, QPlatformSurfaceCapture,
  QPlatformVideoFrameInput, QPlatformImageCapture and QImageEncoderSettings,
  and 'platformSession' of QMediaCaptureSession; P174 and P175. Summon of
  QtMultimedia: OK, 112 new names, none lost. One new test file, 25 tests.
  The suite: 265 of 265 test files pass (55 skip something), 14m26s; the five
  example checks.
- 2026-12-17, 19:08: the maps of QtLocation, by hand: the class files, ritual
  files and sigil files of QGeoMappingManager, QGeoMap, QGeoProjection,
  QGeoMapType, QGeoCameraCapabilities and QGeoCameraData, and
  'mappingManager' of QGeoServiceProvider. Summon of QtLocation: OK, 129 new
  names, none lost. One new test file, 29 tests. The suite: 264 of 264 test
  files pass (55 skip something), 14m25s; the five example checks.
- 2026-12-17, 11:10: QShaderBaker, by hand: its class file, ritual file and
  sigil file, and the package QtShaderTools, which held no class. Summon of
  QtShaderTools: OK, 19 rituals; the 79 older ones that went were of ritual
  files taken out on 2026-12-08, and nothing named them. One new test file,
  22 tests; a helper left over since then out of an older one. The suite: 263
  of 263 test files pass (55 skip something), 12m29s; the five example
  checks.
- 2026-12-17, 10:43: P170 and P171, by hand: 37 class files, the packages
  'QtGui/QColorConstants' and 'QtGui/QColorConstants/Svg'. No ritual file
  changed, so no Summon. One new test file, 13 tests; the test of the layout
  of packages knows a table of constants. The suite: 262 of 262 test files
  pass (55 skip something), 14m11s; the five example checks.
- 2026-12-17, 10:14: P165, P166 and P169, by hand: 26 class files,
  'CuteMixin._pathOf', 'ShortNameMeta.isWrittenIn'. No ritual file changed,
  so no Summon. Two new test files, 19 tests, and one test more in an older
  one. The suite: 260 of 261 test files pass (55 skip something), in 14m12s;
  the one was an older test that makes a value for each class of a signature
  and could make no 'os.PathLike', mended and passing by itself after; the
  five example checks.
- 2026-12-17, 09:12: P167 and P168, by hand: 'NamedCall.findOn' and 'setOn',
  'Signal.foundOn', 'QObject.__getattr__' and '__setattr__', one new ritual.
  Summoned here, one core: QtCore, one new name, none fewer. A new test file,
  19 tests. Beside them 'QVariant.value()' of a 'list<int>' of QML, and a
  signal of any value connected to a cute function. The suite: 259 of 259
  test files pass (55 of them skip something), 14m20s; the five example
  checks.
- 2026-12-17, 08:29: P120, by hand: 'cute/_named_call.py',
  'QtCore/_q_return_arg.py', three class files, a new ritual file of QtCore.
  Summoned here, one core: QtCore, six new names, none fewer. A new test
  file, 18 tests. The suite: 258 of 258 test files pass (55 of them skip
  something), 13m53s; the five example checks. P167 is new.
- 2026-12-17, 07:34: P160, P162, P163 and P164, all by hand: 54 class files,
  'cute/_cute_mixin.py' and three ritual files. Summoned here, one core:
  QtCore, QtNetwork, QtScxml, four new names, none fewer. Two new test files,
  28 tests. The suite, 257 of 257 test files pass (55 skip something),
  15m28s; the five example checks. P165 and P166 are new. Two helpers of
  QtWebEngineCore and QtTaskTree, '_keepForQt', are in 'CuteMixin' as well
  now and could go out there.
- 2026-12-17, 06:12: P7, on his word, and P159, all by hand: 'cute/
  _signal.py', 'cute/_cute_mixin.py' and four class files; no ritual is new,
  so no Summon. Two new test files, 21 tests, and one older test changed.
  Checked on his PC, one core, with the display hidden: the signals on real
  web pages, a table in memory, a proxy and a web socket server of the
  trial's own and a real mouse grab; the two of QGuiApplication were
  connected alone, as no session ends here, and those of QtDataVisualization,
  which his PC has not, were not tried; the suite, 255 of 255 test files pass
  (55 skip something), 14m36s; the five example checks. Not checked: another
  system than Linux. P160 and P161 are new.
- 2026-12-17, 05:20: the 11 classes the web view of Qt Quick hands out (P95),
  P157 and P158, all by hand: 12 new class files and 12 new ritual files with
  140 rituals, and 21 files of 'src' changed. Summoned here, one core:
  QtWebEngineQuick, none of its rituals fewer. Two new test files, 35 tests,
  and one older test changed. Checked on his PC, one core, with the display
  hidden: every function of the 11 on real pages, with a server of its own
  for the password, the proxy and the certificates, and a real touch for the
  menu of a marked text; the suite, 253 of 253 test files pass (55 skip
  something), 13m12s; the five example checks. Not checked: another system
  than Linux.
- 2026-12-17, 03:40: P68, P150, P151, P152 and, found beside them, P153,
  P154, P155, all by hand: 32 files of 'src' and 56 ritual files with their
  sigil files. Summoned here, one core: QtCore, QtGui, QtWidgets,
  QtStateMachine, QtQuick, QtQmlCompiler, QtQuick3D, QtPrintSupport,
  QtGraphs, QtOpenGL, QtHelp, QtCharts, QtDesigner, QtNetwork and
  QtWebSockets, none of their rituals fewer. The ritual files of QtMqtt,
  QtOpcUa, QtSerialBus, QtTaskTree, QtRemoteObjects, QtDataVisualization and
  Qt3DRender were compiled for their syntax alone. Two new test files, 28
  tests, of which 27 fail on the code before; eight older tests count rituals
  or stand in for the C++ side, and were changed. Checked on his PC, one
  core, with the display hidden: every function that changes a list, a set or
  a map on 21 of them beside a list, a set or a dict of Python; inserting
  into and emptying 264 of the 272 lists and maps whose Qt is on his PC, the
  other eight holding what cannot be made of nothing, or addresses alone; the
  suite, 250 of 251 test files pass (55 skip something), 12m08s, the last
  one, a count of rituals, put right and run after; the five example checks.
  Not checked: another system than Linux. P156 is new.
- 2026-12-17, 02:14: P139, P142, P144, P145 and, found beside them, P147,
  P148, P149, all by hand: 47 files of 'src', no ritual file, so no Summon.
  Four new test files, 39 tests, of which 36 fail on the code before; two
  older tests held the refusal of a member in a QDebug and were changed.
  Checked on his PC, one core, with the display hidden: the tables named in
  the entries before and after; every member of the enumerating classes of 12
  packages, 8655 of them, there and back; the suite, 249 of 249 test files
  pass (55 skip something), 11m50s; the five example checks. Not checked:
  another system than Linux. P150, P151 and P152 are new, what was seen
  beside it.
- 2026-12-17, at about 01:09, on his word to go on: P143, the comparison of
  texts, lists, sets and maps and of nine classes more; P146, a letter read
  as many; see their entries. `tests/test_ledger_p143_equal.py` (9 tests). No
  ritual written, so no Summon. Checked on his PC, one core, with the display
  hidden: the table of 220 classes before and after; every list, set and map
  cutienator has, 161 of them, two made alike; every class of a text against
  every other; the suite, 245 of 245 test files pass (55 skip something),
  12m07s; the five example checks. Not checked: another system than Linux.

- 2026-12-17, at about 00:47, on his word to go on: P138, reading out of a
  stream by a type, in QDataStream, QTextStream and QDBusArgument; P140, the
  tag of eight functions; P141, the missing names of 24; see their entries.
  `tests/test_ledger_p138_streams.py` (18 tests). No ritual written, so no
  Summon. Checked on his PC, one core, with the display hidden: the 94
  classes with an operator for a QDataStream, each written and read back
  before and after, as a table; 60 readings of a QTextStream and as many of a
  QDataStream, right and wrong; a device of Python that raises; a picture
  being painted on; 2000 turns with no more memory; a QDBusArgument over a
  connection of two ends inside one program, on a socket in a folder of its
  own, no bus of his PC asked; the suite, 244 of 244 test files pass (55 skip
  something), 8m56s; the five example checks. Not checked: another system
  than Linux.

- 2026-12-16, at about 23:26, on his word to go on: P133, the 35 functions of
  Qt's namespaces and six more, in 23 rituals; P136, numbers that reached Qt
  as others, in 17 class files; P137, QChar of a letter and 'QString.arg' of
  text, see their entries.
  `tests/test_ledger_p133_namespaces.py` (13 tests),
  `tests/test_ledger_p136_numbers.py` (16). Three older tests changed, each
  as it held the state before: 'QString.arg' as a stub, the count of the
  functions of no class, and the folders they are looked for in.
  Checked on his PC, one core, with the display hidden: every function taking
  a number with 17 numbers before and after, as a table; every function of
  the namespaces with right uses and wrong ones; the keys of
  QPasswordDigestor against Python's hashlib; 'resetOpenGLState' and the
  uniforms of a shader with the software OpenGL, which showed that Qt's form
  for a 'GLuint' calls OpenGL's for an 'int', so that class was left as it
  was; the Summon of eight packages, nothing left out; the suite,
  243 of 243 test files pass (55 skip something), 11m07s;
  the five example checks. Not checked: another system than Linux.

- 2026-12-16, at about 20:29, on his word to go on: QQuickWebEngineView, the
  web view of Qt Quick, an eldritch class of P95, by hand: each of its 29
  properties, 28 slots, 3 functions and 52 signals, and its 13 enumerating
  classes, in 60 rituals, with no private header read: a member of an
  enumerating class goes to C++ as its number beside the name of its type.
  With it QQuickWebEngineFrame (5 rituals) and
  'QQuickWebEngineDownloadRequest.view'; P134 and P135, see their entries.
  A function of Python is called by one of JavaScript made for it
  ('WebAnswer'), as Qt's functions here take no other.
  `tests/test_ledger_eldritch_web_view.py` (30 tests),
  `tests/test_ledger_p134_web_answers.py` (16),
  `tests/test_ledger_p135_web_refusals.py` (4).
  Found by the trials, Qt's own, in QML alone too: the view's 'printToPdf'
  with a function ended the program wherever a printing failed, as of two at
  once; it is not called any more, see the docstring. A view whose profile
  was gone ended it at its next use: 'deleteLater' of a profile waits for the
  views that have it.
  Checked on his PC, one core, with the display hidden: each function of the
  view and 51 of its 52 signals (not 'webAuthUxRequested'), with the mouse
  and with a process of the page that ends; each object it has gone first, with freed memory spoiled; memory over
  10000 answers; the new tests, six times or more; the Summon of the three
  packages, nothing left out; the suite,
  240 of 241 test files pass (55 skip something), 11m11s;
  the one that did not is of threads, older, and looked for an exception of a
  thread in 'wait' alone, where 'start' raises it in 59 of 3000 threads; it
  is mended, and passes 400 of 400 times; the five example checks. Not
  checked: another system than Linux, a page from the network, a certificate,
  a passkey, a touch screen.

- 2026-12-16, at about 19:02, on his word to go on:
  QQuickWebEngineScriptCollection (7 functions, a signal, 9 rituals), an
  eldritch class of P95, with 'QQuickWebEngineProfile.userScripts', by hand,
  on Qt's public functions alone: what its meta-object names is called by its
  name, and no private header is read. With it
  'QtWebEngineQuick.initialize', and P133, what was not counted beside it.
  `tests/test_ledger_eldritch_web_scripts.py` (13 tests).
  Found by the trials, Qt's own: a view skips its own scripts in some pages,
  in QML alone too, 45 of 144; a profile's ran in each of 144. The docstring
  says it.
  Checked on his PC, one core, with the display hidden: a script in a page of
  a view of QML; the profile, the view or the engine gone first; a profile
  QML made; memory over 12000 rounds; the new tests 25 times, with freed
  memory spoiled; the Summon of QtWebEngineQuick, nothing left out; the
  suite,
  238 of 238 test files pass (55 skip something), 9m07s;
  the five example checks. Not checked: another system than Linux, and a
  page from the network.

- 2026-12-16, at about 18:15, on his word "Please implement
  QDynamicMetaObjectData": P129 struck, see its entry; P131 new; P132 found
  and struck. 'Property' a subclass of worktoy's 'Field', on his word.
  `tests/test_ledger_p129_properties_everywhere.py` (15 tests), 7 more in
  `tests/test_cute_property.py`; three tests of P128 that held the limit are
  changed with it.
  Checked on his PC, one core, with the display hidden: a property on each
  class of 22 packages that can be made with nothing, read, set, bound in QML
  and removed, 341 of 342, QQmlPropertyMap the one (before 'Property' was a
  Field); 12 cases, each in a program of its own, also with freed memory
  spoiled; with the 26 of P128 again on the Field; the Summon of QtCore,
  nothing left out; its one ritual file that changed compiles for Windows;
  the suite,
  237 of 237 test files pass (55 skip something), 9m19s;
  the five example checks. Not checked: macOS, Windows itself.

- 2026-12-16, at about 10:47, on his word of 10:02: P128 struck, see its
  entry; P129 and P130 new.
  `tests/test_ledger_p128_qml_types.py` (30 tests).
  Found while writing and mended: Qt keeps another version where a number of
  it is over 254, and 'qmlRegisterType' refuses it; a slot of a program is no
  longer called once Python has ended.
  Checked on his PC, one core, with the display hidden: 22 cases, each in a
  program of its own, also with freed memory spoiled; 6000 objects made by
  QML and removed, none left; the Summon of QtCore, QtQml and QtQuick,
  nothing left out, 32 new rituals, none lost; the suite,
  236 of 236 test files pass (55 skip something), 7m45s;
  the five example checks. Not checked: another system than Linux;
  QCanvasPainterItem, whose library his PC has not: its ritual file compiles.

- 2026-12-16, at about 09:56, on his word "Please write the functions": P125
  struck, see its entry; P128 new.
  `tests/test_ledger_p125_functions.py` (23 tests).
  Found by the tests and mended: 'qmlEngine(None)' and its like ended the
  program, and refuse None; Qt registers a type of QML whose name no QML text
  can use, and 'qmlRegisterType' refuses it.
  Checked on his PC, one core, with the display hidden: 151 answers against
  what Python or a class of Qt says; messages of 6 threads at once, one that
  raises, one inside of one, and the end of Python with a function left
  installed; the Summon of the five packages, nothing left out; the suite,
  235 of 235 test files pass (55 skip something), 8m59s;
  the five example checks. Not checked: another system than Linux.

- 2026-12-16, at about 09:35, on his word "feel free to optimize Signal": P124
  struck, `cute/_signal.py` and a ritual of `q_meta_object.cpp`.
  `tests/test_ledger_p124_connect.py` (4 tests).
  Checked on his PC, one core, with the display hidden: the old loop and C++
  give the same methods for each of the 4,764 signals of the 361 classes
  with signals here (`tmp/keep/eldritch/signal/same.py`); the suite, 234 of
  234 test files pass (55 skip something), 9m15s; the five example checks.

- 2026-12-16, at about 09:09, on his word "Fix those five classes": P86
  struck, by hand: QQmlWebChannel is built on QWebChannel,
  QWaylandQuickItem and QWaylandQtShellChrome on QQuickItem,
  QCanvasPainterItem on QQuickRhiItem, QCanvasPainterItemRenderer on
  QQuickRhiItemRenderer and QCanvasPainterWidget on QRhiWidget. The last
  two have 'initialize' and 'render' of their own, on rituals their ritual
  files had. No ritual file changed.
  `tests/test_ledger_p86_bases.py` (13 tests).
  Checked on his PC, one core, with the display hidden: QQmlWebChannel as it
  is; the others on Qt's canvas painter and Wayland compositor, built from
  Qt's source into `tmp/scratch/canvas_build` and `wayland_build`
  (`tmp/keep/eldritch/bases/canvas.sh`), with a canvas item of a program
  drawn on the Null backend; the older canvas tests there, which skip on his
  Qt; the suite,
  233 of 233 test files pass (55 skip something), 9m28s;
  the five example checks. Not checked: another system than Linux, and a
  canvas widget that draws, which needs a display.

- 2026-12-16, at about 08:35, on his word to go on: QQmlComponentAttached (2
  signals, 4 rituals) and QQmlWebChannelAttached (3 functions, 5 rituals),
  eldritch classes of P95, and the function 'qmlAttachedPropertiesObject',
  by hand, on Qt's public functions alone: no private header is read. With
  them 'qmlAttachedProperties' of QQmlComponent and QQmlWebChannel, and
  'QQmlWebChannel.registeredObjects' (2 rituals): Qt keeps those objects by
  their addresses and reads one that has gone, so it is watched, None given
  in its place, and 'clear' refused. P126 and P127 found and struck.
  `tests/test_ledger_eldritch_attached.py` (21 tests).
  Checked on his PC, one core, with the display hidden: a transport of
  Python standing for a web page; 300 objects coming and going, about half
  at an address used before; 6 threads at once; memory over 6000 rounds; the
  Summon of QtQml and QtWebChannelQuick, nothing left out; the suite,
  232 of 232 test files pass (54 skip something), 11m25s;
  the five example checks. Not checked: another system than Linux.

- 2026-12-16, at about 07:42, on his word to go on: P123 struck, by hand:
  what Python keeps of an object that Qt removed with its parent is let go
  of, and C++ says which those are, so that making one more object costs the
  same where thousands are kept. `occult/_ugly.py`, `q_pointer.cpp` (4
  rituals).
  `tests/test_ledger_kept_until_gone.py` (10 tests; 6 fail on the code
  before). P124 and P125 found, open.
  Checked on his PC, one core, with the display hidden: memory over 2000
  rounds, 7 threads at once, 3000 objects at one address, 1000 fields
  filtered by their window, each on the code before too; the Summon of
  QtCore, nothing left out; the suite,
  231 of 231 test files pass (54 skip something), 11m20s;
  the five example checks. Not checked: another system than Linux.

- 2026-12-16, at about 07:03, on his word to go on: P122 struck, by hand:
  what a series, a slice, an axis or a model mapper of QtGraphs has is let go
  of as it goes; and QCustomSeriesData, an eldritch class of P95 (2
  functions, 7 rituals), with 'QCustomSeries.dataItems'. 13 ritual files and
  6 class files of QtGraphs.
  `tests/test_ledger_held_by_graphs.py` (16 tests; 16 fail on the code
  before) and `tests/test_ledger_eldritch_custom_series_data.py` (8 tests).
  19 by_hand lines. P123 found, open.
  Checked on his PC, one core, with the display hidden: 89 trials with
  nothing drawn and 41 drawn by Qt's renderer for the processor, with the
  mouse moved over the graph (35 of the 41 fail on the code before); the
  Summon of QtGraphs, nothing left out; keep check "same text True" for the
  6 class files; the suite,
  230 of 230 test files pass (54 skip something), 11m20s;
  the five example checks. Not checked: another system than Linux; a graph
  drawn by a graphics card; 'setCustomSeriesPainter', which this Qt has not.

- 2026-12-16, at about 05:57, on his word to go on: QGraphsView of
  QtGraphs, the graph itself, an eldritch class of P95, by hand: 60
  functions, 29 signals and 2 enumerating classes, 93 rituals; and 'graph' of
  QAbstractSeries. A program adds a series it made to a graph, inserts and
  removes it, sets the axes, the theme and every property QML has. Qt does
  not look at the place a series is inserted at, at a component that makes
  no item, nor whether there is an axis: refused. A theme, an axis or a
  component that goes is taken out of the graph. P121 found and struck with
  it, P122 found, open. 2 more rituals and a destructor in 7 ritual files of
  series, 5 class files.
  `tests/test_ledger_eldritch_graph.py` (31 tests). 15 by_hand lines.
  Checked on his PC, one core, with the display hidden: graphs drawn by Qt's
  renderer for the processor, with events of the mouse and the wheel; the
  Summon of QtGraphs, nothing left out; keep check "same text True" for the
  6 class files; the suite,
  228 of 228 test files pass (54 skip something), 10m03s;
  the five example checks. Not checked: another system than Linux; a graph
  drawn by a graphics card; 'setUseCanvasPainter' where Qt has its canvas
  painter, which this Qt has not.

- 2026-12-16, at about 05:05, on his word to go on: the gradients of Qt
  Quick, eldritch classes of P95, by hand: QQuickGradientStop (4 functions)
  and QQuickGradient (4, 2 signals) of QtQuick; QQuickShapeGradient (2, 1
  signal), QQuickShapeLinearGradient (8, 4 signals),
  QQuickShapeRadialGradient (12, 6 signals) and
  QQuickShapeConicalGradient (6, 3 signals) of QtQuickShapes, its first
  classes; and 4 functions and 2 signals of QAreaSeries. 60 rituals. Qt
  forgets a gradient two series share, and a stop in two lists, without a
  word as it goes, which ended the program: C++ is told as it goes now,
  the series has none then and what draws it lets go at once. P119 found
  and struck, in the core; P120 found, open.
  `tests/test_ledger_eldritch_gradient.py` (22 tests) and one more in
  `tests/test_cute_cute_mixin.py`. 14 by_hand lines.
  Checked on his PC, one core, with the display hidden: a graph drawn by
  Qt's renderer for the processor, its colors read from the picture; the
  Summon of QtQuick, QtQuickShapes and QtGraphs, nothing left out; keep check
  "same text True" for the 7 class files; the suite,
  227 of 227 test files pass (54 skip something), 11m19s;
  the five example checks. Not checked: another system than Linux; a graph
  drawn by a graphics card. The software OpenGL of the trials ends at an
  empty GraphsView already, with none of cutienator's classes asked.

- 2026-12-16, at about 01:25, on his word to go on: P115, what a QObject
  handed to Qt is kept alive for, by hand, in the core ('Ugly.handOver' and
  '_settleHanded') and 42 class files; P114, the copy of a QScxmlCompiler,
  refused; P116, the crash at the end of a program with a filter on its
  application. A window with children is removed once the program lets go of
  it, as in PySide6: one shown and held by nothing goes at once, where its
  children kept it before. Found and open: P117, P118.
  `tests/test_ledger_objects_handed_over.py` (23 tests). 43 by_hand lines.
  Checked on his PC, one core, with the display hidden: keep check "same text
  True" for the 43 class files; the suite,
  226 of 226 test files pass (54 skip something), 9m29s;
  the five example checks. No ritual changed, so no Summon. Not checked:
  another system than Linux; the dialogs of the system ('QFileDialog.
  getOpenFileName' and the like), which wait for a person.

- 2026-12-16, at about 00:08, on his word to go on: P113, a QIODevice handed
  to Qt is removed once nothing uses it, by hand: 68 functions, 46 class
  files changed in all, and '_heldAddressOf' and '_holdDevice' of CuteMixin.
  A device stays for as long as Qt reads or writes it: a QTextStream writes
  its last text as it goes; a QMediaPlayer reads on a thread of Qt's until
  Qt has removed it (the device is held until 'destroyed'); a QNetworkReply
  holds what it sends; a player of QML holds its device though the program
  holds no cute object for it; and what a function of the program raises
  while a device is handed over leaves both held. Found on the way: P114,
  the copy of a QScxmlCompiler, and P115, the same fault for every other
  QObject, both open.
  `tests/test_ledger_devices_handed_over.py` (32 tests; 32 fail on the code
  before). 46 by_hand lines.
  Checked on his PC, one core, with the display hidden: keep check "same
  text True" for the 46 class files; the suite,
  225 of 225 test files pass (54 skip something), 8m30s;
  the five example checks. No ritual changed, so no Summon. Not checked:
  another system than Linux; 'start' of QAudioSink and QAudioSource with a
  sound system (tried with none, and with a stand-in); QtRemoteObjects and
  QtWebEngineCore (stand-ins alone).

- 2026-12-15, at about 23:27, on his word to go on: QPlatformMediaRecorder of
  QtMultimedia, what Qt has behind a QMediaRecorder, by hand, whole: 19
  functions, given by 'QMediaRecorder.platformRecoder', spelled as Qt spells
  it; and QMediaEncoderSettings, 26 functions, which 'record' takes. 48
  rituals. 'record' refuses settings that name no file format, with
  ValueError: Qt's plugin for FFmpeg ended the program, 3 of 3 times.
  Found on the way: P113, a QIODevice handed to Qt is never removed. Mended
  for 'setOutputDevice' of QMediaRecorder and of the new class: the recorder
  holds it, and while a recording runs the module does, as Qt writes a
  quarter of it after 'stop' has returned (7 of 28 writes of a Wave file),
  and as much after the recorder is gone.
  `tests/test_ledger_eldritch_platform_media_recorder.py` (26 tests). 6
  by_hand lines.
  Checked on his PC, one core: Summon of QtMultimedia OK, 48 rituals more,
  none fewer; keep check "same text True" for the 3 class files; the suite,
  with the display hidden,
  224 of 224 test files pass (54 skip something), 7m45s;
  the five example checks. Not checked: another system than Linux; a picture
  recorded by the new 'record' (one trial of it reached for the encoder of
  the graphics card, so the tests record sound alone).

- 2026-12-15, at about 22:44, on his word to go on: QPlatformVideoSink of
  QtMultimedia, what Qt has behind a QVideoSink, by hand, whole: 16 functions
  and the signal 'rhiChanged', given by 'QVideoSink.platformVideoSink'; 18
  rituals.
  Found on the way and mended, older: P111, a QRhi handed to a QVideoSink was
  never removed; P112, 'deleteLater' on an object Qt goes on using.
  `tests/test_ledger_eldritch_platform_video_sink.py` (22 tests). 9 by_hand
  lines.
  Checked on his PC, one core: Summon of QtMultimedia OK, 18 rituals more,
  none fewer; keep check "same text True" for the 7 class files; the suite,
  for the first time with the display hidden (QtMultimedia reaches for it),
  223 of 223 test files pass (54 skip something), 8m44s;
  the five example checks. Not checked: another system than Linux; a frame
  of a graphics card, the one case where Qt reads the QRhi.

- 2026-12-15, at about 21:52, on his word to go on: what a program makes for one
  call goes with it (P106), by hand. A QPainter handed to 'QIcon.paint', a
  QStyleOption, the QByteArray of a QBuffer, an image read into and 18 other
  classes stay Python's own where they are handed to Qt by their address, by
  one table in CuteMixin.
  Found on the way and mended, older: P107, a painter that outlives its
  'paintEvent' or its widget, which ended the program, with None for a device
  refused and a QStylePainter removed at all (one ritual by hand,
  'ritual_cute_style_painter_delete'); P108, calls that keep every object of
  the function that made them until the collector runs. Found and left: P109,
  'swap', and P110, two places in worktoy.
  `tests/test_ledger_lent_by_address.py` (31 tests). 12 by_hand lines; a new
  class 'ReadSpace' of `cute/`.
  Checked on his PC, one core: Summon of QtWidgets OK, 1 ritual more, none
  fewer; keep check "same text True" for the 11 class files; the suite,
  222 of 222 test files (54 skip something), 6m47s;
  the five example checks; framebuffers on the software OpenGL. A drawing
  call on a widget takes 13.9 us, as before. Not checked: another system than
  Linux; QtDesigner's dialog and QStringRef by reading alone.

- 2026-12-15, at about 20:43, on his word to go on: the first two of the
  classes Qt declares in headers whose names end in '_p.h', by hand.
  QQuickCloseEvent of QtQuick (2 functions), what the signal
  'QQuickWindow.closing' hands over: 'window.closing.connect(lambda close:
  close.setAccepted(False))' keeps a window of Qt Quick open, one written
  in QML too. The signal was missing. Qt removes the object as the signal
  returns; one kept longer raises RuntimeError.
  QGraphicsEffectSource of QtWidgets (8 functions), what
  'QGraphicsEffect.source()' gives: an effect written in Python knows which
  widget or which item it is put on, and draws it. 13 rituals, 9 by_hand
  lines. Both are eldritch.
  Found on the way and mended, older, P105: 'sourcePixmap' of an effect on a
  widget, asked outside of a drawing, ended the program. Found and left:
  P106, a QPainter handed to 'QIcon.paint' stays for good, and P104, a
  queued connection handing over a QObject that is gone.
  `tests/test_ledger_eldritch_quick_close_event.py` (17 tests) and
  `tests/test_ledger_eldritch_graphics_effect_source.py` (14).
  Checked on his PC, one core: Summon of QtQuick and QtWidgets OK, 13
  rituals more, none fewer; keep check "same text True" for QQuickWindow,
  QGraphicsEffect and QGraphicsBlurEffect; the suite,
  221 of 221 test files (54 skip something), 7m45s;
  the five example checks. Qt's official copies for Linux and macOS ship
  both headers; that of Windows was not looked at. Not checked: the button
  of a real title bar.

- 2026-12-15, at about 20:02, on his word to go on: the menu Qt's platform
  has behind a QMenu. Written by hand, in QtGui: QPlatformMenu (24 names),
  QPlatformMenuItem (20) and QPlatformMenuBar (9), and in QtWidgets
  'platformMenu' and 'setPlatformMenu' of QMenu and 'platformMenuBar' of
  QMenuBar. 65 rituals, 10 by_hand lines. The three are public: a program
  builds its own on them, and 'menu.setPlatformMenu(Menu())' has the QMenu
  tell it every QAction, and each change, from then on. So a QMenu is shown
  by other means than Qt's. The system's own, on macOS and, where
  its 'useNativeMenus()' says so, Windows, are eldritch objects of the same
  classes.
  Who removes it: Qt, with the QMenu or as it is handed another; an entry
  as its QAction leaves. What QMenu reads without looking is looked at
  before: a menu with no entry to give is refused (TypeError), the one that
  is there already too (ValueError; the program ended 3 of 3 times), and an
  entry that raises or gives None is raised where the QMenu was told, while
  QMenu is given one that shows nothing. The classes of the system take
  entries of their own alone, without looking, by Qt's source: others are
  refused there.
  Found on the way and mended, older, P102: what Qt hands a function of
  Python may be kept. 'self.icon = icon' in 'setIcon' is how such a menu is
  written. `tests/test_ledger_eldritch_platform_menu.py` (21 tests) and
  `tests/test_ledger_kept_from_qt.py` (15; 11 fail on the class files as
  they were).
  Found and left, P103: 'data' of a model giving None.
  Checked on his PC, one core: Summon of QtGui and QtWidgets OK (533 ritual
  files, 65 rituals more, none fewer); the three ritual files of QtGui
  compile for Windows; keep check "same text True" for QMenu and QMenuBar;
  4,200 rounds leave no memory behind; the suite,
  219 of 219 test files (54 skip something), 7m10s;
  the five example checks. Not checked: a menu a system made, on macOS,
  Windows or a panel of Linux: none is there with no display.

- 2026-12-15, at about 19:14, on his word to go on: a program gets at what
  Qt's platform has behind a QVulkanInstance, 'instance.handle()': the
  library of Vulkan on this machine and the VkInstance made by it. Written
  by hand, in QtGui: the eldritch class QPlatformVulkanInstance, 17
  functions, and 'handle' of QVulkanInstance. 29 rituals. 4 by_hand lines
  more, and one of 2026-12-06 out, whose class file went on 2026-12-08.
  Who removes it: Qt, without a word, as the QVulkanInstance is destroyed
  or created anew. The cute object is found by its QVulkanInstance, holds
  it, and raises RuntimeError once that has another or none.
  With it, in QVulkanInstance: 'installDebugOutputFilter' takes a function
  of Python, where it took an address alone, in both forms Qt has, told
  apart by how many arguments the function takes, three or seven;
  'removeDebugOutputFilter' takes it out again, which Qt itself has for the
  older form alone. What stands for it in C++ calls Python only while there
  is one.
  Found on the way and mended, older, each ending the program 3 of 3 times:
  'getInstanceProcAddr' on a machine with no library of Vulkan, once it was
  asked for its layers (None now); 'supportsPresent' with a window that has
  no surface of Vulkan, or with a card of number 0 (ValueError), and before
  'create' (False); 'deviceFunctions' before 'create' (RuntimeError); a
  message of Vulkan after 'installDebugOutputFilter(None)' (TypeException).
  None is refused for a window in 'supportsPresent',
  'presentAboutToBeQueued' and 'presentQueued': by Qt's source X11, Wayland
  and macOS read it without a check; not tried. A window handed to one of
  these, or to 'surfaceForWindow', stayed for good, and goes now when the
  program lets go of it.
  `tests/test_ledger_eldritch_vulkan_instance.py` (16 tests, 3 of them
  programs that use Vulkan on the processor).
  Checked on his PC, one core: Summon of QtGui OK (333 ritual files, 29
  rituals more, none fewer); both ritual files compile for Windows; keep
  check "same text True" for the two class files; 20,000 rounds of filters
  leave no memory behind; the suite,
  217 of 217 test files (54 skip something), 6m54s;
  the five example checks. Not checked: Vulkan on a graphics card; X11,
  Wayland and macOS, whose platforms alone do something in 'beginFrame',
  'endFrame' and the two functions told of a picture.

- 2026-12-15, at about 18:42, on his word to go on: P99 struck, and what was
  found looking for its like, P100 and P101. Memory of Python that Qt, or
  OpenGL, goes on reading after the call is kept by cutienator for as long
  as it is read, so a program keeps nothing itself: the pixels of a QImage,
  a resource file handed over as bytes, the words of a QTranslator, the
  glyphs of a QGlyphRun and the arrays of OpenGL. 4 rituals; 12 class files;
  15 by_hand lines.
  Other than in C++: 'registerResource(None)' raises ValueError (3 of 3
  times the program ended), and the bytes of a file cut short give False, as
  Qt gives for a file of a disk. 'QTranslator.load' and 'setRawData' raise
  ValueError for more than the memory holds. Those two copy what is in
  memory of Python.
  Found on the way and mended, older: 'context.extraFunctions()' after
  'context.functions()' gave the object without the extra functions, as Qt
  has one for both.
  `tests/test_ledger_kept_memory.py` (27 tests, of which 24 fail on the
  class files of before).
  Checked on his PC, one core: Summon of QtCore and QtGui OK (312 and 332
  ritual files, 4 rituals more, none fewer); the three ritual files
  compile for Windows but for what a Summon allows; keep check "same text
  True" for the 12 class files; 10,000 rounds of pictures leave no memory
  behind; the suite,
  216 of 216 test files (54 skip something), 6m59s;
  the five example checks. Not checked: macOS; OpenGL on a graphics card.

- 2026-12-15, at about 18:01, on his word to go on: a program gets at what
  Qt's platform has behind a QPixmap, 'pixmap.handle()', the picture
  itself, as 'pixmap.handle().buffer()', which is read and painted on
  with no copy made. Written by hand, in QtGui: the eldritch class
  QPlatformPixmap, 30 names, with its enumerating classes PixelType and
  ClassId; 'handle' of QPixmap, and 'QPixmap(side)'. 36 rituals. 7 by_hand
  lines.
  Who removes it: Qt counts who shares one, and each cute object holds a
  pointer of C++ that counts, so one held is never gone.
  Other than in C++: 'toImage(rect)' gives a copy, as what Qt gives reads
  the memory of the picture. 'scroll' gives the picture pixels of its own
  first, as 'QPixmap.scroll' does. What puts another picture in the place
  of one a QPainter paints on raises RuntimeError (3 of 3 times the
  program ended, for 'resize', 'fromImage' and a see-through 'fill' of a
  picture of 16 bits), and so does 'handle()' of a QPixmap a QPainter
  paints on (3 of 3). 'create' with no QGuiApplication raises, where Qt
  ends the program by its source. None is refused for the reader, for the
  one to copy and for the bytes of 'fromData' (3 of 3 each). More bytes
  than there are, and a mask of another size, are refused: Qt reads past
  the end of both.
  Found on the way and mended, older: the paint engine of a QImage, a
  QPixmap or a QPicture that was gone ended the program 3 of 3 times each,
  as in 'QPixmap(8, 8).paintEngine().type()'. The engine holds what it
  paints on now ('QPaintEngine._cuteOf').
  Found and not mended: P99.
  `tests/test_ledger_eldritch_pixmap.py` (25 tests).
  Checked on his PC, one core: Summon of QtGui OK (332 ritual files, 36
  rituals more, none fewer); the new ritual file compiles for Windows;
  keep check "same text True" for the five class files; 9,000 rounds leave
  no memory behind; the suite,
  215 of 215 test files (54 skip something), 7m27s;
  the five example checks. Not checked: a platform that keeps its pixmaps
  in no QImage, as X11 does where it draws by itself; macOS.

- 2026-12-15, at about 17:28, on his word to go on: a program gets at what
  Qt's platform has behind a QBackingStore, 'store.handle()', as the
  picture of a window itself, 'store.handle().toImage()'. Written by hand,
  four classes of QtGui:
  the eldritch class QPlatformBackingStore, 15 functions, its enumerating
  class FlushResult and its flags class TextureFlag;
  QPlatformTextureList, a QObject a program makes, 15 names, the signal
  'locked' among them: the textures 'rhiFlush' draws over and under the
  picture;
  QPlatformBackingStoreRhiConfig, a struct a program makes: by which
  graphics API;
  the eldritch class QPlatformGraphicsBuffer, 13 names: the memory of the
  picture. X11 and macOS alone give one.
  And 'handle' of QBackingStore. 59 rituals. 11 by_hand lines.
  Left out: 'surfaceAboutToBeDestroyed', which Qt declares and writes
  nowhere.
  Other than in C++: 'toImage' gives a copy, as what Qt gives may read
  memory the next 'resize' removes. 'toTexture' gives a tuple, and raises
  RuntimeError with no QRhi, where the program ended 3 of 3 times. A place
  QPlatformTextureList has nothing at raises IndexError (3 of 3 times).
  None is refused for every window and for the list (3 of 3 times each).
  'flush' refuses a window with nothing of the platform behind it, by Qt's
  source for Wayland and macOS, not run. 'rhiFlush' refuses a texture that
  was removed or belongs to another QRhi. 'data' of the memory raises
  where it is not locked.
  Found on the way and mended, both older: 'QBackingStore(None)' ended the
  program, and so did the QBackingStore of a widget once the widget was
  gone, 3 of 3 times each. The first is refused; a QBackingStore has Qt
  watch its window now, and raises RuntimeError once that is gone.
  `tests/test_ledger_eldritch_backing_store.py` (22 tests).
  Checked on his PC, one core: Summon of QtGui OK (331 ritual files, 59
  rituals more, none fewer); the five ritual files compile for Windows;
  keep check "same text True" for the five class files; 7,500 rounds leave
  no memory behind; drawing with two textures on Qt's platform
  'minimalegl' with the Null backend, which draws nothing; the suite,
  214 of 214 test files (54 skip something), 7m29s;
  the five example checks. Not checked: drawing that is seen, as
  'minimalegl' loses its one OpenGL context as Qt makes the QRhi;
  'toTexture' giving a texture, and QPlatformGraphicsBuffer, which no
  platform that runs without a display has; macOS.

- 2026-12-15, at about 16:40, on his word "add the __add__, but defer the
  QPlatformOpenGLContext": P97 struck. 'a + b' of a QByteArray gives a
  QByteArray, with Python's bytes, a text or a QByteArrayView on either
  side; of a QString a QString, with a str, a QChar, a QLatin1String, a
  QStringView, a QByteArray or bytes. 'QString += QString' and '+=' of a
  QStringView work too. Written by hand as Qt's own line, a copy with '+='
  of the other, in `_q_byte_array.py` and `_q_string.py`: no ritual is new,
  so no Summon.
  Other than in the rest of cutienator: a sum is a QString and no str, as
  'a += b' leaves one. One letter added to a QByteArray is one byte, as
  '+=' has it. None is refused, which '+=' takes as no text.
  `tests/test_ledger_p97_plus.py` (5 tests). 2 by_hand lines.
  Found: P98, older than this; a test of HTTP collects what it left before
  it removes its server.
  Checked on his PC, one core: keep check "same text True" for the two
  class files; the suite,
  212 of 213 test files in one run (6m50s), the 213th since its mend;
  the five example checks.

- 2026-12-15, at about 16:10, on his word ("yes, make it flexible like
  that; QByteArray('foo') should work"): Python's 'bytes', a 'bytearray'
  and a 'memoryview' are taken wherever a QByteArray or a QByteArrayView
  is, as in PySide6. 424 functions of 181 class files name one of the two.
  Before, 'QCryptographicHash.hash(b"...")' was refused, also for a real
  QByteArray, 'array.indexOf(b"bc")' and 'array == b"bc"' raised
  ValueError, as the form for one letter took them first, and
  'QSvgRenderer(b"<svg...")' took a picture for the name of a file.
  'QByteArray("foo")' worked already, in UTF-8; a function that takes no
  text goes on refusing one.
  How: `cute/_bytes_like.py` (BytesLike), and 'CuteSpace.addOverload',
  which puts beside each form naming one of the two classes a second one
  that takes the bytes, after every form the class body wrote and ahead of
  any conversion to text. No generated file
  has a form for it, so the class run loses nothing. Lists, sets, maps
  (the dict 'roleNames' gives), signals, what a function of a program
  gives Qt, and the data members of structs ask 'BytesLike.fit'.
  Mended on the way: 'QLatin1String(QByteArray(...))' and a
  QByteArrayMatcher made of a view read memory nothing held any more (5 of
  5 times for the first); they hold it now. 'QTextStream << b"ab"' wrote
  an address, and QDebug two letters as one of another alphabet.
  `tests/test_cute_bytes_like.py` (16 tests). 11 older test files said that
  bytes are refused, and say it of a text now. 19 by_hand lines. No ritual
  is new, so no Summon. The time to bring in QtWidgets and QtNetwork and
  the time of a call are what they were, within what they vary by.
  Checked on his PC, one core: keep check "same text True" for the 21
  class files; the suite,
  212 of 212 test files pass (54 skip something), 6m03s;
  the five example checks. Not checked: macOS, Windows, and the packages
  his PC has not.
  Found: P97.

- 2026-12-15, at about 15:32, on his word to go on: P96 struck, and a
  program asks Qt's platform for what it has of the system's own, as the
  connection to X11 or the handle of a window, to hand it to a library
  of C: 'QGuiApplication.platformNativeInterface()'.
  P96: as Python lets go of a QObject nothing of Qt holds, 'Ugly.letGo'
  takes back from C++ each function of Qt the class of the program wrote
  anew, and only then posts 'deleteLater'. 'CuteMixin._takeOver' tells the
  Ugly of each ('noteTaken'). Every one is taken back and not 'event'
  alone: a dialog let go of waits for its removal through the whole loop
  of the next dialog, and its 'timerEvent' raised there 3 of 3 times. An
  object given a parent in C++ alone keeps them, and the error that says
  to hold it. No ritual is new. A widget with three such functions takes
  about 3 in 100 longer to make and remove.
  `tests/test_ledger_p96_let_go.py` (5 tests).
  Written by hand: the eldritch class QPlatformNativeInterface, every one
  of the 17 names Qt offers a program, its signal among them, and
  'platformNativeInterface' of QGuiApplication. 19 rituals. 6 by_hand
  lines.
  Other than in C++: 'nativeResourceForWindow' with None for the window
  raises ValueError where Qt's platforms for X11, Wayland and macOS read
  through it, and works for what belongs to no window, as 'display'; a
  context 'create()' was not called on gives None, where those for X11
  and Wayland read what it has not got. Both by Qt's source, not run.
  `tests/test_ledger_eldritch_native_interface.py` (11 tests).
  Found on the way and mended: a QPlatformScreen held after its screen was
  unplugged ended the program, 9 of 9 times. No screen could be taken
  away here before; a function of C++ this class gives has Qt's platform
  'offscreen' do it. The cute QPlatformScreen holds its QScreen now, is
  found by it, and raises RuntimeError once it is gone.
  Two older tests were changed: one held a stand-in for the Ugly without
  'noteTaken', one wanted each ritual named once in the class file.
  Checked on his PC, one core: Summon of QtGui OK (327 ritual files, 19
  rituals more, none fewer); the new ritual file compiles for Windows;
  keep check "same text True" for the four class files; trials on Qt's
  platforms 'offscreen', 'minimal', 'vnc' and 'minimalegl', which has no
  such object and gives None; the suite,
  211 of 211 test files pass (54 skip something), 6m38s;
  the five example checks. Not checked: X11, Wayland, macOS and Windows,
  which alone have something to give.

- 2026-12-15, at about 14:54, on his word to go on: a program asks a window
  for what the system has behind it, as the frame around it and its
  place in the pixels of the screen: 'window.handle().frameMargins()'.
  Written by hand: the eldritch class QPlatformWindow, every one of the
  61 functions Qt offers a program; the eldritch class
  QPlatformOffscreenSurface (4 functions); 'handle' of QWindow and of
  QOffscreenSurface. 'QSurface.surfaceHandle' gives one of the two
  classes now, where it gave the class both are built on. 64 rituals. 12
  by_hand lines.
  Other than in C++: Qt removes a QPlatformWindow when its window is
  destroyed, closed or made anew, and tells nobody; using it then ended
  the program 9 of 9 times. The cute object holds its QWindow and asks it
  each time whether it still has the same C++ object, and raises
  RuntimeError where it has not. It is found by its window and never by
  its address alone, as Qt soon has another object at the same address.
  'initialGeometry' gives a tuple, the QRect and the QScreen. None is
  refused for the window of 'isAncestorOf' and of the two statics and for
  the event of 'windowEvent', as the program ended 3 of 3 times each.
  `tests/test_ledger_eldritch_window.py` (18 tests). Two older tests held
  the old state and were changed: the class 'surfaceHandle' gives, and
  how many rituals q_platform_surface.cpp has.
  Found on the way: P96.
  Checked on his PC, one core: Summon of QtGui OK (326 ritual files, 64
  rituals more, none fewer); the two new ritual files and
  q_platform_surface.cpp compile for Windows; keep check "same text True"
  for the six class files; trials on Qt's platforms 'offscreen',
  'minimal' and 'minimalegl', behind a widget and behind a window of Qt
  Quick; the suite,
  209 of 209 test files pass (54 skip something), 6m10s;
  the five example checks. Not checked: a real window; macOS;
  QPlatformOffscreenSurface itself, which no platform of Qt that runs
  without a display has: it compiles, and nothing more is known.

- 2026-12-15, at about 07:18, on his word to go on: a program asks a screen
  for what the system says of it, as the sizes and refresh rates it can
  be set to: 'for mode in app.primaryScreen().handle().modes()', each
  with 'size' and 'refreshRate'. Written by hand: the eldritch class
  QPlatformScreen, every one of the 35 functions Qt offers a program,
  with the enumerating classes SubpixelAntialiasingType and PowerState
  and the struct Mode inside; the eldritch class QPlatformCursor, the
  pointer of the mouse (10 functions); 'handle' of QScreen and 'screen'
  of QPlatformSurface. 64 rituals. 10 by_hand lines.
  Other than in C++: a QDpi, a pair of two numbers, is a tuple of two
  floats, as 'viewport' of QRhiViewport is a tuple. None is refused for
  the window of 'platformScreenForWindow', as the program ended 3 of 3
  times, and for the window of 'changeCursor', which Qt reads without
  looking on macOS (read in its source, not tried).
  A QPlatformScreen goes when its screen is unplugged and Qt tells
  nobody, as in C++; the docstring says to hold on to the QScreen.
  'setPowerState' turns a real screen off with Qt's platform 'eglfs'
  alone; it is called on the platform 'offscreen' and nowhere else.
  The docstring of QScreen said a program can make one; it cannot, and
  the docstring says so now.
  `tests/test_ledger_eldritch_screen.py` (16 tests), three of which run
  programs of their own with no display: two screens, the pointer moved,
  a platform with no pointer.
  Checked on his PC, one core: Summon of QtGui OK (324 ritual files, 64
  rituals more, none fewer); the three new ritual files and
  q_platform_surface.cpp compile for Windows; keep check "same text True"
  for the four class files; the suite,
  208 of 208 test files pass (54 skip something), 6m00s;
  the five example checks. Not checked: a real screen; a screen
  unplugged; macOS.

- 2026-12-15, at about 06:51, on his word to go on: a program on a computer
  with several graphics cards picks the one to draw with: 'cards =
  QRhi.enumerateAdapters(QRhi.Implementation.Vulkan, params)',
  'cards[0].info()', 'QRhi.create(impl, params, flags, None,
  cards[0])', or for Qt Quick 'QQuickGraphicsDevice.fromRhiAdapter'.
  Written by hand: the eldritch class QRhiAdapter; 'enumerateAdapters'
  and the 8 forms of 'create' with an adapter in QRhi, which has every
  function of Qt's QRhi now; 'fromRhiAdapter'. 7 rituals. 9 by_hand
  lines. Vulkan and Direct 3D give cards, every other backend an empty
  list, as in C++.
  Other than in C++:
  'enumerateAdapters' gives a list of Python, and Python removes each
  adapter when its cute object goes; one handed to Qt Quick, which keeps
  its address, is never removed, as a QRhi handed to 'fromRhi' is not.
  Vulkan with no 'inst', or one never created, is refused (ValueError):
  without the refusal the program ended 6 of 6 times. 'create' refuses an
  adapter of another backend, and one asked of another QVulkanInstance
  (ValueError), for which Qt draws with the first card without a word.
  Run for real by Vulkan on the processor, which gives one card
  (`bin/software_vulkan.py`): a triangle drawn on the card picked, by a
  QRhi of 'create' and by Qt Quick, which also showed a window with it;
  one card asked for by its handle; 2000 lists in a row.
  `tests/test_ledger_eldritch_adapter.py` (9 tests), one of which runs
  that tool where Mesa's Vulkan for the processor is installed. Three
  older tests read the section "What is left out" of QRhi's docstring,
  which is gone, and were changed.
  Checked on his PC, one core: Summon of QtGui and QtQuick OK (385 ritual
  files); the two ritual files of QtGui compile for Windows; keep check
  "same text True" for the five class files; the suite,
  207 of 207 test files pass (54 of them skip something), 6m51s;
  the five example checks. Not checked: a computer with two cards; Direct
  3D; macOS.

- 2026-12-15, at about 06:29, on his yes: the five classes of Vulkan of this
  morning HAVE DRAWN, on the processor, with no display and no graphics
  card. He installed Mesa's Vulkan for the processor ('vulkan-swrast'),
  and allowed a small tool in the dev tools: `bin/software_vulkan.py
  SCRIPT` runs a script with Qt's platform 'offscreen', to which
  `bin/dev_tooling/software_vulkan.cpp` gives the Vulkan it lacks. That is
  built into `tmp/software_vulkan/` and loaded into the program of the
  script alone; no package of cutienator knows of it. It reads Qt's
  private headers for platforms, as a tool, not as a ritual.
  Each in a program of its own, all as they should be: an orange triangle
  on blue in a texture, in a window by a swap chain, on a QRhi sharing the
  device of another (QRhiVulkanNativeHandles), with the first going on
  after the second went, and on the QRhi of Qt Quick; 'physDev' alone, and
  'dev' alone, which Qt does not heed; a semaphore signalled by one frame
  and waited for by the next (QRhiVulkanQueueSubmitParams); the handles of
  the command buffer and of the render pass; a QRhi that goes on another
  thread, in a cycle, and at the end of the program, its QVulkanInstance
  going after it.
  A semaphore of 0, refused this morning by the rules of Vulkan, ended the
  program 6 of 6 times without the refusal. No class file changed.
  Not checked: a graphics card; Direct 3D and Metal, which have not drawn.

- 2026-12-15, at about 06:15, on his "carry on" after a compaction: a
  program makes a QRhi that draws by Vulkan ('params =
  QRhiVulkanInitParams()', 'params.inst = instance', 'rhi =
  QRhi.create(QRhi.Implementation.Vulkan, params)'), by Direct 3D 11 or
  12 on Windows and by Metal on macOS. Written by hand, each with
  everything Qt's struct has: QRhiVulkanInitParams,
  QRhiVulkanNativeHandles, QRhiVulkanCommandBufferNativeHandles,
  QRhiVulkanRenderPassNativeHandles, QRhiVulkanQueueSubmitParams;
  QRhiD3D11InitParams, QRhiD3D11NativeHandles, QRhiD3D12InitParams,
  QRhiD3D12NativeHandles, QRhiD3D12CommandBufferNativeHandles;
  QRhiMetalInitParams, QRhiMetalNativeHandles,
  QRhiMetalCommandBufferNativeHandles; 'setQueueSubmitParams' of QRhi;
  and 'create', 'probe' and 'nativeHandles' of QRhi, 'nativeHandles' of
  QRhiCommandBuffer and of QRhiRenderPassDescriptor for all of these,
  which raised NotImplementedError before. 109 rituals, all in QtGui: 51
  are in the target file here, 41 of Direct 3D and 17 of Metal behind
  Qt's own tests for those systems. 33 by_hand lines.
  How it behaves: a handle of Vulkan is its whole number, 0 for
  VK_NULL_HANDLE, as 'QVulkanInstance.vkInstance()' gives one; an
  address is a whole number or None. What a QRhi gives is inside it, for
  reading alone (ReadOnlyError), and a copy is the program's own. Where
  Qt has no such graphics API, making a struct of it raises
  NotImplementedError at once.
  Other than in C++:
  Python keeps the QVulkanInstance and the window a QRhi was made with
  until that QRhi is gone.
  'waitSemaphores' and its like take a list or tuple of whole numbers,
  and the count follows it, where C++ has an address and a count.
  'create' and 'probe' refuse a QRhiVulkanInitParams with no 'inst'
  (ValueError): without the refusal the program ended 3 of 3 times where
  Qt can make no instance itself. A number that does not fit its member
  is refused (OverflowError), and so is a semaphore of 0 (ValueError):
  that one by the rules of Vulkan, not by a crash seen.
  `tests/test_ledger_eldritch_platform.py` (16 tests): the example in the
  docstring of QRhiVulkanInitParams runs as it stands in a program that
  finds no display, where Qt makes no instance and no QRhi.
  Three older tests asked for the state this ends: one in
  `test_ledger_eldritch_create.py` went, one in
  `test_ledger_eldritch_rhi_surface.py` and one in
  `test_ledger_eldritch_compute.py` ask for the new one.
  NOTHING HAS BEEN DRAWN by Vulkan, Direct 3D or Metal: his PC has the
  Vulkan of its graphics card alone, which Qt reaches through his display
  alone. Mesa's Vulkan that works by the processor was fetched (the Arch
  package vulkan-swrast 26.3.1-3, its signature good, unpacked in
  `tmp/keep/eldritch/soft_vk/`, installed nowhere) and NOT run: the check
  of the session refused the step, which is his to allow.
  Compiled for syntax besides: the thirteen ritual files for Windows
  (clang with Microsoft's headers and Qt's for Windows), those of Metal
  with Qt's switch for Metal turned on; and, for the first time, the
  ritual files written or changed since `faabb0d4b`, 70 of 81 for
  Windows, the other 11 of packages that copy of Qt does not have.
  Checked on his PC, one core: Summon of QtGui OK (320 ritual files);
  keep check "same text True" for the 18 class files; the OpenGL trials
  of the last unit came back as before; the suite,
  206 of 206 test files pass (54 of them skip something), 6m12s;
  the five example checks. Not checked: a graphics card; macOS; Windows
  beyond the syntax.

- 2026-12-15, at about 05:46, on his "carry on" after a compaction: a
  program makes a QRhi that draws, by OpenGL, where Qt Quick alone gave
  one before: 'params = QRhiGles2InitParams()', 'params.fallbackSurface
  = QRhiGles2InitParams.newFallbackSurface()', 'rhi = QRhi.create(
  QRhi.Implementation.OpenGLES2, params)'; None where the computer has
  no OpenGL. 'rhi.nativeHandles().context' is the OpenGL context it
  draws with, and a QRhiGles2NativeHandles handed to 'create' names a
  context of the program's to draw with. Written by hand, each with
  everything Qt's struct has: QRhiInitParams, QRhiNullInitParams,
  QRhiGles2InitParams, QRhiNativeHandles, QRhiNullNativeHandles,
  QRhiGles2NativeHandles; 'create' for OpenGL, 'probe' and
  'nativeHandles' of QRhi; 'nativeHandles' of QRhiCommandBuffer and
  QRhiRenderPassDescriptor, None but for graphics APIs whose classes
  are not there yet. 34 rituals, all in QtGui; one went, as Qt's own
  'create' took its place. 19 by_hand lines.
  Other than in C++:
  Python keeps the surface, the window and the contexts a QRhi was
  made with until that QRhi is gone, and the cute object of a context
  the QRhi made keeps the QRhi.
  A QRhi that draws by OpenGL is removed on the thread it was made on,
  by its loop of events, where Python lets go of it on another, as
  its collector may: removed on another thread, Qt ended the program.
  Where that thread is over, the QRhi stays in memory.
  'create' and 'probe' refuse what Qt reads without looking: the
  parameters or handles of another backend and None (TypeException),
  OpenGL with no 'fallbackSurface' (ValueError) and with one Qt has
  removed (RuntimeError). Tried without the refusal, each in a
  program of its own: None, no surface and a removed one, 9 of 9
  ended the program.
  `tests/test_ledger_eldritch_create.py` (16 tests): the example in
  the docstring of QRhiGles2InitParams runs as it stands in a program
  that finds no display, where Qt makes the surface and no QRhi.
  `tests/test_ledger_eldritch_rhi_surface.py` asks Vulkan now for what
  is not there yet, where it asked OpenGL.
  Run for real on the software OpenGL of his PC, with no display and
  no Qt Quick (`tmp/keep/eldritch/soft_gl/`, not in git): the orange
  triangle on blue, drawn into a texture, into a window by a
  QRhiSwapChain, and with an OpenGL context of the program's, came
  back in its colors, 3 of 3; Qt Quick takes a QRhi a program made
  ('QQuickGraphicsDevice.fromRhi').
  Checked on his PC, one core: Summon of QtGui OK (307 ritual files);
  keep check "same text True" for the nine class files; the suite,
  205 of 205 test files pass (54 skip something), 6m08s;
  the five example checks. Not checked: a graphics card; 'shareContext'
  on a QRhi that draws, and two QRhi with a context each, as the
  software OpenGL is reached through a platform of Qt with one context
  for a whole program; macOS and Windows.
  Known and left as it is, as in C++: a surface the program itself has
  Qt remove while the QRhi is there ends the program as the QRhi goes
  (3 of 3).

- 2026-12-15, at about 05:08, on his "carry on" after a compaction: the
  graphics card calculates without drawing: 'pipeline =
  rhi.newComputePipeline()', a shader, what it reads and writes,
  'create()', and in a frame 'cb.beginComputePass()',
  'cb.setComputePipeline(pipeline)', 'cb.setShaderResources()',
  'cb.dispatch(x, y, z)', 'cb.endComputePass()'. And a program asks
  Qt which graphics card it has and how much memory is in use.
  Written by hand, each with every function and data member Qt's
  class has: the eldritch class QRhiComputePipeline (with 'Flag'
  inside), the structs QRhiDriverInfo (with 'DeviceType' inside) and
  QRhiStats; 'newComputePipeline', 'driverInfo' and 'statistics' of
  QRhi; 'setComputePipeline' of QRhiCommandBuffer. 37 rituals, all in
  QtGui. As in C++: the pipeline does not keep its bindings alive.
  'setComputePipeline' refuses None and a QRhiGraphicsPipeline, with
  DispatchException. 11 by_hand lines.
  Other than in C++: 'create()' of a compute pipeline refuses, with
  ValueError, a stage that is no compute shader and a pipeline with no
  bindings. Tried without the refusal, each in a program of its own: 6
  of 6 ended the program.
  `tests/test_ledger_eldritch_compute.py` (15 tests): among them the
  examples in the three docstrings run as they stand, with a compute
  shader baked by Qt's 'qsb'.
  Run for real, for the first time in this work: Qt's platform
  'minimalegl' on Mesa's software OpenGL, which draws by the
  processor, with no display and no graphics card
  (`tmp/keep/eldritch/soft_gl/run_soft_gl.sh`, on his PC alone, not
  in git). The compute shader doubled its 16 numbers, also with
  other bindings and with two pipelines in one pass; a triangle
  drawn into a texture with the classes of 2026-12-14 and of this
  night came back orange on blue, as its shader says; and a
  rectangle with a picture on it, drawn by an index buffer within a
  scissor and half see-through, came back with the five colors that
  were worked out before. Two of the baked shaders in the tests hold
  a form for Vulkan alone, so these were baked anew.
  Checked on his PC, one core: Summon of QtGui OK (301 ritual files,
  37 rituals more, none fewer); keep check "same text True" for the
  five class files; the suite,
  204 of 204 test files pass (54 skip something), 6m12s;
  the five example checks. Not checked: a graphics card, and so the
  numbers of the memory in QRhiStats, which Vulkan and Direct 3D 12
  alone give; macOS and Windows.
  Known and left as it is, as in C++: 'cb.setShaderResources()' with
  nothing handed to it ends the program where no pipeline was set in
  the pass, and so does a pipeline run after its bindings went (3 of
  3 each). The docstrings say so. A refusal would have to know what
  Qt itself set in the pass, which Qt does not tell.

- 2026-12-15, at about 04:32, on his "carry on" after a compaction: a
  program draws into a window: 'swapChain = rhi.newSwapChain()',
  'swapChain.setWindow(window)', 'createOrResize()', and for each
  picture 'rhi.beginFrame(swapChain)', a pass into
  'swapChain.currentFrameRenderTarget()', 'rhi.endFrame(swapChain)'.
  Written by hand, each with every function Qt's class has: the
  eldritch classes QRhiSwapChain (with 'Flag', 'Format' and
  'StereoTargetBuffer' inside) and QRhiSwapChainRenderTarget; the
  structs QRhiSwapChainHdrInfo (with 'LimitsType' and
  'LuminanceBehavior' inside) and QRhiSwapChainProxyData;
  'newSwapChain', 'beginFrame', 'endFrame' and
  'updateSwapChainProxyData' of QRhi; 'swapChain' of QQuickWindow. 49
  rituals: 48 in QtGui, 1 in QtQuick.
  A QRhiReadbackDescription without a texture, refused by
  'readBackTexture' until now, is taken: it reads back what the window
  shows. What is refused, with ValueError, is running such a batch on
  a command buffer other than 'swapChain.currentFrameCommandBuffer()',
  or outside a frame: Qt reads the swap chain of the frame without
  looking (tried without the refusal, each in a program of its own: 6
  of 6 ended the program). 'beginFrame' and 'endFrame' refuse None,
  with DispatchException (None in 'endFrame': 3 of 3). A batch Qt
  hands to a function of the program, which Qt runs itself, refuses
  such a description as before.
  Other than in C++: 'currentFrameRenderTarget()' gives a
  QRhiSwapChainRenderTarget, where C++ casts. 'limits' of
  QRhiSwapChainHdrInfo, the first union here, is read alone and gives
  None for the pair of numbers 'limitsType' does not name, where C++
  gives the bytes of the other pair. As in C++: the swap chain keeps
  neither its window nor its buffers alive. 16 by_hand lines.
  `tests/test_ledger_eldritch_swap_chain.py` (20 tests): among them
  the examples in the three docstrings run as they stand, a pipeline
  made with the descriptor of a swap chain, and a window of Qt Quick
  that is shown on Qt's 'offscreen' platform and read back within its
  own frame: such a window has a swap chain without a graphics card,
  which was not known here before.
  Checked on his PC, one core: Summon of QtGui and QtQuick OK (362
  ritual files, 49 rituals more, none fewer); keep check "same text
  True" for the nine class files; the suite,
  203 of 203 test files pass (54 skip something), 6m03s;
  the five example checks. Not checked: a graphics card, and so a
  window that has changed ('FrameOpSwapChainOutOfDate'), what is
  drawn (the Null backend draws nothing and reads zeros back), two
  eyes, a screen brighter than plain white and the proxy data of
  Metal; macOS and Windows.
  Known and left as it is: with OpenGL and Vulkan Qt reads the window
  of a swap chain without looking whether one is set, in
  'createOrResize' and 'surfacePixelSize' (read in Qt's source, not
  run: the Null backend needs no window). The docstring says so.

- 2026-12-15, at about 04:03, on his "carry on" after a compaction: a
  program draws into a texture of its own with no window and no Qt
  Quick: 'result, cb = rhi.beginOffscreenFrame()', a pass into a
  QRhiTextureRenderTarget, 'rhi.endOffscreenFrame()'. Written by hand,
  each with every function Qt's class has save two iterators of C++:
  the value classes QRhiColorAttachment and
  QRhiTextureRenderTargetDescription; the eldritch classes
  QRhiRenderBuffer (with 'Type', 'Flag' and the struct
  'NativeRenderBuffer' inside), QRhiShadingRateMap (with the struct
  'NativeShadingRateMap') and QRhiTextureRenderTarget (with 'Flag');
  'newRenderBuffer', 'newShadingRateMap', 'newTextureRenderTarget',
  'beginOffscreenFrame', 'endOffscreenFrame' and the flags class
  'BeginFrameFlag' of QRhi; 'msaaColorBuffer' and
  'depthStencilBuffer' of QRhiWidget and QQuickRhiItemRenderer. 78
  rituals: 74 in QtGui, 2 in QtWidgets, 2 in QtQuick.
  Refused with ValueError: a description with a color attachment that
  has neither a texture nor a render buffer. Qt reads the size of the
  render buffer without looking, in 'create', in 'pixelSize' and in
  'beginPass' (tried without the refusal, each in a program of its
  own: 9 of 9 ended the program).
  As in C++: a target keeps none of its textures and render buffers
  alive, and a frame begun inside a frame gives None for the command
  buffer, after Qt's warning. Other than in C++: the program wraps a
  texture in a QRhiColorAttachment, which C++ does by itself. A
  descriptor a target or another descriptor makes holds the cute QRhi
  now, as all a QRhi makes does. 21 by_hand lines.
  `tests/test_ledger_eldritch_render_target.py` (20 tests): among them
  pixels uploaded within a pass and read back after it; a pipeline
  made with the descriptor of a target, and a pass that draws with it;
  the example in the docstring run as it stands; a QRhi that stays
  while a command buffer, a target, a descriptor or a render buffer of
  it is held; the buffers of a renderer of Qt Quick with 1 and with 4
  samples a point.
  Checked on his PC, one core: Summon of QtGui, QtQuick and QtWidgets
  OK (555 ritual files, 78 rituals more, none fewer); keep check "same
  text True" for the ten class files; the suite,
  202 of 202 test files pass (54 skip something), 6m54s;
  the five example checks. Not checked: a graphics card, and so what is
  cleared or drawn (the Null backend does neither), and a real
  QRhiShadingRateMap (the Null backend makes none); the two functions
  of QRhiWidget on a widget that draws (no headless platform of Qt
  gives one a QRhi); macOS and Windows.
  Known and left as it is: Qt wants a render pass descriptor set
  before 'create()' of a target. The Null backend does without; the
  source of Qt's Vulkan backend warns and then reads it all the same.

- 2026-12-15, at about 03:11, on his "carry on" after a compaction: a
  program reads a texture or a buffer back from the memory of the
  graphics card, and a test sees pixels for the first time. Written
  by hand: the value class QRhiReadbackDescription (which texture,
  layer, level and rect), the struct QRhiReadbackResult ('completed',
  'format', 'pixelSize', 'data' as attributes), and
  'readBackTexture' and 'readBackBuffer' of QRhiResourceUpdateBatch;
  23 rituals.
  How long a result lives: Qt keeps the ADDRESS of a result and
  writes there later, on a graphics card some frames after the batch
  was run. So cutienator holds the cute result from the asking until
  Qt has written: the C++ member 'completed' is a functor of ours
  from the start, around a function of C that lets go of the result
  and runs the function the program set. 'release()' lets go of the
  results of a batch given back unused, 'merge()' holds those of the
  other batch once more, and a batch Qt hands out again forgets what
  it was asked before.
  Refused with ValueError, as each ended the program (tried without
  the refusal, each in a program of its own): a description without a
  texture, which stands for the swap chain of the frame, where the
  frame has none (3 of 3), until cutienator has QRhiSwapChain; on
  Qt's Null backend, a part of a level of an RGBA8 texture, as that
  backend makes room for the part and writes the whole (5 of 6). And
  bytes a buffer does not have. 8 by_hand lines.
  `tests/test_ledger_eldritch_readback.py` (18 tests): a texture just
  made is yellow on the Null backend; an image uploaded comes back as
  it was; an upload of a part and a copy land where their
  descriptions say, pixel by pixel (open since the upload was written
  at about 00:25); a level 'generateMips' made; a buffer; a result
  let go of, released, merged, used again; a pass ended with the
  batch; what 'completed' raises.
  Checked on his PC, one core: Summon of QtGui OK (287 ritual files,
  23 rituals more, none fewer); keep check "same text True" for the
  four class files; the suite,
  201 of 201 test files pass (54 skip something), 7m09s;
  the five example checks. Not checked: a graphics card, where Qt
  writes some frames later than the batch was run (the Null backend
  writes at once); macOS and Windows.
  Known and left as it is: the result of a batch that is neither run
  nor released stays held, as does one whose reading Qt gives up with
  a warning (a multisample texture).

- 2026-12-15, at about 02:15, on his "carry on" after a compaction: a
  program is told when a QRhi goes, so that it lets go of its
  buffers and textures in time, and asks at which rates it may
  shade. Written by hand in the class file of QRhi:
  'supportedShadingRates' (a new 'QList[QSize]'),
  'addCleanupCallback(callback)' and 'addCleanupCallback(key,
  callback)' (any function of Python taking the QRhi), and
  'removeCleanupCallback(key)'; 4 rituals in `q_rhi.cpp`, the two
  that add a function built as 'ritual_cute_request_permission' is
  (a functor of C++ around two functions of C, 'call' and 'drop').
  It follows the by_hand line of 2026-12-06 for the class file of
  that time: a key is an int from 0 to the largest address
  (OverflowError else), None (the same key as 0), or memory Python
  does not copy, by the address it begins at (TypeError for anything
  else); the function is held until Qt lets go of it; what it raises
  is kept ('Rituals.keepException') and raised at the next ritual,
  and no function is called while an exception is kept. The function
  gets the cute QRhi the program holds, or a new one where none is
  left, as for a QRhi 'QRhi.create' made, which goes when its cute
  object goes. 2 by_hand lines.
  `tests/test_ledger_eldritch_rhi_cleanup.py` (13 tests): called
  once as the QRhi goes, with a QRhi that still answers; those
  without a key first and in order; a function under a key replaced
  and taken out; None and 0 one key; bytes and a bytearray as keys;
  what is no key and what cannot be called refused, nothing held
  then; what a function raises raised at the next ritual; a function
  holding the cute QRhi keeps it until it is taken out; a texture
  keeps its QRhi; the QRhi Qt Quick makes for a window hands over
  the very cute QRhi the program holds, as its render control goes.
  Checked on his PC, one core: Summon of QtGui OK (285 ritual files,
  4 rituals more, none fewer); keep check "same text True" for the
  class file; the suite,
  200 of 200 test files pass (54 skip something), 7m04s;
  the five example checks. Not checked: a QRhi removed in another
  thread than the program's (Qt Quick's render thread); a QRhi of
  Qt's own that Qt removes while Python ends; macOS and Windows.
  Known and left as it is in C++: the QRhi handed to a function is
  good inside the function alone, and a cute QRhi kept after Qt
  removed the QRhi is not refused.

- 2026-12-15, at about 00:55, on his "carry on" after a compaction: a
  program hands a texture another library made to Qt's rendering
  layer, reads what a texture and a buffer are to the graphics API
  under it, and says in which format a texture is read and written.
  Written by hand: the three structs Qt writes inside QRhiTexture and
  QRhiBuffer, each a value class inside the cute class with Qt's data
  members as attributes and a ritual file of its own (7 rituals
  each): 'QRhiTexture.NativeTexture' ('object', a whole number from 0
  to 2**64 - 1, and 'layout'), 'QRhiTexture.ViewFormat' ('format', a
  member of 'QRhiTexture.Format', and 'srgb') and
  'QRhiBuffer.NativeBuffer' ('objects', C++'s array of three
  addresses as a tuple of three, and 'slotCount'). In the class file
  of QRhiTexture: 'nativeTexture', 'createFrom', 'readViewFormat',
  'setReadViewFormat', 'writeViewFormat', 'setWriteViewFormat' (6
  rituals); in that of QRhiBuffer: 'nativeBuffer' (1 ritual). Every
  function Qt's QRhiTexture and QRhiBuffer have is there now. The
  package of QtGui has the three late names. 8 by_hand lines.
  `tests/test_ledger_eldritch_rhi_structs.py` (11 tests): every
  member read and set, wrong values refused before C++, copies of
  their own, a texture keeping the view formats it is handed through
  'create()', 'createFrom' answering True on the Null backend (Qt's
  QRhiTexture itself would answer False), 'nativeTexture' and
  'nativeBuffer' giving a new struct each time. Two older tests
  mended, the test being the wrong side: they held the class files
  of QRhiTexture and QRhiBuffer to one sigil file each
  (`test_ledger_eldritch_rhi_surface.py`,
  `test_ledger_eldritch_shape.py`). Checked on his PC, one core:
  Summon of QtGui OK (285 ritual files, 28 rituals more, none fewer);
  keep check "same text True" for the two class files; the suite,
  199 of 199 test files pass (54 skip something), 6m50s;
  the five example checks. Not checked: a number or an address other
  than nothing from 'nativeTexture' and 'nativeBuffer', and
  'createFrom' with a texture that is there (the Null backend has
  nothing on a graphics card); macOS and Windows. The ritual files
  and the classes were laid out by scripts from typed tables
  (`tmp/keep/eldritch/structs/`).

- 2026-12-15, at about 00:25, on his "carry on" after a compaction: a
  program uploads pixels into a part of a texture and copies a part
  of one texture into another. Written by hand, whole, four value
  classes of QtGui a program makes, each with its ritual file:
  QRhiTextureSubresourceUploadDescription (the pixels for one level
  of one layer, a QImage or bytes, with where they go and which part
  is taken; 18 rituals; where C++ takes an address and a number of
  bytes, Python takes any object with the buffer protocol, of which
  Qt copies the bytes at once), QRhiTextureUploadEntry (a layer, a
  level and the pixels; 10 rituals), QRhiTextureUploadDescription
  (the entries of one upload, made of one entry or of a list of
  Python; 'setEntries', 'entryAt', 'entryCount'; 7 rituals) and
  QRhiTextureCopyDescription (which part of which layer and level
  goes where; 17 rituals). In the class file of
  QRhiResourceUpdateBatch: 'uploadTexture' taking a
  QRhiTextureUploadDescription and 'copyTexture' taking a
  QRhiTextureCopyDescription (2 rituals), beside the forms that were
  there. In the class file of QRhiShaderResourceBinding:
  'serializeLayoutDescription', Qt's function template over a row of
  bindings, which takes a list of Python and gives the numbers as a
  new QList['quint32'] (1 ritual), and the number
  'LAYOUT_DESC_ENTRIES_PER_BINDING'. The package of QtGui lists the
  four classes in its three places. 13 by_hand lines.
  `tests/test_ledger_eldritch_texture_upload.py` (12 tests): every
  member read and set, wrong values refused before C++, copies of
  their own, the numbers of a layout held against those an object
  made with the same bindings gives, and a renderer of a class of
  Python that uploads by descriptions and copies by a description
  inside a frame of Qt Quick on the Null backend. Checked on his PC,
  one core: Summon of QtGui OK (282 ritual files, 55 rituals more,
  none fewer); keep check "same text True" for the six class files;
  the suite, 198 of 198 test files pass (54 skip something), 6m41s;
  the five example checks. Not checked: where the pixels land (no
  class reads a texture back yet: QRhiReadbackResult is the next),
  macOS and Windows. The ritual files and class files were laid out
  by scripts of typed texts (`tmp/keep/eldritch/upload/`).

- 2026-12-14, at about 23:35, on his "carry on" after a compaction: a
  program reads and writes what Qt's tool 'qsb' notes about one form
  of a baked shader for the backends of Direct3D, Metal and OpenGL.
  Written by hand in the class file of QShader (QtGui):
  'nativeResourceBindingMap', 'setResourceBindingMap',
  'removeResourceBindingMap' (where each binding of the shader's
  source went in the form a key names);
  'separateToCombinedImageSamplerMappingList' with its setter and
  its remover (for a form in OpenGL's language, which texture and
  which sampler of the source each sampler of the form stands for);
  'nativeShaderInfo' with its setter and its remover (what the
  translation added, as the buffers a tessellation shader needs in
  Metal's language); and Qt's 'swap'. The two structs Qt writes
  inside QShader, each a value class inside the cute QShader with
  Qt's data members as attributes and a ritual file of its own:
  'SeparateToCombinedImageSamplerMapping' (3 data members, 14
  rituals, the last five those of the list of them) and
  'NativeShaderInfo' (2 data members, 7 rituals). 10 rituals more in
  QShader's ritual file. In QtCore: Qt's 'QMap<int, int>', which
  'NativeShaderInfo' holds and no class file named before, as the
  specialization 'QMap[int, int]': 10 rituals beside those of
  'QHash<int, int>' in the hand-written ritual file of the maps of
  numbers and text, completed at the end of QMap's class file. Every
  function Qt's QShader has is there now.
  Choices of mine in them, each after what cutienator already does:
  - Qt's 'NativeResourceBindingMap' is a 'QMap<int, std::pair<int,
    int>>', and a std::pair has no cute class: the map is a dict of
    Python, at each binding a tuple of two numbers, and
    'setResourceBindingMap' takes such a dict. So had the hand work
    of 2026-12-07 on the class file of that time it (the by_hand
    line of that day), and so gives 'QUrlQuery.queryItems' its pairs
    as tuples. A key or a number that is no int (a bool among them)
    and a value that is no pair are refused with TypeError, a number
    C++'s 'int' cannot hold with OverflowError, before C++.
  - The list is the cute 'QList' of the struct, and the map of
    'NativeShaderInfo' the cute 'QMap[int, int]', read in place; a
    list of Python and a dict of Python are taken where one is
    written.
  - Qt writes no '==' for the two structs, so they have none: one is
    equal to itself alone, as Python has it.
  - Qt's declaration leaves the two numbers of a
    'SeparateToCombinedImageSamplerMapping' unset; one made from
    Python has 0 in both.
  - The keys of 'NativeShaderInfo.extraBufferBindings' are numbers
    Qt names only in a header it keeps out of its public API
    ('qshader_p.h'): a program reads them as numbers.
  Layout helpers used, in `tmp/keep/eldritch/native/`:
  `map_int_int.py` (the three files of QtCore), `native_classes.py`
  (the class file of QShader and the package, exact texts), and
  `append_rituals.py` for the rituals of QShader; the two new ritual
  files and sigil files were typed by hand. Nothing went through
  ClassGenerator, RitualGenerator or DependencyTree.
  Summon of QtCore and QtGui on his PC, one core: OK (590 ritual
  files, nothing left out); 10 rituals more in QtCore and 31 in
  QtGui than before, none fewer. Keep check "same text True" for the
  two class files. `tests/test_ledger_eldritch_shader_native.py` (16
  tests), on two shaders 'qsb' baked for it with forms for OpenGL,
  Direct3D and Metal (a fragment shader with a sampler and with a
  texture and a sampler apart; a tessellation control shader): each
  of the three is read with what 'qsb' really noted (the bindings
  of Direct3D and Metal, the one sampler OpenGL makes of two, the
  four buffers Metal adds), set, removed and refused; what is set
  goes through 'serialized' and 'fromSerialized' and comes back.
  Two older tests held "the rituals QShader's class file names are
  those of its one sigil file" and take the sigil files of the two
  structs now (`test_ledger_eldritch_triangle.py`,
  `test_ledger_eldritch_shader_forms.py`). The suite: 197 of 197 test files pass (54 skip something), 6m59s. The five
  example checks pass.
  NOT checked: macOS and Windows have compiled none of these ritual
  files; no shader of the test has run on a graphics card; whether
  a backend of Qt reads what a program sets (the Null backend reads
  none of the three).
- 2026-12-14, at about 23:00, on his "carry on" after a compaction:
  a program reads what a baked shader reads and writes.
  QShaderDescription of QtGui written by hand, whole, class file and
  ritual file (25 rituals): 'isValid', 'toJson', 'serialize',
  'deserialize', 'detach', Qt's '==', the eleven functions that give
  a list ('inputVariables', 'outputVariables', 'uniformBlocks',
  'pushConstantBlocks', 'storageBlocks', 'combinedImageSamplers',
  'separateImages', 'separateSamplers', 'storageImages',
  'inputBuiltinVariables', 'outputBuiltinVariables'),
  'computeShaderLocalSize' and the four functions of tessellation;
  its eight enumerating classes (158 members, each number held
  against Qt's header by the compiler). The six structs Qt writes
  inside it, each a value class inside the cute class with Qt's data
  members as attributes (39 in all), Qt's '==', and the list of
  them, a ritual file each: 'BlockVariable' (27 rituals),
  'InOutVariable' (29), 'UniformBlock' (21), 'PushConstantBlock'
  (15), 'StorageBlock' (25), 'BuiltinVariable' (15). 'description'
  and 'setDescription' of QShader (2 rituals). Every function Qt's
  QShaderDescription has is there.
  Choices of mine in them, each after what cutienator already does:
  - A data member that is a class of Qt (a QByteArray, a QList) is
    read in place, as ClassGenerator writes such a member
    ('QVulkanExtension.name'): what the attribute gives stands for
    the member itself and keeps the struct alive; writing it hands
    Qt a copy, and a list of Python is taken where it is a list.
  - A name is a QByteArray, as in Qt; the bytes and the str of Python
    are refused there with TypeException, as everywhere in
    cutienator.
  - 'computeShaderLocalSize' gives a tuple of three numbers, as
    'viewport' and 'scissor' of the QRhiViewport and QRhiScissor
    written by hand that day give a tuple. The by_hand lines of
    2026-12-06 for the three say "a Python list": they speak of the
    class files of that time, which went out on 2026-12-08. Not put
    to him as a question; named in the report.
  - 'serialize' and 'deserialize' take the number of the form of the
    bytes as an int, as Qt does; Qt's public headers name no member
    for it (9 is what Qt 6.12 writes).
  - Qt has no function that puts a struct into a description, so
    what a program makes of the six structs goes into no shader; they
    are made and set all the same, as in C++.
  Found on the way: the by_hand lines of 2026-12-06 named above; and
  QShaderBaker of QtShaderTools, a class a program makes that
  cutienator does not have (in the entry of P95).
  Layout helpers used, in `tmp/keep/eldritch/description/`:
  `description_tables.py` (the six structs and their data members,
  typed by hand from Qt's header), `description_rituals.py` (lays
  out the seven ritual files and sigil files from it),
  `description_classes.py` (the class file: the texts by hand, a
  getter and a setter for each data member and the eleven list
  functions laid out from the table), `description_package.py` (the
  edits of the package and of QShader's class file);
  `append_rituals.py` for the two rituals of QShader. Nothing went
  through ClassGenerator, RitualGenerator or DependencyTree.
  Summon of QtGui on his PC, one core: OK (276 ritual files, nothing
  left out, 17 seconds); 159 rituals more than before, none fewer.
  Keep check "same text True" for the two class files.
  `tests/test_ledger_eldritch_shader_description.py` (19 tests), on
  six shaders 'qsb' baked for it (a vertex shader with a block of
  uniforms that holds a matrix, an array and a struct; a fragment
  shader with a sampler and with a texture and a sampler apart; a
  compute shader with a storage block and an image; the two
  tessellation shaders; a fragment shader with push constants): each
  of the eleven lists is read with real content at least once, a
  description goes through 'serialize' and 'deserialize' and comes
  back equal, every one of the 39 data members is read, written and
  refused a value of another type. The suite: 196 of 196 test files pass (54 skip something), 7m40s with the example checks beside it. The five example
  checks pass.
  NOT checked: macOS and Windows have compiled none of these ritual
  files; no shader of the test has run on a graphics card; a
  description of a shader baked by another version of Qt.
- 2026-12-14, at about 22:25, on his "carry on": a program sees
  which forms a baked shader holds. Three value classes of QtGui
  written by hand, whole, class file and ritual file each:
  QShaderVersion (the version of the language a form is written in;
  10 rituals), QShaderCode (one form: its text or bytes and the name
  of the function it begins at; 9 rituals) and QShaderKey (the name
  of a form: language, version, variant; 17 rituals, five of them
  those of 'QList<QShaderKey>'). 'QList[QShaderKey]' is made at the
  end of the class file of QShaderKey, as ClassGenerator makes the
  list of a class. Four functions of QShader, in the class file
  written by hand earlier that day: 'availableShaders' (a
  QList[QShaderKey]), 'shader', 'setShader', 'removeShader' (4
  rituals).
  Choices of mine in them, each after what cutienator already does:
  - Qt's '<' of QShaderVersion and of QShaderKey is '__lt__', with
    the fallback every operator has; Qt has no '<=' and no '>=', and
    neither have the cute classes, so 'sorted' works and 'a <= b'
    raises TypeError.
  - Qt's 'qHash' of the three is left out, as in every cute class;
    said in each class docstring.
  - The code and the name of a QShaderCode are a QByteArray, as in
    Qt; the bytes of Python are refused there, as everywhere in
    cutienator.
  Left out, said in the class docstring of QShader: its nine
  functions for what 'qsb' notes for the backends of Direct3D, Metal
  and OpenGL (a map of pairs and two structs), and 'description'.
  Layout helpers used: `stamp.py` and `append_rituals.py` of
  `tmp/keep/eldritch/shape/` (the banners, '__copy__' and
  '__deepcopy__'; the four rituals appended to `q_shader.cpp`). The
  three class files and ritual files are typed by hand
  (`tmp/keep/eldritch/shader/new/` holds the class files before the
  banners). Nothing went through ClassGenerator, RitualGenerator or
  DependencyTree.
  Summon of QtGui on his PC, one core: OK (269 ritual files, nothing
  left out, 14 seconds); 40 rituals more than before, none fewer.
  Keep check "same text True" for the four class files.
  `tests/test_ledger_eldritch_shader_forms.py` (10 tests), on a
  shader 'qsb' baked: its one key is SPIR-V of version 100, and the
  bytes of that form begin as SPIR-V does; a form added goes through
  'serialized' and 'fromSerialized' and comes back. The suite: 195 of
  195 test files pass (54 skip something), 6m51s. The five example
  checks pass.
  NOT checked: a shader baked with more than one form (the test adds
  the second itself); macOS and Windows have compiled none of these
  ritual files.
- 2026-12-14, at about 22:00, on his "carry on" after a compaction:
  a program blends what it draws and uses the stencil test. The two
  structs Qt writes inside QRhiGraphicsPipeline written by hand:
  'TargetBlend' (how what is drawn is mixed with what one colour
  attachment holds, and which channels are written; 8 data members)
  and 'StencilOpState' (what the stencil test does on the faces of
  one side; 4 data members). Each is a value class written inside
  the cute QRhiGraphicsPipeline, as ClassGenerator writes
  'QTextLayout.FormatRange', with Qt's data members as attributes, a
  ritual file and a sigil file of its own (19 and 11 rituals), and
  its late name in the package's '__late_names__'. Seven functions
  of the pipeline give or take them: 'setTargetBlends',
  'targetBlendAt', 'targetBlendCount', 'stencilFront',
  'setStencilFront', 'stencilBack', 'setStencilBack' (7 rituals).
  With them every function of Qt's QRhiGraphicsPipeline has a cute
  function, save the iterators of C++.
  And 'sampledTextures' and 'textures' of QRhiShaderResourceBinding,
  for an array of textures in a shader (2 rituals).
  Choices of mine in them, each after what cutienator already does:
  - An attribute of a struct refuses anything but what the member
    holds, with TypeException, as every data member ClassGenerator
    writes does ('QStyleOptionButton.features'): a number is no
    'BlendFactor' there, though a function declaring an enumerating
    class takes one.
  - 'setTargetBlends' takes a list of Python and 'targetBlendAt'
    gives a copy, as 'setShaderStages' and 'shaderStageAt' do.
  - 'sampledTextures' takes a list of pairs '(texture, sampler)',
    which stand for Qt's struct 'TextureAndSampler' (two addresses,
    taken by this one function and given by none), as
    'setVertexInput' takes pairs; 'textures' a list of textures. Qt
    copies them into an array of 16 without looking, so any number
    of elements but 1 to 16 is refused with ValueError before C++.
  Qt's own doing, said in the docstrings: a pipeline just made holds
  no blend ('targetBlendCount()' is 0), whatever Qt's own words say
  ("one default-constructed TargetBlend"), and Qt then draws as with
  one just made; Qt has no '==' for either struct.
  Seen on the way, changed nothing: ClassGenerator leaves out what
  names an enumerating class of the class a struct is written in
  ("whose class cannot be named here", as the 'type' of
  'QInputMethodEvent.Attribute'); by hand it is named inside the
  functions. Not counted, not measured.
  Layout helpers used, in `tmp/keep/eldritch/blend/`:
  `struct_rituals.py` (the ritual file and the sigil file of each
  struct, from a table typed from Qt's declaration: one ritual
  making, one copying, one removing, and two for each data member)
  and `blend_classes.py` (the texts written by hand, the functions
  of the data members laid out from such a table, every edit an
  exact text that is there once); `append_rituals.py` of
  `tmp/keep/eldritch/shape/` for the nine rituals in two ritual
  files that were there. Nothing went through ClassGenerator,
  RitualGenerator or DependencyTree.
  Summon of QtGui on his PC, one core: OK (266 ritual files, nothing
  left out, 9 seconds); 39 rituals more than before, none fewer.
  Keep check "same text True" for both class files.
  `tests/test_ledger_eldritch_blend.py` (9 tests). In
  `tests/test_ledger_eldritch_triangle.py` the pipeline that draws
  has a blend and the stencil test now, and its test of rituals and
  sigils, which held one sigil file to a class file and so failed
  (the test held a past state), takes the three of the pipeline. The
  suite: 194 of 194 test files pass (54 skip something), 6m38s. The
  five example checks pass.
  NOT checked: as before, the Null backend draws nothing, so no test
  sees a blended pixel or a stencil at work: the tests show that the
  C++ object of the pipeline holds what Python gave it, and that Qt
  makes the pipeline with it. macOS and Windows have compiled none
  of these ritual files.
- 2026-12-14, late at night, on his "carry on" after a compaction:
  a program draws a shape through Qt's rendering layer. Thirteen
  classes of QtGui written by hand, whole, class file and ritual
  file each, 176 rituals. Five eldritch, built on QRhiResource:
  QRhiBuffer (bytes on the graphics card), QRhiSampler,
  QRhiShaderResourceBindings (all that the shaders of a pipeline
  read) and QRhiGraphicsPipeline (46 functions, 10 enumerating
  classes), each made by the QRhi, and QRhiRenderPassDescriptor,
  which 'QRhiRenderTarget.renderPassDescriptor' hands out. Eight value
  classes a program makes: QRhiViewport, QRhiScissor, QShader (made
  of the bytes of a '.qsb' file by 'fromSerialized'),
  QRhiShaderStage, QRhiVertexInputBinding, QRhiVertexInputAttribute,
  QRhiVertexInputLayout and QRhiShaderResourceBinding (the 11
  functions named for what is bound, 15 forms).
  19 rituals more in the ritual files of four classes written earlier
  that day: 'QRhi.newBuffer', 'newSampler',
  'newShaderResourceBindings' and 'newGraphicsPipeline';
  'QRhiResourceUpdateBatch.updateDynamicBuffer' (3 forms) and
  'uploadStaticBuffer' (5 forms);
  'QRhiRenderTarget.renderPassDescriptor' and
  'setRenderPassDescriptor'; 'QRhiCommandBuffer.setGraphicsPipeline',
  'setShaderResources', 'setVertexInput', 'setViewport',
  'setScissor', 'drawIndirect' and 'drawIndexedIndirect'.
  And 'QSGMaterialShader.setShader' of QtQuick, in a class file
  ClassGenerator wrote: the one function of Qt's public headers
  outside the folder 'rhi' that gives or takes one of the thirteen
  (a QShader), found by the search of those headers for the names.
  Choices of mine in them, each after what cutienator already does:
  - Where Qt takes 'const void *data' for the bytes of a buffer, the
    cute function takes memory of Python as every cute function does
    ('CuteMixin._memoryOf': bytes, a bytearray, a memoryview, an
    array.array, an array of numpy); where Qt takes a QByteArray, a
    QByteArray. A size the bytes do not hold is refused with
    ValueError before Qt reads past them, and an int is refused where
    it would be read as an address.
  - Where C++ takes a number and the address of the first element, or
    a list in braces, the cute function takes a list of Python, as
    the cute 'QPainter.drawPoints' takes a list: 'setVertexInput(0,
    [(buffer, 0)])', 'setShaderResources(bindings, [(0, 64)])',
    'setShaderStages([...])', 'setBindings([...])'.
  - Where C++ gives the address of an element inside an object
    ('bindingAt', 'attributeAt', 'shaderStageAt'), the cute function
    gives a copy, and IndexError for a place that is not there, where
    Qt would stop the program.
  - A member Qt names 'None' is 'NULL' (QRhiSampler.Filter,
    QRhiGraphicsPipeline.CullMode), as EnumGenerator writes it.
  - 'beginFullDynamicBufferUpdateForCurrentFrame' gives Qt's memory
    as a memoryview Python writes into, as the cute 'QImage.bits'.
  Qt's own doing, said in the docstrings: 'uploadStaticBuffer(buffer,
  QByteArray)' does nothing, without a word, where the QByteArray is
  not as long as the buffer.
  Seen on the way, changed nothing: 'bytes' are not taken where a
  cute function declares a QByteArray (QByteArray names no
  '__implicit_from__'), so 'cb.debugMarkBegin(b"mark")' is refused
  and 'cb.debugMarkBegin(QByteArray(b"mark"))' is the way; a number
  or a name in a str is taken where an enumerating class is declared
  (his tolerance, and worktoy's keenum).
  Layout helpers used, in `tmp/keep/eldritch/shape/`: `stamp.py`
  (the section banners and the fixed '__copy__', '__deepcopy__',
  '__eq__' and '__ne__' of a value class), `append_rituals.py` and
  `relayout_sigils.py`; the 15 rituals of the functions of
  QRhiShaderResourceBinding named for what is bound, which are of
  one shape, were laid out by a scratch script from a table typed
  from Qt's declarations, and the sigil file of QRhiGraphicsPipeline
  was written by one from its ritual file. Nothing went through
  ClassGenerator, RitualGenerator or DependencyTree.
  Summon of QtGui on his PC, one core: OK (264 ritual files, nothing
  left out, 13 seconds); 195 rituals more than before the work, none
  fewer. Summon of QtQuick: OK, 1 ritual more, none fewer. Keep check
  "same text True" for the 20 class files of Qt's rendering layer and
  for that of QSGMaterialShader.
  `tests/test_ledger_eldritch_shape.py` (8 tests) and
  `tests/test_ledger_eldritch_triangle.py` (11 tests). The one that
  counts: the Null backend makes a pipeline only of valid shaders
  for a vertex stage, a render pass descriptor and shader resource
  bindings, so the test sees 'QRhiGraphicsPipeline.create()' answer
  False after each piece but the last and True after it, with two
  shaders baked by 'qsb' and held in the test as bytes; then a
  renderer of a class of Python, which Qt Quick has draw, sets the
  pipeline, the bindings, the viewport and the buffer of corners and
  calls 'draw(3)' in a pass. Buffers are written and read back
  through Qt's own memory.
  An older test held the number of rituals five class files name
  (63); it takes that number or more now (the test was wrong).
  The suite on his PC, one core: 193 of 193 test files (54 skip
  something); the five example checks pass.
  NOT checked: the Null backend draws nothing, so no test sees a
  pixel, and no shader has run on a graphics card; macOS and Windows
  have compiled none of these ritual files.
- 2026-12-14, at night, after the 16 functions below: a program can
  draw through Qt's rendering layer as far as clearing to a color.
  Three classes of QtGui written by hand, whole, class file and
  ritual file each, 29 rituals: QRhiCommandBuffer (eldritch; 17
  functions: 'beginPass', 'endPass', 'resourceUpdate', 'draw',
  'drawIndexed' and the like; the 8 that take a class cutienator
  does not have are left out and named in the class docstring),
  QRhiRenderTarget (eldritch; 'pixelSize', 'devicePixelRatio',
  'sampleCount') and QRhiDepthStencilClearValue (a value class a
  program makes: the two numbers 'beginPass' clears depth and
  stencil to).
  'initialize' and 'render' of QRhiWidget and of
  QQuickRhiItemRenderer are taken over: a class of a program writes
  them and Qt calls it with the QRhiCommandBuffer of the frame. The
  Cute++ classes had the places for both all along; the entries in
  '__virtual_functions__' and the cute functions were missing. In
  QQuickRhiItemRenderer both are abstract (AbstractCute), as in Qt
  and as 'synchronize' was. 'renderTarget' of both classes written.
  Four more functions of Qt's public API that give or take the new
  classes, found by the same search of Qt's public headers:
  'QQuickRenderTarget.fromRhiRenderTarget',
  'QQuickRenderControl.commandBuffer', 'QSGRenderNode.renderTarget'
  and 'commandBuffer'. 10 rituals in five existing ritual files.
  Summon of QtGui, QtWidgets and QtQuick on his PC, one core: OK
  (512 ritual files, nothing left out, 37 seconds; then QtQuick
  again, 13 seconds); rituals more than before: QtGui 29, QtWidgets
  3, QtQuick 7; none fewer. Keep check "same text True" for every
  class file touched.
  `tests/test_ledger_eldritch_command_buffer.py`, 7 tests. The one
  that counts: Qt Quick, drawing through a QQuickRenderControl on the
  Null backend, makes the renderer of a QQuickRhiItem of a class of
  Python, calls its 'initialize' with a real QRhiCommandBuffer (the
  renderer has a QRhi, a QRhiTexture of the item's size and a
  QRhiRenderTarget), and its 'render' once the window draws into a
  QQuickRenderTarget made by 'fromRhiRenderTarget'; 'render' runs
  every function of the cute QRhiCommandBuffer. That also runs, on
  real objects, the three functions of QQuickRhiItemRenderer of the
  entry below that had no such test.
  NOT run by Qt itself: QRhiWidget. No headless platform of Qt
  (offscreen, minimal, vnc, linuxfb) gives a QRhiWidget a QRhi
  ('RhiBasedRendering' is false in each, Qt's source), so Qt never
  calls 'initialize' or 'render' of one here; the test calls the two
  through Qt's own table of functions with a command buffer of a
  frame of Qt Quick. Still without a test on a real object: the 2 of
  RenderState, and 'rhi', 'colorTexture', 'resolveTexture' and
  'renderTarget' of QRhiWidget beyond None.
  Two older tests held the state this ends and were wrong, both
  rewritten: 'test_rhi_item_renderer_left_out'
  (test_gaps_20261212_quick_scxml_3danim) and
  'test_rhi_widget_hooks_refused'
  (test_gaps_20261212_grpc_3dcore_qml_wayland_widgets).

- 2026-12-14, at night, on his "carry on" under his order of that
  evening: the 16 functions of Qt's public API that give or take a
  QRhi, a QRhiTexture or a QRhiResourceUpdateBatch, in eight classes
  cutienator had, written by hand: one cute function on one ritual
  under a 'ritual_cute_' name each. QQuickWindow: 'rhi',
  'createTextureFromRhiTexture'. QQuickRenderControl: 'rhi'.
  QQuickGraphicsDevice: 'fromRhi'. QQuickRenderTarget:
  'depthTexture', 'setDepthTexture'. QQuickRhiItemRenderer: 'rhi',
  'colorTexture', 'resolveTexture'. QSGMaterialShader.RenderState:
  'rhi', 'resourceUpdateBatch'. QRhiWidget: 'rhi', 'colorTexture',
  'resolveTexture'. QVideoSink: 'rhi', 'setRhi'. Found by a search of
  Qt's installed public headers for the three class names; with the 3
  of QSGTexture and 'QSurface.surfaceHandle' no function of them is
  left without a cute function.
  'createTextureFromRhiTexture' refuses None (Qt reads the texture
  without looking: a crash, seen); the QSGTexture it gives owns the
  QRhiTexture, as Qt documents. The cute QVideoSink and the cute
  QQuickGraphicsDevice hold the cute QRhi they were given, so that
  one Python made is not removed under them.
  Summon of QtQuick, QtWidgets and QtMultimedia on his PC, one core:
  OK, 297 ritual files, nothing left out, 97 seconds; exactly 16
  rituals more than before, none fewer. Keep check "same text True"
  for the eight class files. `tests/test_ledger_eldritch_rhi_functions.py`,
  6 tests on real objects: a QVideoSink, a QQuickGraphicsDevice, a
  QQuickRenderTarget, and a QQuickWindow with its QQuickRenderControl
  drawing through a QRhi of the Null backend
  ('QQuickWindow.setSceneGraphBackend("rhi")' first: on the offscreen
  platform Qt Quick draws by software otherwise, and 'initialize'
  answers False).
  NOT tried on a real object: the 3 of QQuickRhiItemRenderer and the
  2 of RenderState (Qt has those objects only while it draws), and
  the 3 of QRhiWidget beyond None on a widget that has not drawn: Qt
  has a QRhi for them inside 'initialize' and 'render' alone, which a
  program cannot write before QRhiCommandBuffer is there (P95).

- 2026-12-14, late evening, on his order "IMPLEMENT THE MISSING
  ELDRITCH CLASSES!": five eldritch classes of QtGui written by hand,
  whole, class file and ritual file each: QRhi, QRhiResource (which
  QRhiTexture is built on), QRhiTexture, QRhiResourceUpdateBatch and
  QPlatformSurface. Qt declares them in its folders 'rhi' and 'qpa',
  for which the dev tooling writes nothing, and hands out their
  objects through public functions. 62 rituals under 'ritual_cute_'
  names, one for each function, on Qt's own functions alone. Each
  class refuses to be made by a program (EldritchError). Functions
  that give or take a class cutienator does not have yet are left out
  and named in each class docstring (P95). 'QRhi.create' is written
  for the Null backend, which draws nothing and needs no graphics
  card, so the classes run in a test anywhere.
  'QSurface.surfaceHandle' written by hand with them, one gap of row
  16: a cute function on one more ritual, and the entry that lets a
  class of a program built on QSurface write it (the Cute++ class had
  the place for it all along). It is not declared abstract: the cute
  QWindow and QOffscreenSurface, built on QSurface, write none in
  Python (I declared it abstract first, and no QWindow could be made).
  Summon of QtGui on his PC, one core: OK, 248 ritual files, nothing
  left out; exactly 63 rituals more than before, none fewer.
  `tests/test_ledger_eldritch_rhi_surface.py`, 11 tests, with a QRhi
  of the Null backend and a window of the offscreen platform.
  A layout helper stamped the banners and laid out two ritual files
  from my list of rituals (`tmp/keep/eldritch/`); the generators were
  not touched, and nothing came from `archive/`.
  Row 16: 15 to 14.
  Then the 3 of QSGTexture, by hand as well: 'rhiTexture',
  'removedFromAtlas' and 'commitTextureOperations' are cute functions,
  on three more rituals in the ritual file of QSGTexture (Qt's own
  functions through a 'QSGTexture *'; the rituals of Qt's own bodies
  were there), and a class of a program built on QSGTexture may write
  each: the Cute++ class had the keys all along. Summon of QtQuick on
  his PC, one core: OK, 64 ritual files, nothing left out; exactly 3
  rituals more, none fewer (the target file is built here now, it came
  from gcheap before). `tests/test_ledger_eldritch_sg_texture.py`, 4
  tests: Qt's calls, made through the rituals, reach a class of a
  program with the very cute QRhi and batch. Row 16: 14 to 11, all 11
  deferred.
- 2026-12-14 evening, later, on his "carry on": P93 and P94 struck.
  P93: the cute Forever, Do, Then, Else and GroupItem of QtTaskTree
  each have a form of '__init__' taking a list of items, by hand, on
  the ritual RitualGenerator wrote for Qt's constructor taking 'const
  GroupItems &': 'Forever([first, second])', 'For(3) >> Do([...])',
  'Then([...]).body()', 'GroupItem([...])'. Do, Then, Else and
  GroupItem name the list as ClassGenerator names a list of a class
  not brought in yet ('QList[WAIT['QtTaskTree.GroupItem']]'). Each is
  made at once, as ClassGenerator makes what is handed a list (Qt
  reads the list as it is then), and so is Group's form of the
  afternoon now, which waited for the first use. A class built on
  GroupItem that Qt gives no such constructor, as QSyncTask, refuses a
  list with TypeError, by 'CuteMixin._noteCreation'. No ritual file
  changed. `tests/test_ledger_p93_task_tree_lists.py`, 9 tests: 3 run
  here (6 skipped, no QtTaskTree on his PC), 9 of 9 on gcheap.
  P94: the cause was not the QStringRef but the pattern. A cute
  QAnyStringView made of a text of Python, 'QAnyStringView('%1')', was
  made by Qt of a QString that lived for the one call, and went on
  reading where that had been: the defect mended in QStringView that
  morning (P50's "found on the way"), left in QAnyStringView. Shown
  here: after 110 more texts were made, 300 of 300 such views gave
  other text. Mended by hand as there: the view keeps its letters
  ('__kept_bytes__') and is made on Qt's constructor taking letters
  and their count; 0 of 300 after. No other constructor of a class of
  views takes a text made for the call that a class file uses (looked
  through the sigil files; two more rituals of QAnyStringView and one
  of QStringView do, and no class file names them).
  `tests/test_ledger_p94_any_string_view.py`, 4 tests, 2 of which fail
  without the change.
  gcheap ran 18:07 to 18:12: Summon of every package OK (75 of 75
  target files, 2,123 ritual files, nothing left out); every test file
  in a program of its own, 187 of 187 pass (23 skip something); the
  test of every class 9 of 10, the one being HTTP's 'sendResponse',
  deferred (P60). That is also the check owed since P92.
  The keep check says "same text True" for the seven class files.
  Row 16 looked through after it, in Qt 6.12.0's headers; nothing
  written. The sorter lists 17 functions Qt calls that Python cannot
  take over (`tmp/keep/stubs/unsorted_20261214_1822.tsv`, the lines
  "Methods Qt calls"); the table's 15 are 10 of them and the 5 of
  QAbstractGrpcChannel (P89). The 17:
  6 of Qt3DCore.QAbstractAspect, which Qt declares private and his
  decision of 2026-12-08 gave up (not in the 15);
  'QProcess.setupChildProcess', a trap of Qt 6 that Qt never calls
  (not in the 15);
  'QSurface.surfaceHandle' and 3 of QSGTexture ('rhiTexture',
  'removedFromAtlas', 'commitTextureOperations'): public, and they
  take or give QPlatformSurface, QRhiTexture, QRhi and
  QRhiResourceUpdateBatch. I first called these 4 no gaps, as the
  classes are declared in headers Qt keeps out of its public API; his
  question the same evening ("are they Eldritch objects?") set it
  right: Qt hands out objects of all four through public functions
  ('QSurface.surfaceHandle', 'QQuickWindow.rhi',
  'QSGTexture.rhiTexture'), so by his definition of 2026-12-13 they
  are eldritch classes, whatever header declares them. Their cute
  classes are in `archive/` since 2026-12-08, five days before that
  definition. The 4 stay gaps; bringing such classes back waits for
  his word. 'QRhiWidget.initialize' and 'render', worded "not a gap"
  for QRhiCommandBuffer, are the same case;
  'initialize()' of the 4 Wayland surfaces (QWaylandIviSurface,
  QWaylandWlShellSurface, QWaylandXdgSurface, QWaylandQtShellSurface),
  written anew by Qt under 'private', and 'doSetAttribute' and
  'doTestAttribute' of QWebViewSettings, private and left open for
  Qt's own platform plugins: by my decision of 2026-12-12 a function
  declared in a public header may be taken over, but a Cute++ class
  cannot hand on to Qt's own 'initialize' it may not call, so each
  needs a second Cute++ class or Qt's private code; deferred as niche,
  in the sense of his word of 2026-12-14 on esoteric functionality (my
  reading; said to him in the report).
  The table's count stays 15 until a full measurement sets the rows.
- 2026-12-14 evening, P92 struck, on his word "do the stubs.".
  RitualGenerator's '_createPlan', where it reads a
  'FunctionTemplateDecl', gives a function template under 'private'
  the reason of a plain function Qt declares private ("not a gap: Qt
  declares it private, and cutienator covers Qt's public API alone"),
  so ClassGenerator writes no stub for it. Not the full class run:
  ClassGenerator over the 25 classes alone, hand work kept
  (`tmp/keep/p92/p92_write.py`), on gcheap with the whole tree (148
  packages, 2,193 classes): 25 class files written, 591 lines out, 9
  in, the 52 stubs and nothing else (three class files without hand
  work have their count written anew). It has to be the whole tree:
  with the 6 packages read on his PC the class files of QByteArray,
  QMetaType and QVariant lose the lists and maps other packages name.
  Of the 25 files, 16 are byte for byte what ClassGenerator writes
  here with the small tree. Before the change ClassGenerator wrote 6
  of them, asked here, exactly as they were.
  Stubs measured: 76 (128 before); the sorter's "Function Templates"
  prints 1, the one of row 6 that only MetaTypeExpert could cover. A
  class docstring kept by hand still counts such a function under "a
  template", which stays true of it.
  My mistake of the evening: to see whether any other class file
  changes, I asked ClassGenerator on gcheap about every class file, in
  24 programs at once. Each asks the compiler which classes C++ can
  copy, package by package, and the machine stood still for 50 minutes
  until I stopped it (gcheap ran 16:28 to 17:41). So this is not
  found out: a class file without hand work, of a class with a private
  function template that had no stub, may have its count worded anew
  by the next class run. The class run asks the compiler once and
  keeps the answer; a check of every class file is to be made its way.
  No test calls the branch of RitualGenerator itself, which is tested
  through its runs; `tests/test_ledger_p92_private_templates.py` holds
  the outcome: no class file has a bare stub of a function template.
  Checked on his PC, one core: the keep check says "same text True"
  for the 25 class files; the 11 test files that named a stub or its
  class pass; the whole suite by `bin/check_tests.py`, 185 of 185 test
  files pass (53 skip something); the five example checks pass. Not
  run on gcheap after the change: the suite and the test of every
  class there; the class files changed are of 9 packages, 5 of which
  his PC has not (QtGrpc, QtOpcUa, QtProtobuf, QtSerialBus,
  QtTaskTree), where the change is the taking out of stubs alone.
- 2026-12-14 afternoon, on his word "You are free to start gcheap.
  Please fix the other problems that do not require my input".
  1. Row 6, the 2 of QTaskTree, written and run (7 to 5; 98 gaps in
     all). 'QtTaskTree.Storage', the cute class of Qt's class template
     'Storage<StorageStruct>', by hand (`QtTaskTree/_storage.py`):
     'Storage[Data]' is the class of the storages of a class of
     Python, as C++ writes 'Storage<Data>'; Qt has 'Data(...)' called
     anew for each run of a tree, 'activeStorage()' gives the object
     of the running tree. One specialization of C++ stands behind all
     of them, 'Storage<CuteStorageStruct>', whose struct holds the key
     of an object of Python (`qt_task_tree__storage.cpp`, 7 rituals by
     hand, Qt's public templates alone). 'onStorageSetup' and
     'onStorageDone' of QTaskTree take a storage and any callable.
     With them, as a storage is of no use without: 'GroupItem(storage)'
     and 'Group(children)'. No cute class could make a group of a list
     of items before, though RitualGenerator had written the ritual:
     the class file left the constructor out as "not written on it
     yet". P93 new: the same holds for four more classes.
  2. P91 struck: 'QSensorBackend.setReading' linked and run on gcheap,
     a backend written in Python giving its readings to a QTiltSensor.
  3. P6 struck, cause found and mended. Found with a stack printer
     preloaded into the program (`tmp/keep/p6/bt.c`, as gcheap has no
     debugger): the program ends inside '~QRenderAspectPrivate',
     reached from Qt's own 'sendPostedEvents' in the C exit, after
     Python. Qt posts the removal of the render aspect itself, as the
     Qt3DWindow is removed in 'CuteMixin._finishDeletes'; that stopped
     as soon as a round posted no removal of a cute object, left Qt's
     own in the queue, and Qt ran it as the program ended, after what
     the aspect needs was gone. The mend: 'ritual_cute_send_posted_
     events' in `q_core_application.cpp`, by hand, runs Qt's posted
     events of a type and gives how many it ran (a filter of the
     application counts them, Qt's public API alone), and
     '_finishDeletes' goes on until Qt ran none
     ('CuteMixin._runPostedRemovals'; a target file made before has
     Qt's own run, as it was). The program of a window made and
     dropped: 16 of 20 runs ended well before, 40 of 40 after; six
     runs of the test of every class over Qt3DExtras, no program ends
     badly.
  4. P12 struck: `bin/check_tests.py` runs every test file in a
     program of its own, with a line of progress, a log and the last
     lines of a file that fails ('--jobs N' for more than one at a
     time).
  5. P25 struck: the 11 defects read a second time, by me, against
     their lines in by_hand.txt: the four sequential iterators raise
     RuntimeError; QCborMap's iterators and references stand on the
     map, and what an iterator gives stands where it stood;
     'QUntypedBindable.observe' refuses None and an observer with no
     handler; QTreeWidgetItemIterator refuses None and an item in no
     tree; 'relations' and 'stationary' take the hand ritual only on
     a class of Python that writes the function itself;
     QHttpServerResponder tells the Ugly it moved from; 'insertWidget'
     takes the cell as a tuple; 'compressEvent' is left out. Nothing
     wrong found. The docstrings of QAssociativeIterator and of
     QRemoteObject's two signals were text alone.
  6. P58, one of its 4 things: 'ritual_cute_text_new', which nothing
     called, taken out of `cute_slot_object.cpp` and its sigil file.
     The 3 left are designs of Signal and Property: shown to him
     first.
  Checked on gcheap (15:26 to 15:50, stopped): Summon of every
  package, 75 of 75 target files, 2,123 ritual files, nothing left
  out, verdict OK; every test file in a program of its own, 184 of 184
  pass (23 skip something), the new ones in full there:
  `test_ledger_row6_task_tree_storage.py` 11 of 11,
  `test_ledger_row6_set_reading.py` 6 of 6,
  `test_ledger_p6_posted_removals.py` 3 of 3; the test of every class,
  9 of 10 checks, the one failing naming 'sendResponse' of
  QtHttpServer alone (HTTP, deferred). The target files of QtSensors
  and QtTaskTree are brought home.
  Checked on his PC, one core: three Summons of QtCore (the 16 rituals
  of QRangeModel stay, 'ritual_cute_text_new' gone,
  'ritual_cute_send_posted_events' new, by 'nm', nothing else);
  `qt_task_tree__storage.cpp` compiles for syntax against the header
  folder; the keep check says "same text True" for the three class
  files of QtTaskTree changed. The whole suite by `bin/check_tests.py`:
  183 of 184 test files pass (53 skip something). The one,
  `test_ledger_by_hand_conv_text.py`, failed in one test of 17, once:
  P94. The five example checks pass. Stubs measured: 128.
  P94 new: 'QAnyStringView('%1').arg(ref)', 'ref' a QStringRef of
  'two', gave ' \\x00' once in that run, and 'two' in each of 36 runs
  of the test after it, and on gcheap. The thing tested is wrong, a
  rare read of memory let go; where is not found. Nothing of the day
  touches it.
- 2026-12-14, the scrolls of the four horsemen run on his commit
  faabb0d4b (`tmp/scrolls-20261214-1312-*.zip`, read on his word; the
  reports are in `tmp/scratch/scrolls_20261214_1312/`): every one of
  the four systems says OK, with no ritual left out. Linux 75 of 75
  target files (2,122 ritual files), macOS and Intel Mac 73 of 73
  (2,069), Windows 75 of 75 (2,082). The tests of the bridges: 47
  pass on each (3 skipped on Linux); Linux's real D-Bus programs 27
  of 27. So the two things the scrolls of 12:11 named are mended on
  the systems themselves: the Bluetooth line (P61) and the two
  code-only ritual files of QtQuickNativeStyle, which macOS, Intel
  Mac and Windows no longer build a target file for. The run was
  before the work on row 6 below, which no system but Linux, here,
  has compiled yet.

- 2026-12-14, row 6, the Function Templates (his go of that day).
  Measured first (`tmp/keep/stubs/stubs_detail_20261214_1440.tsv`):
  the sorter prints "Function Templates: 54", of which 52 are no gaps
  (P92); the row is the sorter's other 2 and 10 of the unsorted, 12
  in all: QRangeModel's constructor, 'QVariant.Private.
  hasAlwaysBeenAbleToUseInternalSpace', the 3 taking QJSList,
  'QProtobufRepeatedIterator.fromList', 'QRemoteObjectNode.acquire',
  'registerType' of QtROClientFactory and of QtROServerFactory,
  'QSensorBackend.setReading', and 'onStorageSetup' and
  'onStorageDone' of QTaskTree. 5 are out of the row (12 to 7; 100
  gaps in all):
  1. QRangeModel's constructor, written and run on his PC. Qt's
     constructor is a function template over the type of the range;
     the type is taken from the list handed. 16 rituals by hand in
     `q_range_model.cpp`, 'ritual_cute_range_model_of_<name>', named
     as the rituals of each list are: a list of text, of each of the
     12 numbers and of QVariant is a model of one column,
     'QList[QStringList]' and 'QList[QList[QVariant]]' a table. A list
     or tuple of Python is made into a list of QVariant, of rows into
     a table of QVariant. Qt copies the list, as C++ handed a value
     does; the form working on a list in place (C++'s '&list') is not
     offered, and the two tree forms, which take a protocol of C++,
     stay out. A class of Python built on QRangeModel takes functions
     over, as its Cute++ class inherits the constructor template.
  2. 'QSensorBackend.setReading', written, not linked or run (P91).
     Taken out on 2026-12-08 as reaching Qt's private 'setReadings':
     that was a mistake of mine. The ritual calls Qt's public template
     alone, inside which Qt makes that call itself, and compiles with
     no access to private parts. 11 rituals more, so one for each of
     Qt's 16 reading classes; T is taken from the class of the
     reading, or named after None: 'setReading(None, QTiltReading)'.
  3. The 3 stubs taking QJSList are no gaps (row 33): qjslist.h says
     of itself 'This file is not part of the Qt API'. Their docstrings
     say so now in RitualGenerator's words, so the sorter counts them
     there (47 to 50). The two classes that hold them,
     QJSListForInIterator and QJSListForOfIterator, are of the same
     header and still have class files: not moved.
  Left, 7: 'QProtobufRepeatedIterator.fromList' (QtProtobuf) and the
  3 of QtRemoteObjects, deferred as the esoteric functionality his
  word of 2026-12-14 names, each with Python's way in its docstring
  ('acquireDynamic', 'registerExternalSchema'); the 2 of QTaskTree,
  which need a new cute class 'QtTaskTree.Storage' and can be
  compiled and run on gcheap alone, so not written blind;
  'QVariant.Private.hasAlwaysBeenAbleToUseInternalSpace', which only
  RitualGenerator's MetaTypeExpert could cover (over 100 rituals, his
  word), and which no program needs.
  Found on the way: a ritual file of a package his PC has not is
  compiled for syntax here against the header folder ('clang++
  -fsyntax-only -Itmp/scratch/cgsplit/work/headers ...', 2 seconds).
  Checked on his PC, one core: 'q_range_model.cpp' compiles; a Summon
  of QtCore (31 seconds, verdict OK, nothing left out), after which
  its target file has exactly the 16 rituals more ('nm');
  `tests/test_ledger_row6_range_model.py` 11 of 11;
  `tests/test_ledger_row6_set_reading.py` 5 of 6, the sixth, the real
  run, skipped (no QtSensors here); the keep check says "same text
  True" for the four class files. Stubs measured: 130 (132 before).
  The whole suite, each test file in a program of its own: 182 of 182
  test files pass (51 skip something). The five example checks pass.
  Three older tests named the two stubs and were corrected
  (`test_gaps_20261212_core1.py`, `test_gaps_20261212_sensors_remote.py`,
  `test_ledger_by_hand_qtcore_3.py`).
  Not done: a Summon of QtSensors (gcheap); no class run.
- 2026-12-14, the scrolls of the four horsemen he ran that day
  (`tmp/scrolls-20261214-1211-*.zip`, read on his word; the reports
  are in `tmp/scratch/scrolls_20261214_1211/`). They ran on his commit
  b9ec429e1, so with P49 and P90 and without P61.
  Linux: 75 of 75 target files built, 2,124 ritual files, nothing left
  out, verdict OK. macOS and Intel Mac: 74 of 74 built, 2,073 ritual
  files, no ritual left out, verdict GAPS for two things. Windows: 76
  of 76 built, 2,086 ritual files, no ritual left out, verdict GAPS for
  one thing. The tests of the bridges: 47 pass on each of the four (3
  skipped on Linux, which has D-Bus itself); Linux's real D-Bus
  programs 27 of 27.
  So the rituals of 2026-12-12 and after are compiled on all four
  systems, none left out: P21 struck. By name, each of the four
  target files of QtCore has the 8 rituals of 'QFuture.then',
  'onFailed' and 'onCanceled' (P90), each QtQml the 6 of QJSEngine's
  conversion (P88), each QtGrpcQuick the constructor of
  QQmlAbstractGrpcChannel (P48), and QtTaskTree is built on each.
  The two things:
  1. macOS and Intel Mac: the common header of QtBluetooth was
     refused and 'q_bluetooth_service_info.cpp' lost its line reading
     'qbluetoothserviceinfo_p.h' ("'darwin/btraii_p.h' file not
     found"); known since 2026-12-08. That line is one of those P61
     took out the same day, after the run: gone at the next run.
  2. macOS, Intel Mac and Windows: 'q_q_c2__q_native_style__source.cpp'
     of QtQuickNativeStyle left out whole, as the linker found no
     'QQC2::QCommonStyle::QCommonStyle()'. The file holds code taken
     from Qt's source and no ritual; it served the ritual files of
     QQC2's private classes, which went to the archive on 2026-12-08
     and took that constructor's code with them. These were the first
     scrolls since. Nothing uses the file: the package has no cute
     class, and it and 'q_q_c2__q_draw_util__source.cpp' were the only
     two ritual files of the library with no ritual. Both moved to
     `archive/cutienator/occult/rituals/QtQuickNativeStyleRituals/` by
     hand; the package has no ritual file and no target file now.
     After it, on his PC: the whole suite, 180 of 180 test files pass.
  With both mended, the next run of the four horsemen should say OK on
  each system; that is not seen yet.
- 2026-12-14, gcheap, on his word ("Do P61 and then gcheap"): started
  13:38, stopped 13:45, announced in the chat both times. The tracked
  tree of that hour (with P61, staged) went to `~/cutienator-d12`; the
  four ritual files gone from the repository were removed there by
  name. A Summon of every package: 75 of 75 target files built, 2,122
  ritual files, nothing left out, verdict OK. So what was written and
  not compiled is compiled: the Cute++ class of
  QQmlAbstractGrpcChannel (P48), the two plugin ritual files of
  Qt3DQuickRender and Qt3DQuickScene2D (P52), the ritual of
  QtTaskTree (P2), `q_remote_object_replica.cpp` (P61).
  Every test file in a program of its own: 180 of 180 pass, 23 of
  them skipping something (51 on his PC). Those that skip on his PC
  run whole there: `tests/test_ledger_p48_grpc_channel.py` 6 of 6,
  `tests/test_stubs_by_hand_g11_qtgrpc.py` 4 of 4 (changed blind
  twice), `tests/test_ledger_cleanup_20261214.py` 5 of 5 (P44),
  `tests/test_gaps_20261212_standins.py` 19 of 19 (P52 and 'data' of
  the Qt shell), `tests/test_stubs_by_hand_g31_qtwaylandcompositor.py`
  5 of 5 (changed blind for P49), `tests/test_ledger_p79_abstract_calls.py`
  8 of 8 (the two interceptors of QtGrpc).
  The test of every class over the whole library, 30 at once, 200
  seconds: 9 of its 10 checks pass; the one that fails names one
  ritual, 'sendResponse' of QtHttpServer (HTTP, deferred).
  P44, P48, P52 and P61 struck. The reports are in
  `tmp/keep/gcheap_checks_20261214/`. The 75 target files came home
  (`tmp/keep/gcheap_libs_20261214/`): 60 of the 65 his PC did not
  summon itself are byte for byte what it had; the other 5 (the
  packages named above, none of which his PC can open) are put in
  place, what they replaced in `tmp/keep/libs_backup_20261214c/`.
  Not done there, as it was not what he was asked for:
  PackageGenerator, the full class run, a finishing class run (P51,
  and the 5 ritual files of P61 it writes anew), P6.
- 2026-12-14, P61, on his word ("Do P61 and then gcheap"), by hand, on
  his PC. 68 ritual files read a private header of Qt: 14 a
  '...global_p.h' for a feature switch, 40 hold code taken from Qt's
  source, 14 were left, 4 of them known to need it since 2026-12-13.
  The other 10 name something the private header declares, and all
  but one for rituals no class file, test or tool calls:
  the 4 of QtBluetooth (q_bluetooth_service_info,
  q_low_energy_characteristic, q_low_energy_descriptor,
  q_low_energy_service) and q_remote_object_replica held the three
  rituals of a shared pointer of a private class Python would hold;
  q_graphs_theme two rituals removing a QQmlListProperty of a private
  QML class; q_screen the three rituals of 2026-12-06 for the native
  interfaces Qt declares in 'qpa/qplatformscreen_p.h', of which there
  never was a cute class. Each lost those rituals, their sigils and
  the line reading the header (`tmp/keep/p61/p61_take_out_20261214.py`,
  on 'RetakeExpert.takeOut'); 'QScreen.nativeInterface' lost the three
  from its table. Two were whole ritual files of classes Qt declares
  in private headers alone, with no cute class: q_pixmap_cache__key_data
  (QtGui) and q_near_field_target__request_id_private (QtNfc) went to
  `archive/cutienator/occult/rituals/`, as the private classes did on
  2026-12-08. The tenth, `cute_slot_object.cpp`, keeps its header:
  Signal and Slot, his exception.
  Why the leftovers stayed until now, read in RetakeExpert:
  RitualGenerator writes none of those rituals any more (asked in
  memory for QLowEnergyDescriptor and QBluetoothServiceInfo, on the
  readings his PC has), and a shipped ritual RitualGenerator neither
  writes nor leaves out marks its file as hand work, which is then
  never written anew. So the 5 generated files are not marked as hand
  work now (a comment in `by_hand.txt` says what was done): the next
  finishing class run writes them anew. q_screen and
  q_remote_object_replica were hand work before and stay so.
  Checked: each of the 6 changed ritual files his PC can compile
  compiles by itself; a Summon of QtGui, QtBluetooth, QtGraphs and
  QtNfc, one core, 72 seconds, verdict OK, nothing left out; by 'nm'
  each new target file lacks the rituals taken out and nothing else
  (QtGui 13, QtBluetooth 12, QtGraphs 2, QtNfc 4). The old ones are in
  `tmp/keep/libs_backup_20261214b/`. The whole suite: 180 of 180 test
  files pass, one test more
  (`tests/test_function_templates_rest_gui_qml.py`). The test of every
  class over the four packages (330 class files): 8 of its 10 checks
  pass, and the 2 that fail name what they named before, HTTP
  (deferred) and the 29 rituals of QtPdf his PC cannot compile (the
  machine: its QtPdf is version 6.140.0). The five example checks
  pass. Not compiled: q_remote_object_replica, as his PC has no
  QtRemoteObjects; P61 stays 'unchecked' for it until gcheap.
  A lesson: Qt's source is on his PC, whole, in
  `tmp/keep/qt_source/everywhere/`, with the readings of 44 packages
  in `tmp/scratch/cgsplit/work`: RitualGenerator can be asked there.
- 2026-12-14, P49 and P90, on his word of that day to both ("yes to
  both"), by hand, on his PC.
  P49 struck. 'data', 'constData', 'begin', 'cbegin' and 'constBegin'
  of QByteArray give every byte of the array as 'bytes', as many as
  'size()' says, as 'bytes(array)' does: 'QByteArray(b"a\0b").data()'
  gave 'a', and bytes that are no text raised UnicodeDecodeError.
  'end', 'cend' and 'constEnd' give b'': they read on past the end. A
  null array gives b'' from each. No ritual changed. What read the
  text follows: CutiePy's `_ide_window.py` reads its layout by
  'bytes(...).decode()'; `tests/test_stubs_by_hand_g31_qtwaylandcompositor.py`
  and `tests/test_stubs_by_hand_g11_qtgrpc.py` (both skip here: changed
  blind). `tests/test_ledger_p49_defaults.py`: 2 tests more, 11 in all.
  P90 struck, its 3 gaps out of row 6 (15 to 12; 105 gaps in all).
  'QFuture.then', 'onFailed' and 'onCanceled' take a function of
  Python, in the shape their stubs proposed: 8 rituals by hand in
  `q_future.cpp` run Qt's public function templates on a QFuture<void>
  made of the state of the future, with a functor around two functions
  of C that Python hands over, as 'ritual_cute_future_set_continuation'
  of 2026-12-06 does. 'then' is called with the cute QFuture, 'onFailed'
  and 'onCanceled' with nothing; each gives a QFuture<void>, and what
  the function gives back is not used, as for 'setContinuation'.
  Beside the forms the stubs named (a QObject context first, a
  QtFuture.Launch first), Qt's form with a QThreadPool first is
  written: a QThreadPool is a QObject, and would else be taken for a
  context. 'unwrap' stays a stub. The ritual file compiles with access
  control on: Qt's public API alone.
  A Summon of QtCore on his PC, one core (within his word of
  2026-12-14 for it): one ritual file compiled, 7 seconds, verdict OK,
  nothing left out; by 'nm' the new target file has the 8 rituals more
  and nothing else differs. The old one is in
  `tmp/keep/libs_backup_20261214b/`.
  `tests/test_ledger_p90_future_then.py`, 19 tests: work that has
  ended, that ends later, that is canceled, that ends with a
  QException; real work of a help engine in its own thread; a policy,
  a pool, a context, a context Qt removes first; what a function
  raises; what is refused; and that Python lets go of every function.
  Seen there, and read in Qt's header: Python holds the function of
  'then' and the QFuture until the work has ended, so a QFuture nothing
  else names is still handed over; Qt keeps one function for a future,
  so a second takes the place of the first, whose QFuture ends
  canceled; Qt's 'waitForFinished' may run in the waiting thread what
  a pool has not begun. `tests/test_ledger_by_hand_future.py` and
  `tests/test_gaps_20261212_core2.py` name 'unwrap' alone as a stub.
  Stubs measured: 132 (135 before). The whole suite, each test file in
  a program of its own, one core: 180 of 180 test files pass, after
  P49 alone 179 of 179. The five example checks pass after each.
- 2026-12-14, a Summon on his PC, one core (his word, asked whether to
  start gcheap: "If you can manage with One core on my machine, please
  do"). `bin/check_summon.py` through
  `tmp/keep/summon_local/summon_one_core.py`, which has 'os.cpu_count'
  answer 1, under 'taskset -c 7' and 'nice'. His PC has Qt 6.12.0 with
  its private headers and clang 23.1.5, and 5 of the 9 packages whose
  ritual files changed in the night: QtCore5Compat (20 ritual files, 7
  seconds), QtQml (42), QtMultimedia (36), QtCore (312) and QtGui (244),
  654 ritual files in about five minutes, each target file built with
  nothing left out. The old target files are in
  `tmp/keep/libs_backup_20261214/`.
  His PC has no Vulkan headers, so QtGui first lost its 169 Vulkan
  rituals; compiled again with 'CPLUS_INCLUDE_PATH' naming
  `tmp/scratch/vulkan_headers/include` (the tarball the workflows
  fetch) it has them. By 'nm', each of the five new target files
  differs from the one it replaces by the rituals of the night alone:
  QtQml the six of P88, QtCore5Compat the constructor of P46, QtCore
  the copy constructor of QStaticByteArrayMatcherBase, QtGui Qt's own
  'fixup' more and the two 'nativeInterface' rituals of P30 less,
  QtMultimedia the constructor of QVideoFrame.
  P88 struck: `tests/test_ledger_p88_js_engine_templates.py`, 13 of 13
  pass, the 4 on Qt's private conversion among them (a QPoint read
  back, a JavaScript array as a 'QList[int]', an object as a dict, a
  text as a QDate; a text read as a QPoint raises TypeError, as the
  test expected). P46 struck: `tests/test_ledger_p46_entity_resolver.py`,
  7 of 7.
  The whole suite, each test file in a program of its own
  (`tmp/keep/summon_local/each_test_file.sh`), five minutes on one
  core: 179 of 179 test files pass (51 of them skip something, for
  packages his PC has not).
  The test of every class, 'CUTIE_WALK_WORKERS=1', over the five
  packages (699 class files, 17 minutes) and over QtWidgets, QtDesigner,
  QtScxml, QtPositioning, QtPdf and QtGraphsWidgets (281 class files, 9
  minutes): no call ends a program, none hangs, none raises
  unexpectedly, every program ends well. What it names: the ritual of
  'QHttpServer.sendResponse' (HTTP, deferred), and 29 rituals of QtPdf
  left out on his PC (below).
  Found by it, of his PC alone: two target files from gcheap did not
  open here. QtGraphsWidgets asked for libQt6DataVisualization, which
  his PC has not; compiled here it opens, with all 288 rituals. QtPdf
  asked for a function his Qt has not: his PC's QtPdf and QtWebEngine
  are version 6.140.0 beside a Qt 6.12.0. Compiled here it opens with
  165 of its 206 rituals; the ritual files of QPdfLink and
  QPdfSelection read a private header that lies under another version
  there, and are left out. Not forced: they hold code taken from the
  source of Qt 6.12.
  Still waiting for a Summon where the packages are (gcheap): QtTaskTree
  (P2), QtGrpcQuick (P48), Qt3DQuickRender and Qt3DQuickScene2D (P52);
  and to run there: P44 (QtProtobuf), the tests of QtGrpc, 'data' of
  the Qt shell. The four horsemen have not run (P21).
- 2026-12-14, later still, on his PC, one core (after his commit
  2d87942eb; gcheap not started).
  P48 written, not compiled. `QtGrpcQuickRituals/
  q_qml_abstract_grpc_channel.cpp`, by hand: the Cute++ class takes
  'channel' over, by its key, and copies the shared pointer the
  function of Python hands back (a pointer to none where it gives
  none); `ritual_ZN23QQmlAbstractGrpcChannelC1EP7QObject` makes one.
  The class file: '__init__(parent)' on that ritual, 'channel' an
  abstract method ('AbstractCute'), and in '__virtual_functions__' as
  the first function of the kind 'shared' ('CuteMixin._handShared').
  With it, as the serializers of P44: both '__init__' of
  QGrpcHttp2Channel make the channel at once and set its delete
  ritual. A channel made in Python was nobody's, and what takes a
  channel as a shared pointer refused it, 'QGrpcOperation' and
  'QGrpcClientBase.attachChannel' among them, so a program could use
  no channel it made itself.
  `tests/test_ledger_p48_grpc_channel.py`, 6 tests: 2 pass here, 4
  need QtGrpc and QtGrpcQuick. `tests/test_stubs_by_hand_g11_qtgrpc.py`
  changed blind: its helper no longer shares the channel by hand, and
  'test_operation_refused' expects a channel Python made to be taken.
  `tests/test_gaps_20261212_small_parts.py` adapted. Row 9: 7 -> 6;
  row 16: 16 -> 15 (the sorter's own count of row 16 is 17 on this
  day and did not agree with the table before: the next full
  measurement sets it).
  'data' of QWaylandQtShellSurface and of
  QWaylandQtShellQuickExtension written by hand, as that of
  QWaylandXdgSurface: both were stubs saying Python cannot take a
  'QQmlListProperty<QObject>', which it can since 2026-12-07, and both
  ritual files had the rituals all along. No C++. The two were in no
  row of the table (the sorter's row 13, taken for 0 on 2026-12-13).
  `tests/test_gaps_20261212_standins.py`, 2 tests, one skips here.
  Stubs measured: 135 (138 before the day's second commit).
  P47 looked at and left: see its entry. P89 and P90 new: both were
  written in docstrings as waiting for his word and stood in no row.
- 2026-12-14, later, on his PC, one core (after his commit 9a611712e;
  gcheap not started): the small rows of hand work, each claim of the
  cleanup checked before a change.
  P30 done. Three stale texts: the heading of
  `archive/tests/removed_20261212.py` (the Vulkan numbers); the example
  of the class docstring of QQmlListProperty, which appended a
  QQuickRotation, a class that is gone (a class of the program built on
  QQuickTransform now, run); and QWindow.nativeInterface, which was
  more than a text: Qt declares every native interface of a QWindow in
  its private header 'qpa/qplatformwindow_p.h' (six classes of
  'QNativeInterface::Private'), so since 2026-12-08 no class could be
  handed to it, and its ritual file still shipped five rituals of the
  template for those private classes and read that header. The five
  rituals, their sigils and the line reading the header are out, by
  hand (Qt's public API alone; one file of P61); the cute function
  refuses every class with TypeError and says why. Not compiled:
  Summon of QtGui, which waits for one already.
  `tests/test_function_templates_rest_gui_qml.py`, 'test_window'.
  P57 done but for two that are no faults. Done: the docstring of
  QDirListing.DirEntry says an entry holds its listing; the skip of
  `test_gaps_20261212_standins.py` no longer hides a part Summon tried
  and refused; the application helpers of three more gap test modules
  make a QApplication (the other three did already); the stale
  docstring of `test_stubs_by_hand_g24_qtprintsupport_more.py`;
  `test_dev_tooling_yolo_dev.py` removes its folder file by file; the
  skip of 'test_qt_own_subclasses_made' says what Rituals said of each
  class. No faults: "built" said of Summon's work in docstrings of
  tests (CLAUDE.md itself says Summon builds the target files, and
  Rituals' own messages say so); and the made-up heading of
  `test_integrate_20261212_other5.py` saying "the generator", which
  copies the sentence 113 shipped ritual files carry in their
  heading, written by hand in each and by no tool.
  P41 struck, stale: the full class run of 2026-12-13 (247bfd498)
  wrote both class files of QQmlSA and left the line that brings in
  'Iterator, List' as the hand left it.
  P29 struck: see the note added to the entry of 2026-12-12.
  P51 looked at, not struck: see its entry.
  P52 written, not compiled: the two hand rituals are
  `ritual_cute_quick3d_render_plugin_register_types_own` and
  `ritual_cute_quick_scene2d_plugin_register_types_own`, in the ritual
  files, the sigil files, the class files and the test; the comment
  over 'registerTypes' of the first says that Rituals opens
  libQt63DQuickRender itself on Linux.
  P27 done: `RetakeExpert.retake` names, under 'keysLeft', the
  functions the Cute++ class RitualGenerator writes would take over,
  also for a ritual file edited by hand that ships no Cute++ class
  (220 of the ritual files by_hand.txt marks ship none); it named them
  only where one was shipped. A change of what the tool reports, none
  of what it writes. `tests/test_integrate_20261212_other8.py`, one
  test new, and its two tests that took 'changed' or 'kept' take
  'kept' alone.
  P28 done: the test of a call with a starred argument is in
  `tests/test_dev_tooling_classgen.py`
  ('test_starred_call_has_no_count'); the one in the scratch folder
  was lost.
  Seen with P53, and done: 'clone' of QTreeWidgetItem,
  QListWidgetItem, QTableWidgetItem and QStandardItem gave a copy
  that belonged to nobody and was never removed. Qt leaves the copy
  to the caller, so it is Python's own now ('Ugly.takeBack') and is
  removed when its cute object goes; handed to Qt, as to a widget or
  a model, it is left to Qt, as any item. Where Qt calls the 'clone'
  of a class of a program, what it gives is left to Qt, as before.
  `tests/test_ledger_clone_items.py`, 5 tests, each in a process of
  its own.
  Seen on the way, in no row yet, and belonging with P65 (who removes
  an item): an item of a class of a program that is left to Qt and
  that the program keeps no name for loses its cute object. After
  'table.setItem(0, 0, Mine())', 'table.item(0, 0)' gives a plain
  QTableWidgetItem; the same for a QTreeWidgetItem, and for what a
  program's 'clone' gives Qt. A program that keeps the item sees its
  own object.
- 2026-12-14, on his PC, one core (gcheap not started): P85 struck. It
  was no decision of his: I had filed it so without reading worktoy's
  keenum or the history of 'CuteNum'. Read first, on his word: worktoy
  core, dispatch, desc, mcls, its keenum whole (14 files), the
  enumerating classes of `src/cutienator/cute/`, and the talk of
  2026-11-18 they were made in.
  Why 'CuteNum' answers '==' as it does. worktoy's 'KeeNum' is "a is
  a": a member is equal to itself alone, and 'member == 1' is False.
  'CuteNum' keeps that among members, and adds what he asked for that
  evening for those used to other bindings of Qt, his word "tolerance"
  ("can we just implement __add__ and __eq__ so as to show tolerance?"):
  against anything that is no member it answers as its number does, so
  'dialog.exec() == QDialog.Accepted' holds, 'Qt.UserRole + 1' is 257,
  and the hash follows the number. That stays as it is.
  Where the odd answers came from. The tolerance handed the number on as
  a plain 'int', also to a cute object: 'member == brush' asked the
  QBrush about the number 2, and its signatures take a plain number as
  the member of the first enumerating class that has it, here the
  colour black. That is the hole the door closes for every other call
  ('DoorNumber': the number of a member of one enumerating class must
  not turn into a member of another), open at '==' since a cute class
  writes a fallback of its own there and so has no door. It showed only
  once cute objects took members at '==' (P72, 2026-12-13).
  The mend, in 'CuteNum.__eq__', 'CuteFlags.__eq__' and
  'CuteJoin.__eq__', two lines each: an object of a class with
  signatures (worktoy's 'BaseMeta', which every cute class is built by)
  is asked itself, with the member: 'NotImplemented', Python's word
  for "ask the other side". Against everything else the answer is as
  before. Now 'Qt.BrushStyle.Dense1Pattern == brush' is what
  'brush == Qt.BrushStyle.Dense1Pattern' is, True, and
  'pen == Qt.BrushStyle.Dense1Pattern' is False on either side. The
  docstrings of the four class files of P72 that said "answers as its
  number does" say what happens now (by hand, names kept already).
  Not changed, the rule of signatures as it stands: a plain number or
  a name Qt named is taken where a member is, so 'pen == 2' and
  "pen == 'DashLine'" are True, and 'brush == 2' asks about the colour
  black, the first of the two enumerating classes its '==' takes.
  One thing less than before: a member compared with a cute object
  whose '==' takes a plain 'int' (QByteArray, QByteArrayView, qfloat16)
  is not equal now, where its number was handed over.
  Checked here: the new tests fail on the committed code and pass with
  the mend (`tests/test_cute_cute_num.py`, `_flags.py`, `_join.py`, 3
  tests more and lines in 3; `tests/test_ledger_p72_members_by_
  reference.py`, 2 tests more); 44 test files that touch enumerating
  classes or comparisons, 523 tests, all pass; the five example checks
  pass; ClassGenerator keeps the four class files as they are. Not run:
  the whole suite and the test of every class, which are gcheap's.
  He committed it as `feb631993` and said "ok good, please carry on".
  Then, the same night, what of the ledger his PC can do:
  P79, 7 of its 11 written by hand, each the call to Qt for an object
  Qt made, with the refusal 'Qt has none of its own' on an object of a
  class of a program: 'readData' of QIODevice (run on the device a
  QDataStream makes for itself), 'load' of QScxmlCompiler.Loader (run
  on the loader 'compiler.loader()' gives: it reads a file, adds an
  error for one that is not there, takes None), 'nativeEventFilter' of
  QAbstractNativeEventFilter, 'simplifySelection' of
  QDesignerFormWindowInterface and 'promotedClasses' of
  QDesignerPromotionInterface (Qt hands out none of these three, so
  each is run on an object of a class of Python told to pass for one
  Qt made: the call goes through the ritual into C++ and comes back to
  the function the class wrote), and 'onInitialMetadata' and
  'onTrailingMetadata' of the two interceptors of QtGrpc, written in
  the same shape and run nowhere: his PC has no QtGrpc. A reference
  Qt reads and may change is handed as a value, so the object stays
  Python's own. Left: the four of QWindowsMimeConverter.
  `tests/test_ledger_p79_abstract_calls.py`, 8 tests.
  P2, one of 7: QStandardPaths cannot be made, and its '__init__' says
  so with TypeError, by hand; it named the copy constructor C++ writes
  for a class whose constructor Qt declares private.
  `tests/test_ledger_p2_standard_paths.py`, 3 tests. The other 5 that
  are hand work need a ritual written and a Summon.
  P86, cause read, see its entry; nothing changed.
  Checked here: 9 test files around this work pass (155 tests, 10
  skipped); ClassGenerator keeps the 8 class files as they are.
  Not touched, as they need gcheap: P6, P61, the 5 of P2.
  Then on his word "I want you to work more here so you have more to
  send to gcheap", the same night, by hand. My sentence to him before
  it, that everything left needs gcheap, Windows or his word, was
  wrong: the table has many rows of hand work.
  P20 struck, stale. P26 done: the line 'known = None' in
  'Rituals.keepGiven', so an ended thread of the same number is let go
  of with the lock held no longer and before the look whether the
  value stayed; 2 tests, which fail without it. P54 done:
  'CuteMixin._checkGivenBack' refuses an object given back for Qt to
  take that Python does not own alone, where Qt would remove it twice;
  the docstring of '_writeReferences' says the result is checked
  after. P43 done: 'Ugly.isGoneAt', and 'QVariant._findObject' raises
  RuntimeError for a QObject Qt has removed, where the program ended
  (139). P50 done: 'copy.copy' and 'copy.deepcopy' of a QStringView
  and of a QFuture; the rituals copying a QFuture of a type were there
  since 2026-12-12. P44 written, not run (no QtProtobuf here).
  Found on the way and mended: a QStringView made of a text read
  freed memory after its first use (the ritual made the view of a
  QString made for the one call); it keeps its letters now. And P88,
  the templates of QJSEngine, see its entry.
  P2: 4 rituals written with their sigils, not compiled; see its
  entry. `tests/test_ledger_cleanup_20261214.py`, 5 tests (1 skipped
  here); a test more in `tests/test_ledger_by_hand_future.py` and in
  `tests/test_cute_cute_mixin.py`.
  Then on his word "Implement the QML necessary privates like for
  Signal/Slot", after a compaction: P88 built as far as his PC goes.
  Six rituals by hand on the private functions of QJSEngine that Qt's
  public templates call, his second exception to Qt's public API
  alone, and the hand functions of QJSEngine in Qt's order again for a
  class that is none of the five; see its entry, which moved from
  "Waiting for his word" to "Changed and not checked to the end". Not
  compiled: nothing is compiled on his PC.
  P53 done, by hand. An item Qt takes out and hands to the caller is
  Python's again and is removed when its cute object goes:
  'QTreeWidgetItem.takeChild', 'takeChildren', 'removeChild',
  'QTreeWidget.takeTopLevelItem', 'QListWidget.takeItem'. The
  cleanup's own road, 'Ugly.setDeleteRitual' on the item, does not go:
  an Ugly disowned refused a delete ritual for good. So 'Ugly' has one
  function more, 'takeBack', for an object Qt hands back to the caller
  (refused for a QObject Qt watches); 'setDeleteRitual' refuses as
  before. Found while testing, a fault my first version would have
  brought: the children moved by 'other.addChildren(top.takeChildren())'
  went with the list, as nothing left the items of a cute list handed
  over to Qt (a list of Python does). So 'addChildren',
  'insertChildren', 'addTopLevelItems' and 'insertTopLevelItems' are by
  hand too and leave each item of the list to Qt.
  `tests/test_ledger_p53_taken_items.py`, 7 tests, each in a process
  of its own; 2 tests more in `tests/test_occult_ugly.py`. Seen on the
  way and not touched: 'clone()' of a QTreeWidgetItem gives an item
  Python does not own, so a clone the program drops is never removed.
  P45 done, by hand. A class of a program built on
  QNmeaSatelliteInfoSource can write 'parseSatellitesInUseFromNmea' and
  'parseSatelliteInfoFromNmea' anew: both are in the table of the
  class file now, on the kinds 'list reference' and 'enum reference'
  of 'CuteMixin', and the table of what is left out is gone from the
  class. `tests/test_integrate_20261212_other2.py` runs on the class
  as it is, where it had a table of its own put in its place, with 2
  tests more (the table; the first function written by a program and
  called by C++); a ritual that is not there skips its test, where it
  failed it. `tests/test_gaps_20261212_small_parts.py` follows.
  P49 done but for one part, by hand, each call below refused before.
  QByteArray: 'number(2.5)' and 'setNum(2.5)' (format 'g'),
  'leftJustified(5)' and 'rightJustified(5)' (a space), 'toHex()',
  'toPercentEncoding()', 'percentDecoded()' and 'fromPercentEncoding(x)'
  ('%', empty arrays), each by a stacked overload; 'append', 'prepend',
  '+=', 'push_back' and 'push_front' take text of more than one
  letter, by Qt's function taking 'const char *'. QString: 'number'
  and 'setNum' of a float. QLatin1String: its letters are read as
  many as 'size()' says and as Latin-1 ('QLatin1String("héllo")' had 6
  letters and read back as "hÃ©llo"; a view of a part read past its
  end), the constructors hand Latin-1 and refuse what does not fit,
  and the constructor taking where a text begins and where it ends is
  a stub. QPicture.data gives bytes. QWindow.setParent keeps the cute
  side. `tests/test_ledger_p49_defaults.py`, 9 tests. Left for his
  word: what 'QByteArray.data()' gives, see the entry.
  P55 done. 'CuteMixin' reads a table of the class,
  '__virtual_turns__', for a function Qt calls whose result it has no
  kind to turn: QAccessibleInterface names '_handRelationsToQt' for
  'relations' there, QWindowsMimeConverter '_handFormatsToQt' for
  'formatsForMime', and neither writes '_createTakenCall' anew any
  more. What is said of a call names the function of the program. A
  test more in `tests/test_cute_cute_mixin.py`; the one of
  QWindowsMimeConverter is not run, Windows alone.
  P56 done: 'QFuture.begin', 'constBegin', 'end' and 'constEnd' give a
  cute 'QFuture.const_iterator', one class for the iterators of every
  type of result, on the rituals written for it on 2026-12-12, which
  today's target file of QtHelp has: 'it[0]' reads, 'it += 1' and
  'it + 1' step on, '==' and '!=' compare, 'for result in it' gives
  each result. A step back has no ritual and says so. Row 12 is 29
  now, 111 gaps in all: measured again with the two scripts of "How it
  is measured", whose detail has these 4 stubs gone and nothing new
  (`tmp/keep/stubs/stubs_detail_20261214.tsv`, 139 lines; the last
  commit gives 143). `tests/test_ledger_by_hand_future.py`, 3 tests
  more.
  P46 written, not compiled. CuteQXmlEntityResolver takes
  'resolveEntity' over, by hand, and 'ritual_ZN18QXmlEntityResolverC1Ev'
  makes one; the class file has '__init__' on it in the place of the
  stub (row 9 is 7 now, 110 gaps in all, 138 lines of detail) and
  'resolveEntity' in its table, the input source as an 'address given
  back'. Not in the cleanup's words, and found by running it:
  'resolveEntity' is an abstract method there now, as 'errorString'
  is, so worktoy holds a class to writing it; that left
  QXmlDefaultHandler, which Qt builds on the resolver and which had
  the resolver's function, unmade ('MissingImplementation'), so it has
  Qt's own 'resolveEntity' by hand, on a ritual its ritual file had
  all along, and the table of what is left out moved to it.
  `tests/test_ledger_p46_entity_resolver.py`, 7 tests: 3 pass here, 4
  stand on the new constructor ritual and skip.
  P23 done: a test of 'Signal._findFormType' in
  `tests/test_cute_signal.py`, each of its five roads.
- 2026-12-13 night, on his PC and on gcheap (started 22:19, on his
  word of the evening, taken up after his "/compact"): the owed work in
  its order.
  P3 done. `QDomNodeList.const_iterator` is written by hand, the class
  Qt writes as 'It' and names 'const_iterator': 'begin', 'cbegin',
  'constBegin', 'end', 'cend' and 'constEnd' give it, where each raised
  MissingVariable. Qt writes four operators on it ('*it', '++it',
  '--it', 'it == other'), so it steps one node at a time; in Python
  they go by the names of every iterator written by hand: 'it[0]',
  'it += 1', 'it -= 1', 'it + n', '==', '!=' and 'for node in it', on
  four rituals written by hand (`ritual_cute_dom_node_list_iterator_at`,
  `_equal`, `_step`, `_plus`). The class names its '__qt_class__', and
  PackageGenerator gives the `__init__.py` of QtXml with its late name
  as the hand wrote it (every package: changed 0, new 0, removed 0).
  Seen on the way, Qt's own: for a node with no children Qt's 'begin()'
  does not equal 'end()' and '++' leaves it where it is, so C++'s own
  loop over such a list would not end; Python's walk ends where the
  iterator stands at no node.
  `tests/test_ledger_p3_dom_node_list_iterator.py`, 13 tests.
  P62 done for all 35 classes. Of the last 8, three needed no hand:
  they were never handed to 'RitualGenerator.retake', which wrote their
  ritual files anew (Qt3DAnimation's QAbstractAnimation, QCanBus,
  QVirtualKeyboardDictionary). Five ritual files a hand had worked on
  got their Cute++ class by hand, from the whole file RitualGenerator
  writes now, written into a scratch folder (`tmp/keep/p80/p62_run.py`
  with WHOLE set), with the hand's own work kept: QHelpContentWidget,
  QHelpIndexWidget, QOAuth1, QQmlTypeNotAvailable and
  QWaylandInputMethodControl; the rituals written by hand that make a
  QQmlTypeNotAvailable and a QWaylandInputMethodControl make an object
  of the Cute++ class now. The 8 class files are those of the class
  run. With them came 6 of the 13 rituals of P2. Summon of the 8
  packages: 8 of 8 target files built, nothing left out. Qt calls
  'event' written anew in a class of a program built on QOAuth1 and on
  QQmlTypeNotAvailable (3 tests more in
  `test_ledger_p62_implicit_destructor.py`).
  P83 done. 'copy.copy', 'copy.deepcopy' and 'X(other)' of a
  QXmlInputSource and of a Qt3DRender.QTextureData raise TypeError, by
  hand; both calls are out of `tests/library_walk_qt_ends.json` (713
  left). `tests/test_ledger_p83_copies_refused.py`, 4 tests.
  P72 done. It was 22 functions in 6 class files; 9 more had been
  written by hand on 2026-12-12. By hand: 'x == member' and
  'x != member' for a QPen (Qt.PenStyle), a QBrush (Qt.GlobalColor,
  Qt.BrushStyle), a QLocale (QLocale.Language) and a QGrpcStatus
  (QtGrpc.StatusCode), and the constructors of QWebEngineHttpRequest
  (which could be made by a copy alone) and of QOpcUaAxisInformation;
  each hands Qt the address of a number of C of the type the enum is
  kept in. `tests/test_ledger_p72_members_by_reference.py`, 8 tests;
  the one of QOpcUaAxisInformation runs on neither machine, as neither
  has QtOpcUa. What it showed of a member on the left of '==' is P85.
  P84 explained, and P13 with it, which was the same: the variable
  DBUS_SESSION_BUS_ADDRESS names a socket that is not there inside the
  sandbox my session runs in, so Qt has no session bus and 'connect'
  gives False. The machine, not cutienator; the test now skips where
  'QDBusConnection.sessionBus().isConnected()' is False, with what Qt
  said.
  P82 looked at, not mended: see there.
  P61, the compile trial. Of the 12 ritual files that read a private
  header of Qt and name nothing it declares, 8 lose the line, by hand
  (q_logging_category, q_variant__private, q_custom_series,
  q_http_server_request, q_ssl_configuration, q_list_of_ids,
  q_serial_port_info, q_file_dialog), and 4 keep it:
  q_variant__private_shared needs the code of four functions the
  header holds, and the three `cute_namespace_meta_objects.cpp` of
  QtLocation, QtQuick and QtQuick3D name a namespace the header
  declares. A lesson of the trial: Summon compiles a ritual file with
  the headers of every ritual file of its package read first, so a
  Summon alone does not tell whether a file needs a line of its own
  (QtLocation's passed that way and needs its line); each file was
  compiled by itself as well (`tmp/keep/p61/p61_alone.py`). Left of
  P61: the 19 files that name something their private header declares.
  P67 solved, on Linux, the one system that has the fault. Measured on
  the names each of the 172 shared objects of Qt's own kit defines
  (`tmp/keep/p67/clashes.py`): QtGraphs defines 389 names QtCharts
  defines too and 675 QtDataVisualization defines too; no other two
  share one. Linux has one list of names for a whole process, so the
  target file of the part opened second called the code of the part
  opened first: with QtCharts brought in first, 'append' of a
  QLineSeries of QtGraphs ended the program. And the shared objects of
  Qt's own kit look their own tables up through that one list too (the
  table of the functions of a class, its list of methods), so an object
  of QtGraphs got those of QtCharts; the Qt of his PC, which Arch
  builds otherwise, does not. Now `Linux.getOpeningMode` has the target
  file of a part that has one of the three among its Qt shared objects
  opened with 'RTLD_DEEPBIND', which looks a name up in the file and in
  what it names as needed first, and `Linux.prepareOpening` opens the
  Qt shared objects of the three, and those naming one as needed, the
  same way. Every other part is opened as it was. macOS and Windows
  bind each name to its library already. A QML plugin of one of the
  three, which Qt opens itself, is not covered.
  `tests/test_ledger_p67_two_libraries.py`: in both orders the program
  ends well and each series is of its own library, on his PC and on
  gcheap; 4 tests more in `test_occult_linux.py`.
  P6 narrowed, not solved: see there.
  P63 done, and gap row 26 with it: the four classes of
  QtWaylandCompositorQtShell (QWaylandQtShell, QWaylandQtShellSurface,
  QWaylandQtShellChrome, QWaylandQtShellQuickExtension) are cute
  classes, where they were the last four stand-ins. RitualGenerator
  wrote their four ritual files, 161 rituals, each carrying Qt's text
  of the header no Qt installs (`tmp/keep/p80/p62_run.py` with WHOLE
  and ANY set); Summon joined the target file to Qt's QML plugin, 1 of
  1 built, nothing left out; ClassGenerator wrote the four class files
  in a full class run that counted the four as cute
  (`tmp/keep/p80/p80_run.py` with EXTRA set), and no other class file
  changed with them. The docstrings a hand wrote into the stand-ins on
  2026-12-12, saying why there was no cute class, went with the
  stand-ins, and their four lines of `by_hand.txt` with them. On
  gcheap each of the four is made, answers, and a signal of one
  reaches Python; his PC's Qt has no such plugin, so there each raises
  NotImplementedError at its first use, as any part not installed
  (`tests/test_gaps_20261212_standins.py`, 2 tests in the place of the
  one that expected stand-ins). What it showed of a class built on
  QQuickItem is P86.
  On the final state, gcheap: 170 test files, 2,033 tests, 94 skipped,
  all OK. PackageGenerator over every package: 145 packages, changed
  0, new 0, removed 0, raised 0. The full class run: 2,046 of the
  2,050 class files written, 4 raised (P82), and every piece of the
  night's hand work kept as it is. The test of every class, 23:45: 1 of
  its 10 tests fails, where 3 did: 7 rituals no sigil file lists (P2).
  Every program ended well in that run; in the run of 23:06 the plain
  Qt3DWindow ended badly, and at 22:40 the quick one (P6: by chance).
  On his PC, one core: the 14 test files touched, all OK, and the five
  example checks, all OK. gcheap ran 22:19 to 23:47.

- 2026-12-13 evening, on gcheap, after the entry below (gcheap ran
  18:55 to 19:47 and is stopped). P80, the full class run
  (`tmp/keep/p80/p80_run.py`, 6 workers, 1,388 s): 2,042 of the 2,046
  class files written, 4 raised (P82), 295 meetings with hand work,
  all kept. Brought home with `tmp/keep/p80/bring_back.py`: 1,632
  class files changed. Beside what P80 named, the largest change is
  the rule of 2026-12-12 for an address where Qt writes more than one
  number ('FunctionPlan._isNumbersWritten'): 'glGetIntegerv(pname,
  params)' and about 1,750 functions like it in the classes of OpenGL
  now take the memory Qt writes into, where they took nothing and
  handed Qt room for one number.
  P62: the class run made 35 class files name a take ritual their
  ritual file lacks. `tmp/keep/p80/p62_run.py`, 'RitualGenerator.retake'
  for those 35: 23 ritual files written anew, 8 changed, 4 kept;
  Summon of the 14 packages concerned, 13 target files built (gcheap's
  Qt has no QtCoap), nothing left out; ritual files and target files
  brought home. 27 of the 35 classes have their Cute++ class: a class
  of a program built on QStringListModel writes 'data' anew and Qt
  calls it (a test more in `test_ledger_p62_implicit_destructor.py`).
  8 are left, their class files put back as committed:
  QHelpContentWidget and QHelpIndexWidget (the compiler finds no
  'QtTools/qttools-config.h'), QQmlTypeNotAvailable and
  QWaylandInputMethodControl (ritual files a hand worked on, with no
  Cute++ class), and Qt3DAnimation's QAbstractAnimation, QOAuth1,
  QCanBus and QVirtualKeyboardDictionary (their ritual files were
  changed and still list no take ritual).
  Three tests were wrong after the class run and are mended: objects
  whose constructor is handed an object are made at once, so on a
  machine without the package the "not installed" error comes at the
  making, where `test_function_templates_rest_opcua_serialbus.py` (5
  places) and `test_gaps_20261212_sensors_remote.py` (1 place) did
  not skip yet.
  Two calls newly ended the program, both Qt's own doing (P83).
  On the final state, gcheap: 166 test files, 1,991 tests, 93 skipped,
  all OK. The test of every class, 19:45, before the last 4 class
  files were put back: 3 of its 10 tests fail: 17 rituals no sigil
  file lists (13 of P2 and the 4 put back since), 6 calls of
  QDomNodeList (P3), 2 programs ending badly (the two Qt3D windows,
  P6). On his PC, one core, every test file: 164 of 166 passed; the
  sensors test is mended since; the one left is the D-Bus receiver
  test (P84).

- 2026-12-13 evening, on gcheap (his word: "You can. Please go! Please
  keep going without asking me every 5 minutes."), started 18:55.
  The suite on the state of his commit 6973888f5: 165 test files,
  1,985 tests, 92 skipped, all OK. PackageGenerator over every package
  (`pkg_run.sh`): 145 packages, changed 0, new 0, removed 0, raised 0;
  it gives every `__init__.py` as it is, which is the check P71 still
  owed; the one stale file it keeps is `QtBluetooth/_quint128.py`
  (P78, deferred by his word).
  P5 done: the five rituals written by hand in
  `q_form_data_builder.cpp` and `q_grpc_client_base.cpp`, each
  'return (self->f(...)).release();' giving the object, as
  SmartPointerExpert writes it; Summon of QtNetwork and QtGrpc, 2 of 2
  target files built, nothing left out, 11 seconds; the two target
  files brought to his PC. `QFormDataBuilder().buildMultiPart()` gives
  a QHttpMultiPart that answers. New
  `tests/test_ledger_p5_unique_pointers.py`, 3 tests, OK on gcheap and
  on his PC; no ritual file makes a new 'std::unique_ptr' any more.
  The four of QGrpcClientBase are compiled and not called: cutienator
  has no protobuf message a test could hand them.
  P6, the second cause of QThread: `tmp/keep/p6/exec_twice.cpp`, the
  two 'exec' calls in C++ alone against Qt 6.12.0, ends with "free():
  double free detected in tcache 2" as well (with one QThread too, as
  the application goes): the end is Qt's own. Qt declares 'exec' and
  'run' protected; Python has no such rule, so the cute 'exec' and
  'run' now refuse a call from another thread than the one of the
  QThread with RuntimeError (`_refuseOtherThread`, by hand, on Qt's
  'isCurrentThread'), before anything reaches C++. In the thread, from
  a 'run' written anew, both work: 2 tests more in
  `tests/test_ledger_p6_running_thread.py` (16, all OK, on gcheap too).
  The test of every class, 19:02, on that state: 3 of its 10 tests
  fail, where 4 did. Left: 13 rituals no sigil file lists (P2), 6
  calls of QDomNodeList (P3), and 1 program ending badly, Qt3DExtras'
  quick window (P6). Gone: 'buildMultiPart' ending the program (P5)
  and the program of QThread ending badly (P6); no call ends the
  program any more, which strikes P4 as well.

- 2026-12-13, P6, a running thread holds its QThread (his word: "Yes,
  build it that way", to the three points: while its thread runs,
  cutienator keeps the QThread alive, whoever else refers to it; when
  the thread has finished, cutienator drops its reference and the
  object goes like any other; at the end of the program, cutienator
  calls 'quit' on each thread still running and waits for it, and a
  thread whose own 'run' never returns holds the program open, as a
  Python thread does). By hand in the class file of QThread
  (`src/cutienator/QtCore/_q_thread.py`): 'start' puts the QThread in
  `QThread.__running_threads__` once Qt has started its thread;
  'finished', connected once to `_releaseRunning`, and each later
  'start' drop every QThread held whose thread no longer runs
  (`_releaseFinished`: Qt's 'isRunning', which is False from the
  moment Qt emits 'finished'; Qt's destructor waits for a thread about
  to end); `_finishRunning`, set with 'atexit' at the first hold and
  so run before `CuteMixin._finishDeletes`, calls 'quit' and waits,
  100 milliseconds at a time so Ctrl+C ends the wait. A QThread
  Python did not start is not held. Before: 'QThread().start()' and
  dropping the reference ended the program with 134. Checked on his
  PC, one core: `tests/test_ledger_p6_running_thread.py`, 14 tests,
  all OK, of which 13 fail on the class file as it was; the trial
  program `tmp/keep/p6/started_and_dropped.py` ends with 0 where it
  ended with 134; the ten test files that touch QThread, signals or
  the by-hand list, 281 tests (12 skipped), all OK; no example
  program uses QThread. `ClassGenerator._keepByHand` gives the class
  file as it is, so the class run keeps the work. One start costs what it did (0.19 against 0.22
  milliseconds, the same within the noise); the first start of a
  program costs about 85 milliseconds more, once, what the first
  'connect' of any signal costs. 'QThread.start' is taken out of
  `tests/library_walk_qt_ends.json` (715 calls left): the call comes
  back now. Found on the way and NOT fixed: the test of every class
  never failed on 'start', which it left out; its program for QThread
  ends badly by 'exec' and 'run' called on two QThreads never started
  (see P6). Not run on gcheap.

- 2026-12-13, P65 for 80 classes (his word: "Yes, remove as
  recommended"). Python removes the C++ object of a class C++ cannot
  copy when its cute object goes, where nothing of Qt takes such an
  object over: the class is not built on QObject and has no function
  Qt calls itself (`ClassGenerator.isLeftToPython`, in `_canBeOwned`).
  80 classes now name their `__delete_ritual__`: QPainter,
  QSignalBlocker, QReadLocker, QWriteLocker, QTemporaryDir, QLockFile,
  QMutex, QXmlStreamWriter, QImageWriter, ... An object handed to Qt
  by its address is Python's no more, as before (`_addressOf`). Where
  its constructor is handed an object, such a class is now made at
  once, so `QSignalBlocker(o)` blocks from its own line. A sample run
  on gcheap of the 108 class files concerned (`tmp/keep/p65/`, four
  runs of about 6 minutes, 0 raised). Found by the suite and mended:
  (1) a cute class built on one left to Python inherited its ritual:
  `QTextCodec`, built on `QStringConverterBase`, was removed by Python
  and by Qt, and the program crashed as it ended. Such a class now
  names `__delete_ritual__ = None` (`isBuiltOnLeftToPython`; 7 classes:
  QTextCodec, QStringDecoder, QStringEncoder, QStylePainter,
  QPropertyNotifier, QQmlSA::ElementPass and PropertyPass); a ritual
  inherited from a class C++ can copy, as QEvent's, stays. (2) The hand
  work of 2026-12-12 had set the delete ritual itself in 7 places of 5
  class files (QStringConverterBase.State, QObjectData,
  QHttpServerResponder, QHttpServer twice, QGrpcInterceptorChain); the
  class does it now, so each became `_getUglySide()`, by hand. (3) One
  test expected a QProtobufRepeatedIterator a program made never to be
  removed; the test was wrong after the change, and is mended. Checked
  on gcheap: 164 test files, 1,973 tests, 92 skipped, all OK; the test
  of every class fails the same 4 of its 10 tests (P2, P3, P5, P6),
  none from this work. Seen on his PC: the folder of a QTemporaryDir
  goes with its object, a QSignalBlocker lets the signals through when
  it goes (`tests/test_ledger_p65_left_to_python.py`, 6 tests). The
  class docstrings of those files say it. Also in those 108 files:
  what P80 names. Reports: `tmp/keep/review/p65_20261213/`.

- 2026-12-13, three older "decisions" were none: P61 (ritual files on
  private headers: two settled designs answer 46 of 77), P62 (a
  misreading of the compiler's own destructor in CuteClassExpert,
  mended, 35 classes), P63 (QtWaylandCompositorQtShell: his rule
  "support everything" keeps the road). Each under its number above.
  The name `AbstractCute` is his ("AbstractCute rather than
  CuteAbstract I think").

- 2026-12-13, P64 done (his go "yes, fix it", and "yes, use that
  gcheap!"): a call of an abstract method on an eldritch object goes to
  Qt. `AbstractCute` (`cute/_abstract_cute.py`; his name) is
  worktoy's `abstract` with a body: to worktoy an abstract as any
  other, so a class of a program must write the method; read on an
  object it gives the function under it, the call to Qt, which refuses
  an object of a Cute++ class with NotImplementedError
  (`super().rowCount(parent)`, which gave None). ClassText writes
  `@AbstractCute`, the docstring and the body of any other function. A
  sample run on gcheap, not the full class run (my choice, said to him
  first): the 218 class files that declare an abstract method
  (`tmp/keep/p64/p64_run.py`, 453 s, 0 raised, 48 meetings with hand
  work, each kept). 865 of the 884 declarations got the call to Qt;
  the 19 kept by hand were declared with `@AbstractCute` by hand over a
  body that raises NotImplementedError (P79: 12 to write, 7 private in
  Qt). Mended by hand after the run: the comment over
  `QGraphicsItem.ItemType`, which the run dropped; 'Never' and worktoy's
  'abstract' brought in and used nowhere; `QAbstractFunctor
  .functor_cast`, which took None from the abstract 'id' for "still to
  be written" and now asks whether it is a `AbstractCute`. Besides the
  abstract methods the run brought those 218 files up to ClassText of
  2026-12-12 (P80). Checked on gcheap, which now also has the eldritch
  classes and signals, the 37 removals and the HTTP skips of the
  morning: 162 test files, 1,963 tests, 89 skipped, all OK; the test of
  every class fails the same 4 of its 10 tests as before, each a
  problem of this list (P2: 13 rituals; P3: 6 calls of QDomNodeList;
  P5: buildMultiPart; P6 and the two Qt3D windows: 3 programs ending
  badly), none of them from this work. Seen on his PC:
  `QListWidget().model().rowCount(QModelIndex())` gives 2, `.data(index,
  0).value()` gives 'b'. Tests: `tests/test_cute_abstract_cute.py`.
  Reports: `tmp/keep/review/p64_20261213/`.

- 2026-12-13, his definition of three words, by what a program can do
  with a class and by nothing else: public, a program can make one;
  eldritch, it cannot make one and can interact with one; private, it
  can do neither. A class Qt declares in a private header and hands to
  a program, as the QListModel of `QListWidget().model()`, is eldritch,
  not private. In CLAUDE.md. P64 is no decision any more: his go to fix
  it, after his commit.

- 2026-12-13, eldritch signals (his words: "Calling 'emit' on an
  Eldritch that happen to be a Signal is fine", and, when I had built
  the opposite, "timer.timeout.emit is using a Eldritch object, not
  creating it!"): the 33 signals Qt alone can emit in C++, whose last
  parameter there is 'QPrivateSignal', QTimer.timeout among them. A
  program uses one as any signal: it connects to it and emits it.
  Since 2026-12-08 emitting raised, as the ritual of each was gone; I
  first made it raise EldritchError, which was wrong and is undone.
  Now the function at each signal calls `Signal.emitThroughMeta`, new,
  which has Qt's meta-object emit the signal by its number
  ('ritual_cute_emit', the road signals declared in Python take): no
  new ritual, no Summon, no access to anything private. 33 functions
  in 15 class files, each kept by hand in its heading, a line each in
  `by_hand.txt`. P2 is down to 13 rituals. Tests: one more in
  `tests/test_cute_eldritch.py` (8 OK), `test_private_signal` of
  `test_cute_signal` emits; the test files naming these classes pass
  on his PC. Not run on gcheap. P78 deferred by his word.

- 2026-12-13, eldritch classes built (his words: "Let's go with
  Eldritch"). A class says it in its body,
  '__eldritch_class__ = True'; a class built on it is one too.
  `MetaCute.isEldritch()` tells; calling the class raises
  `EldritchError` (new, `cute/_eldritch_error.py`, an
  IllegalInstantiation of worktoy and so a TypeError). No keyword
  overrides it: an override '_root=True', built first on his word, was
  taken out the same day on his word ("Get rid of _root=True as an
  override. Let someone wanting to do this use the __new__ thing"),
  once it was clear that one made by a program is unsafe and one
  received from Qt is safe. An object Qt hands out is never refused:
  its cute object is made by 'cls.__new__(cls)', which calls no class. Not a keyword of the class statement, as
  I had shown him: on a cute class every keyword is a class info
  (Q_CLASSINFO), and a line of the body is kept by hand through a class
  run, which a class statement is not. First two: QPaintEngineState and
  QTextItem (P4), each with a line in `by_hand.txt`. Test:
  `tests/test_cute_eldritch.py`, 6 tests, OK on his PC; the test of
  every class counts such a class as one that cannot be made. Not run
  on gcheap yet.

- 2026-12-13, P2 in part (his word: "remove the Python functions whose
  C++ halfs were removed on December 8"): 37 functions taken out of 7
  class files (`tmp/keep/layout/remove_private_leftovers.py`, a line
  each in `by_hand.txt`), every one of something Qt marks private
  whose ritual went on 2026-12-08: the helper functions
  'comparesEqual_helper' and 'compareThreeWay_helper' of the iterators
  of QCborArray, QCborMap and QJsonObject (12),
  QMetaObject.Connection.isConnected_helper, the two functions of
  QVariant.Private, QCanSignalDescription.MultiplexValueRange
  .debugStreaming, and the functions reading and writing 10 private
  data members with their Fields (21: 'item' of those iterators,
  'd_ptr', 'metaTypes', and the five of QStateMachine's SignalEvent
  and WrappedEvent). Nothing used them; each name is out of its class
  docstring. Not taken out, against what I had told him: the 33
  functions of signals Qt alone emits, which are the signals'
  declarations (P2 says what is open). His word the same day: HTTP is
  deferred (P60, and five functions of QOAuth1). Checked on his PC:
  the survey of the test of every class names 46 such rituals where
  it named 83; the test files naming these classes pass.

- 2026-12-13, P11 done (his word: "Update the fucking worktoy on
  gcheap instead of taking up space in your reporting"): worktoy
  1.3.0.dev5 from PyPI put into gcheap's environment `cutienator_env`,
  which had 1.3.0-dev2; the old one is kept there as
  `~/worktoy_dev2_from_env`. `test_dev_tooling_yolo_dev` passes there
  now, so the suite fails on gcheap in 2 of 160 test files, both on
  QHttpServer.sendResponse (P10, his decision P60). gcheap up 13:38 to
  13:40.

- 2026-12-13, P1 and P76 done (his word "Yes, keep going"; gcheap
  started 13:09, stopped 13:26). P1: PackageGenerator wrote the
  `__init__.py` of every package anew
  (`tmp/keep/layout/write_packages.py`, the tree made as the finishing
  class run makes it), from the cute classes that have a class file:
  2,193, which are the public classes of the tree, every one of them
  and no other. 76 `__init__.py` changed, by names taken out alone;
  none got a new name, and no file of an enumerating class changed. 17
  packages of namespaces that held nothing with a file were removed
  (Animation of Qt3DAnimation, Debug and JobTypes of Qt3DCore, Input of
  Qt3DInput, Logic of Qt3DLogic, RayCasting and Render of Qt3DRender,
  Extras of Qt3DExtras in Qt3DQuickExtras, Render of Qt3DRender in
  Qt3DQuickScene2D, Private of QNativeInterface in QtGui, and what lay
  inside them). 68 packages now list nothing, and say so in their
  docstring: Qt writes no public class in them. No package lists a
  name without a file. One stale file stays: P78.
  P76: the example in the docstring of 59 packages written anew with
  the first names the package lists (`fix_examples.py`): 53 named a
  class that is gone, 6 were longer than 77 letters.
  Also: `PackageGenerator.writeText` gives a line that shows a type
  checker a class of a long name two lines, so no line of a package is
  over 77 letters but that of one member of QOpcUa whose name alone is
  longer; 28 `__init__.py` written so (`rerender_inits.py`, which also
  shows every one of the 186 is what the writer writes).
  Checked on gcheap after: the suite, 160 files, 1,946 tests, 157 files
  OK, failing the three of before alone (P10 two, P11). The test of
  every class: `test_every_listed_name_is_there` passes now; 4 of its
  10 tests fail, on P2, P3, the 4 calls that end the program and 1
  program that ends badly at its end. Reports:
  `tmp/keep/review/p1_20261213/`.

- 2026-12-13, P77 done: the layout of P75 checked on gcheap (his word
  "Yes pls start the gcheap and do your thing"; started 09:01, the
  tree `~/cutienator-d12` given the new Python files; its ritual files
  were the same, all 4,470, so no Summon). The suite, each test file
  in a program of its own: 160 files, 1,945 tests, 86 skipped; 157
  files OK. Failing are the three of 2026-12-12 and no other:
  `test_function_templates_rest_http` (4) and
  `test_stubs_by_hand_g17_qthelp_more` (2), both QHttpServer.sendResponse
  (P10), and `test_dev_tooling_yolo_dev` (5, on gcheap alone, P11).
  Two more failed at first and were mine: a test of
  `gap_categories.countAnonymous` whose stand-in for the tree was no
  DependencyTree, which ClassGenerator now asks for (the test mended);
  and 77 empty folders of ritual files that I had removed on gcheap
  while copying (put back; nothing of the repository). The test of
  every class, twice: 2,291 files, 2,213 classes, 1,463 made, 13,511
  calls come back, 21 refused, 6 raised: the numbers of 2026-12-12
  (13,512). Its five failing tests fail on what they failed on: P1
  (now 1,562 names), P2 (83 rituals), P3 (6 calls of QDomNodeList), the
  calls that end the program where their twin comes back (4:
  QPaintEngineState.backgroundBrush too this time, of the same cause as
  clipPath) and the programs that end badly at their end (QThread,
  Qt3DWindow, and in one run of the two Qt3DQuickWindow).
  The generators against the moved files, every one of the 145
  packages (`tmp/keep/layout/check_generators.py` with REAL=1, which
  takes as cute classes those whose file is there and compares the
  tables of each `__init__.py`, and the text of each file of an
  enumerating class): 373 texts the same, 13 differing, and none of
  the 13 by the layout. 8 packages list a namespace that holds nothing
  with a file, which PackageGenerator would drop (P1): Animation of
  Qt3DAnimation, Debug and JobTypes of Qt3DCore, Input of Qt3DInput,
  Logic of Qt3DLogic, RayCasting and Render of Qt3DRender, Extras of
  Qt3DExtras in Qt3DQuickExtras, Render of Qt3DRender in
  Qt3DQuickScene2D, Private of QNativeInterface in QtGui. In 5
  packages PackageGenerator would list 11 more names of lists
  (QtCore 5, QtDBus 2, QtWidgets 2, QtQml 1, QtCore5Compat 1), which
  only Qt's private headers give and the tree of the check read.
  gcheap stopped at 09:41, after 40 minutes. Reports:
  `tmp/keep/review/p75_20261213/`.

- 2026-12-13, P75 done on his PC (his words: "a namespace named
  QtConcurrent would be a directory with that name", "each fucking
  enumerating class getting its own file", "please repair EVERYTHING
  in cutienator to be as I have just defined"). The rule, as built:
  (1) a namespace of C++ is a package, a folder with an `__init__.py`,
  in the package of what Qt writes it in; (2) a namespace that has the
  name of its package IS that package: `cutienator/QtConcurrent/
  _median.py`, `from cutienator.QtConcurrent import Median`, and there
  is no `cutienator.QtConcurrent.QtConcurrent`; (3) each class of a
  namespace has its file in the package of that namespace, named
  without the namespace: `QtQmlCompiler/QQmlSA/_binding.py`; (4) each
  enumerating class of a namespace or of the top of a package has a
  file of its own: `QtCore/Qt/_alignment_flag.py`,
  `QtCore/_qt_msg_type.py`; (5) `__all__` lists classes, enumerating
  classes, their members and the namespaces inside; (6) a member is
  had through the package, by `__getattr__`: `Qt.AlignLeft`,
  `from cutienator.QtCore import QtDebugMsg`. The one rule of where a
  namespace lies is `CuteName.getSpaceFolders`.
  Moved, by the one-off `tmp/keep/layout/migrate_layout.py` (no class
  run, no Summon; ritual files keep their names): 331 class files (280
  into the 14 packages that are their namespace, 51 into the folders of
  35 namespaces of another name), their imports rewritten; 200 files of
  one enumerating class each, written from the 33 files of namespaces
  and the 3 `_top_enums.py`, which are gone; 203 `__init__.py` (145
  packages, 58 namespaces); 26 folders `Part/Part` and what lay under
  them removed. 345 files of the packages and 21 test files had an
  import line changed (`from .. import Qt3DCore`,
  `from cutienator import QtTaskTree`).
  Generators changed, so a later run writes the same: PackageGenerator
  (one text for a package and a namespace, `writeText`; the tables
  `__qt_space__`, `__class_files__`, `__enumerating_files__`,
  `__member_classes__`, `__space_packages__`, `__also_in__`,
  `__late_names__`), EnumGenerator (`getFileText`, `write`),
  NamespaceGenerator and TopEnumGenerator (they now say which
  enumerating classes there are and write one file each),
  ClassGenerator (`getSpaceFolders`, `getClassFile`, `getModuleName`),
  ClassText (import lines by folder depth), `gap_categories.py`.
  In cutienator itself: `CuteSpace.findInPart` reads a name of Qt
  through the packages, the first name left out where it is the name
  of the package, and is used by every such lookup (late classes,
  `__virtual_functions__`, maps, lists, sets, meta objects);
  `MetaCute` reads `__late_names__` of the package a file lies in; an
  enumerating class of a namespace says its namespace on its class
  statement, `class AlignmentFlag(CuteFlags, inside='Qt')`, and
  `getQtName()` gives 'Qt.AlignmentFlag' where code read the qualified
  name before; `QMetaObject.staticMetaObject` and `QMetaEnum.fromType`
  read `__qt_space__` of the package.
  Checked on his PC: every public name of every package before and
  after (`snapshot_names.py`, `compare_names.py`): 5,263 names hold
  what they held, none gone, none changed; new are 9 members at the
  top of packages, 17 namespaces that could not be brought in before
  (their file of enumerating classes was missing) and 342 names in
  them without a file (P1). `tests/test_ledger_p75_package_layout.py`
  (12 tests) states the rule on the tree; 60 test files run on one
  core, all OK but `test_cute_d_bus_receiver` (1 failure: the shell it
  ran in reaches no D-Bus session); the 237 modules of the five example
  programs are brought in. The generators against the moved files
  (`check_generators.py`, for QtConcurrent, QtSvg, QtQmlCompiler,
  QtNetwork and QtCore): 149 of 151 texts the same, every `__init__.py`
  of a namespace and every file of an enumerating class among them;
  the 2 that differ are the lists of classes of QtSvg and QtCore, where
  the readings on his PC, of 2026-11-26, know other classes than the
  tree of the last class run did. ClassGenerator for 4 classes of
  namespaces (`check_class_text.py`: Median and ThreadEngineBase of
  QtConcurrent, Binding and Element of QQmlSA): the import lines it
  writes have the dots of the moved files. The copy of the tree from
  before is `tmp/keep/layout/src_cutienator_before_20261213.tgz`. Not
  checked: P77.

- 2026-12-13, P74 done by hand: the members Qt writes in a namespace
  without an enumerating class. `QtConcurrent/_reduce_queue_limits.py`:
  `ReduceQueueLimits` (the name Qt's documentation gives the enum under
  Q_QDOC, so not `invented=True`) with ReduceQueueStartLimit = 20 and
  ReduceQueueThrottleLimit = 30. `QtScxml/QScxmlExecutableContent/
  _no_id.py`: `NoId` (`invented=True`: Qt writes four enums of one
  member each without a name) with NoContainer, NoString, NoInstruction
  and NoEvaluator, each -1. Each member is a name of its package, as
  C++ has it. Both files are written whole by hand, with a line in
  `by_hand.txt`; `PackageGenerator.getKeptEnumerating` lists such a
  file again from the package in the folder of
  `ClassGenerator.setKeptFolder`. The TYPEINFO flags of `qtypeinfo.h`
  and `qqml.h` are left out: only Qt's macros of C++ take them. Test:
  one more in `tests/test_ledger_by_hand_unnamed_enums.py`, 9 OK.

- 2026-12-13, row 34 closed by hand (his words "Start with the enums",
  then "invent a name for the missing nested enumerating class" and
  "document very carefully that cutienator has invented the 'ItemType'
  and why and that QGraphicsItem.Type *is*
  QGraphicsItem.ItemType.Type"): the 20 names of enums Qt writes in a
  class without a name, in 19 class files. Each enum is a CuteNum in
  the class body under a name cutienator invented, written
  'class ItemType(CuteNum, invented=True)'; ShortNameMeta binds its
  names on the class, as for every enum, so 'QGraphicsItem.UserType'
  is 'QGraphicsItem.ItemType.UserType', a member, never a plain
  number, and 'QGraphicsItem.UserType + 1' is 65537. The names:
  'ItemType' for 'Type' and 'UserType' of QGraphicsItem and the 'Type'
  of its 14 classes of Qt (Qt's own name for the same members in
  QListWidgetItem, QTreeWidgetItem, QTableWidgetItem); 'Year' for
  QCalendar.Unspecified; 'CompiledVersion' for
  QCoreApplication.ApplicationFlags; 'Limit' for
  QObjectData.CheckForParentChildLoopsWarnDepth; 'DeltaStep' for
  QWheelEvent.DefaultDeltasPerStep; 'Size' for
  QtConcurrent.Median.BufferSize. Written down in five places: the
  comment over each enum (that the name is ours, and why that name),
  its docstring, ShortNameMeta ('An enum Qt gives no name', and the
  new 'isInvented'), CuteNum's docstring, the README, and by_hand.txt
  with a line for each file. PySide6 6.12.0, asked on his PC: it has
  no class for such an enum, 'QGraphicsItem.UserType' is an 'int'
  there, and 'QGraphicsRectItem.Type' and
  'QWheelEvent.DefaultDeltasPerStep' it has not at all. No ritual, no
  Summon. Each file's heading keeps the enum by hand; ClassText still
  writes no such enum, so a class file written anew for a class not
  in the list lacks it. 'gap_categories.py' counts a name written so
  as there. Test: `tests/test_ledger_by_hand_unnamed_enums.py`, 8
  tests, OK here on one core, with the 12 test files that name these
  classes or ShortNameMeta. Measured after: 119. Qt's public headers
  of the parts not read here have no class with such an enum;
  namespaces do (P74).

- 2026-12-13, his word "add your findings into it so we have one
  centrally managed list of problems yet to fix": the section 'Problems
  yet to fix', P1 to P73 (57 of the numbers used), from the test of
  every class, the suite on gcheap, the cleanup that was stopped and
  the 14 questions kept for him. Nothing was fixed by writing it.

- 2026-12-13, measured again (one core, here). 'count_stubs.py' was
  refused by 18 stubs written by hand on 2026-12-12 whose docstrings
  did not read "Qt's 'function': reason" ('then' of QFuture, the three
  bullets of QAbstractGrpcChannel's '__init__', seven 'data_ptr' of
  QtGui, seven written "Qt's template '...'"): put into that form by
  hand, nothing else changed in them. Count: 88 stubs, all public
  (55,312 names). 'gap_categories.py' with '--work': 140 items and 47
  not a gap; 65 unsorted, placed by hand: 33 to row 12 (20 reverse
  iterators of QByteArrayView, QLatin1String, QStringView, QStringRef
  and QDomNodeList, 4 of QFuture, 4 key-value iterators of QJsonObject,
  1 range, with the sorter's 4), 11 to row 5 (QIOQnxSource and
  QQnxNativeIo 7, QGeometryView 2, QWaylandOutput 2: Qt declares them
  and defines them nowhere), 13 to row 6 (with the sorter's 2), 8
  'data_ptr' to row 4 (ruling (b)), 1 each to rows 3, 27 and 28, and
  QtTaskTree's 'When.kickerForSignal' to row 33 (its stub says it is
  no gap), which leaves 139. The table of 2026-12-08 below is kept as
  it was.


- 2026-12-12, the integration of the day's review (no measurement; the
  next one sets every row). Row 26: the stand-ins of Qt3DQuickRender's
  Qt3DQuick3DRenderPlugin and Qt3DQuickScene2D's QtQuickScene2DPlugin
  are real classes now, so public 6 -> 4, total 25 -> 23, and the
  Total 394 -> 392, 7,166 -> 7,164; both names are out of
  uncovered_names.txt. Row 33 new, not a gap and not in the total
  (gap_categories.py): the entries of `__virtual_left_out__` and the
  stubs naming a class Qt keeps out of its public API. Sorted with
  stubs_detail_20261212b.tsv on the class files of the afternoon: 45
  public, 39 of Qt Designer (QAbstractFormBuilder, QDesignerDnDItem
  Interface, QDesignerExtraInfoExtension, QDesignerFormWindowTool
  Interface, QDesignerFormWindowInterface: Dom classes of 'ui4_p.h' and
  QtResourceSet of 'qtresourcemodel_p.h'), 4 taking QRhiCommandBuffer
  (QRhiWidget and QQuickRhiItemRenderer 'initialize' and 'render'),
  QQuick3DObject.updateSpatialNode (QSSGRenderGraphObject) and
  QGeoServiceProviderFactory.createMappingManagerEngine; row 16 ('cause
  not recorded') went 53 -> 16 by it, row 3 (lists, maps, sets) 8 -> 1
  (QAbstractFormBuilder's applyProperties and computeProperties with
  their list of DomProperty, applyTabStops and saveTabStops with
  DomTabStops, QDesignerFormWindowInterface's resourceSet and
  setResourceSet, and createMappingManagerEngine, which takes a
  QVariantMap) and row 20 (a number by reference or pointer) 1 -> 0
  (QAbstractFormBuilder.layoutInfo, 'int *'): 37 + 7 + 1 = 45. The stub
  of QAbstractFormBuilder.applyProperties ("not a gap") leaves
  'Unsorted'.
  (Added 2026-12-14, P29: a reader of that evening took row 33 for 46
  and row 3 for 9 -> 1. Neither can be shown any more: both sums of
  this entry give 45, 39 + 4 + 1 + 1 and 37 + 7 + 1, and the class
  files of that afternoon are gone; sorted again on the class files of
  2026-12-14 the same measurement gives 46, on files changed since.
  The measurement of 2026-12-13 set every row anew.)
  Row 34 new (finding 40 of the headers review, DependencyTree.
  getAnonymousRecords): 20 public constants with the 44 parts read here
  (QGraphicsItem.Type and UserType, the Type of 13 more QGraphics
  classes, QWheelEvent.DefaultDeltasPerStep, QCalendar.Unspecified,
  QCoreApplication.ApplicationFlags, QObjectData.CheckForParentChild
  LoopsWarnDepth, QtConcurrent.Median.BufferSize); the tree of all 44
  parts holds 252 owners and 449 names, most in namespaces or private.
  ClassText does not write them yet. count_stubs.py finds 19 stubs
  nested in classes it missed before, so the next measurement rises by
  19.

- 2026-12-08 afternoon, the public-only course carried out (his
  decision of the morning; his answers of the day: rewrite hand work
  leaning on private API on public API, "agreed"; QMetaSequence::Iterable
  and QMetaAssociation::Iterable with their iterators count as public,
  "Include those particular objects"). Tooling: those six classes
  public; private data members closed (FieldExpert) with their Field and
  accessors (ClassGenerator); names looked up in the class's scopes first
  (RitualGenerator._findClosedClass: 'State' of QValidator::validate is
  QValidator::State; 41 public functions had been closed wrongly, as
  QIcon.addFile and QAbstractItemView.state); a private override of a
  public or protected base virtual stays open (QAbstractListModel's
  columnCount and parent, QHttpServer's handleRequest: every list model
  had turned abstract); ctypes brought in for a 'const char *' data
  member; list aliases looked up in the class's scopes
  (QComponentVector). Hand work: dropped where Qt has a public way
  (fastTryLock*, QGraphsTheme's QML lists, setTextureFunctions,
  QAbstractFormBuilder's DomProperty members); rewritten on Qt's public
  templates with a C++ lambda (QMetaObject.invokeMethod with a function,
  QHttpServer's handlers and its rule's constructors, QAbstractOAuth2.
  setNetworkRequestModifier, QGrpcInterceptorChain.add and set by
  CuteInterceptorOf<Mask>); Qt's public ordering constants as class
  values; QLatin1Char on unicode(); QTimer.singleShot with Qt's inline
  timer-type rule. Class run 6 on gcheap (~/cutienator-pub6): Summon
  73/73, nothing left out; 2,126 modules import; suite 1,284 tests,
  11 errors after the last mends, each waiting on his call; 146 tests
  of private API to archive/tests. Archived: 6,985 class files and
  8,277 ritual files; 2,343 and 2,293 stay. Open for him: tmp/keep/public_only/
  kept_on_private_20261208.md (members kept by hand on private API, the
  public functions whose hand code calls private helpers, and 54 ritual
  files that still need a private header, most for Qt's private feature
  switches or code copied from Qt's source).

- 2026-12-08, the four horsemen run 47971961116 on 4e4a99c79 (the
  mends below): every target file built again, Linux 147, macOS 145,
  Windows 145; left out Linux 128, macOS 110, Windows 110, the only one
  new S13. So S10, S11 and S12 hold. Intel Mac lost its runner 49
  minutes into the compile ("lost communication with the server"); he
  started it again, and the second try went through: 145 of 145 built,
  110 left out, the same rituals as macOS, the bridges' 45 tests OK.
  Every ritual left out, on all four systems (128, 110, 110, 110),
  lies in a ritual file the public-only course moves to archive/. Then his decision of the same
  day: the rituals
  concern Qt's public content only (private/, qpa/, rhi/, ssg/, spi/
  out; private access only case by case, as Signal/Slot), which pauses
  this ledger; see tmp/keep/public_only/look_first_20261208.md.

- 2026-12-08, the scrolls of the full four horsemen run 47950941158
  (0c5a4b39d) read: Linux, macOS, Intel Mac green, Windows red. Three
  target files not built, each for one ritual file: QtNetwork on
  Windows (S10: copied Qt lines defining what Qt6Network.dll exports),
  QtWidgets on macOS and Intel Mac (S11: ritual_meta_type_
  QTableWidgetPrivate needs QAbstractScrollAreaPrivate, which macOS's
  QtWidgets does not export). On Windows 28 ritual files left out whole
  (218 rituals) for their ritual_meta_type_X (S11). Summon gave up the
  two parts because it did not read the linker's line naming the object
  file (S12). Mended, not yet on the four systems: the two lines out of
  q_network_interface_manager.cpp; the 28 rituals fenced off where
  refused ('#if !defined(Q_OS_WIN)', QTableWidgetPrivate's also not on
  macOS), checked here for QtNetwork and QTableWidgetPrivate with
  clang's MSVC target and lld-link against Qt's Windows kit (the other
  27 are of parts the kit here lacks); Exorcist.readLinkerRefusal reads
  lld-link's 'defined at' and Apple's object file alone (two tests).
  29 lines in by_hand.txt. S9 gone on all four. New: S13 on Linux.

- 2026-12-07, evening and night, ONE finishing class run bringing in
  the day's tooling (his order: the words by hand, the tooling, then
  one class run, "we gotta get more done per class run"): the bound
  twins of ClassText (181 names; a static signature a bound one of the
  name already takes gets none, so QMetaType.create(int) has no twin);
  the words for functions Qt calls itself ('memory', 'chars', 'bytes'
  with 'length', 'buffer', 'number given back', in the one shape his
  "One shape" asked: a program writes them as Python calls them), by
  RitualGenerator's CuteClassExpert and type experts and ClassText, with
  RetakeExpert now putting the Cute++ class into the 261 shipped ritual
  files that lacked it; ClassGenerator keeping every line written by
  hand (the heading says what; a meeting of hand work and new output is
  logged, the hand wins; a real class file is never replaced by a
  stand-in); the move onto worktoy 1.3.0.dev5's WAIT (MetaCute.WAIT,
  late-name tables in each part's __init__.py, CuteSpace's own waiting
  removed; abstract overloads at a class made later are now enforced);
  and a rule in Ugly ('standOn') so a C++ iterator is always removed
  before the iterable it reads, which a collector crash showed.
  The run: 8,813 classes, 25 stand-ins (as before), 121 meetings, 698
  lines of ClassGenerator's own text written differently and none of
  hand work lost (before the mend a class run lost 7,399 lines in 426
  files); RetakeExpert changed 6,936 ritual files. Mended by hand
  after it: 13 ritual files whose MetaTypeExpert ritual the linker
  refused (Qt exports what QMetaType::fromType needs of those classes
  nowhere; Summon then dropped the file whole), two class files where
  two abstract overloads became one signature (QGStreamerInterface,
  QSSGSceneDesc::PropertyCall), QtCore's package (the collator classes
  gcheap's readings lack).
  Checked on gcheap: Summon 147 of 147 target files, 132 rituals left
  out as before; every part imports (the two old QtDataVisualization
  modules aside); suite 1,425 tests, OK, 105 skipped. Target files
  brought home (the old ones in tmp/scratch/targets_before_class_run).
  Not checked: QtCoap, QtMqtt, QtOpcUa (gcheap's Qt lacks them; their
  changed ritual files are compiled first by the four horsemen).
  Public, before -> after: static through an object 96 -> 1; abstract
  classes 67 -> 48; functions Qt calls itself (cause not recorded,
  raw memory, numbers by reference, native handles, pointers to
  pointers) 112 -> 29. Total 7,543 -> 7,166 (597 -> 394 public; the
  tree before the run measures 593 public by the mended sorter, which
  no longer counts QByteArray as a list).

- 2026-12-07, batch 4 (his word after a compaction: "Please continue
  with more agents"): 346 public items in 184 class files, 28 groups
  sharing no file, a writer and then a reviewer each, all on Opus (56
  agents, 11.6 million tokens, 1 hour 40 minutes). Public, before ->
  after: conversion operators (30) 43 -> 2, as 'int(a)', 'bytes(a)',
  'str(a)', 'B(a)' and B taking an A (its '__implicit_from__');
  QtTaskTree's '!', '&&', '||' as '~a', 'a & b', 'a | b'; leans on
  what is not exported (1) 19 -> 1 and not exported (5) 66 -> 52, the
  code copied from Qt's source by hand; lists and maps not made (3) 92
  -> 29, among them seven new specializations by hand; enums with no
  class (11) 24 -> 0; the compiler refuses (10) 18 -> 14; QQmlListProperty
  (13) 16 -> 0, QMatrix3x3 (8) 11 -> 1 and QFuture (28) 3 -> 2, the
  three written whole by hand as cute classes (QtQml/_q_qml_list_
  property.py, QtGui/_q_matrix3x3.py, QtCore/_q_future.py); smart
  pointers (4) 21 -> 19. Row 31 was NEVER a gap: the group writing it
  found that the door of CuteSpace (DoorNumber, 2026-11-18) hands a
  member of Qt::ItemDataRole or a join of Qt::AlignmentFlag over as its
  number, and did so when I counted the row on 2026-12-06; my count was
  wrong. The agents wrote the enum forms out all the same (they show in
  the docstrings, and QtPdf refuses a member of another enum); the
  measure counts the row no more.
  What stays (66 after review, reasons in
  tmp/keep/gaps/outside_findings_20261207b.json, with the 120 findings
  outside the groups' files, NOT fixed): functions Qt declares and
  defines nowhere (QRangeModelImplBase's 31 quasi-virtual functions,
  the QNX devices of QtRemoteObjects, QWaylandOutput's
  physicalSizeFollowsSize, Qt3DCore::QGeometryView's geometry factory,
  ...); Qt's own d pointers (data_ptr, d_func), as the ledger's ruling
  (b) says; classes that live only inside a plugin or
  libQt6DesignerComponents (the six stand-ins, QDesignerComponents);
  QJSList, protobuf messages, QtTaskTree's Storage.
  207 by_hand lines merged; 25 test files tests/test_ledger_by_hand_*.py.
  Checked on gcheap: Summon of every part, 147 of 147, 132 left out as
  before (none of the new rituals); suite 1,440 tests, 108 skipped, after
  four old tests were mended by hand: three expected QFuture's stubs to
  stay, and one counted a call Python's garbage collector made meanwhile.
  Target files brought home.
  The same day, beside the batch, on his go: ClassGenerator's ClassText
  writes a bound twin for a static overload (row 32; the measure counts a
  name only while a static signature has no bound one: 181 names today,
  96 public, 180 of them get a twin at the next class run), with eight
  lines in CuteSpace that let a bound and a static function share a
  signature naming a late class, as worktoy lets them; and the words for
  functions Qt calls itself that hand over memory, numbers by pointer and
  native handles (QIODevice, QAbstractNativeEventFilter done whole; in
  tmp/scratch/virt, not yet in the tree, waiting for his answer on the
  shape).
  Total 7,789 -> 7,543 (831 -> 597 public).

- 2026-12-07, the scrolls of the full four horsemen run 47707590728
  (db62a2bfa, his commit of the evening) read: all four green, every
  target file built. Left out: Linux 128, macOS 111, Intel Mac 111,
  Windows 111. The three rituals of S8 are back in. The include lines
  without the version work on all four systems (8,300 ritual files),
  and the rituals written by hand for the Function Templates built
  everywhere, but one: ritual_method_list_QBluezConst (S9, mine of
  2026-12-06), taken out by hand. Not in that commit, so not yet on the
  four systems: the 343 stubs of the night batch (about 257 rituals).

- 2026-12-07, night, fourteen rows at once (his word "do more rituals!
  More agents (on opus tho), let's go!"): 343 public stubs in 160 class
  files, 33 groups sharing no file, a writer and then a reviewer each,
  all on Opus (66 agents, 12.4 million tokens, 2 hours 13 minutes).
  Public, before -> after: callbacks 44 -> 3; std types 28 -> 2; pairs
  and tuples 27 -> 3; values moved in 23 -> 4; QSpan 19 -> 0; numbers
  by reference 31 -> 20; pointers to pointers 15 -> 4; raw memory 33 ->
  31; smart pointers 35 -> 21; Vulkan 45 -> 7; native handles 21 -> 19;
  the compiler refuses 32 -> 18; Qt's code does not compile copied 80
  -> 2; odd cases 12 -> 5. (What is left in the rows of numbers, raw
  memory and native handles is mostly functions Qt calls itself, which
  are no stubs and were not in the batch.) Row 32 grew by one name.
  The rules, told to him with the result: a callable is any Python
  callable, kept as long as Qt may call it; std::string is bytes, the
  wide strings str, vectors and spans lists, optional None or the
  value, pairs and tuples tuples, durations timedelta; a value moved in
  is copied and Python keeps its own; a number Qt writes comes back
  after the result as a tuple; a reference into an object is a ctypes
  number at that address; a smart pointer is the cute object; a Vulkan
  or native handle is its whole number; a ritual the compiler refused,
  or code of Qt that did not compile copied, is written by hand so
  that it compiles on all four systems.
  About 257 rituals by hand in 117 ritual files, 33 test files
  (tests/test_stubs_by_hand_*.py). The reviewers repaired 148 findings;
  25 stubs stay with their reasons, and 111 findings outside the
  groups' files are kept, NOT fixed, in
  tmp/keep/gaps/outside_findings_20261207.json.
  Checked on gcheap: Summon of every part, 147 of 147, none of the new
  rituals left out (132 as before); suite 1,208 tests, all pass, 80
  skipped; each of the 33 new test files alone passes. Here, on the
  target files brought home: 1,208, the one known D-Bus failure, 163
  skipped. Found on the way: the first application a whole run makes
  is a QCoreApplication (an old test), so tests that need a
  QGuiApplication or a QApplication cannot run in the whole suite; two
  of the new ones ended the run (Qt aborts). Mended by hand: 16 of the
  new test files now skip as a whole there, and run alone.
  Total 8,094 -> 7,789 (831 public).

- 2026-12-06 night, row 6, the rest of the public Function Templates:
  123 of the 136 by hand, in 72 class files (his wish the same evening:
  "I just kind of want to reach complete coverage from the rituals, so
  we can move on to the next phase", so no longer one kind to a
  message). Twelve groups sharing no file, a writer and then a reviewer
  each. The first run was on Fable and was stopped at his word (90% of
  his Fable limit) when 7 writers had finished; the 5 others and all 12
  reviewers ran on Opus. The rules, one for each kind met: a type in
  angle brackets is an argument after the values
  ('app.nativeInterface(QNativeInterface.QX11Application)'); a type
  taken from an argument is that of the value; a callable is any Python
  callable, kept alive as long as Qt may call it, its exception never
  lost; 'Args...' is '*args'; an array size is the length of the Python
  value; a helper ('...Impl', '..._helper') is written on the road of
  its public function; a template over a type with no cute form stays
  a stub. Left, 13: over QFuture (QFutureInterfaceBase.get,
  UnwrapHandler.unwrapImpl, one form of QHttpServer.responseImpl),
  QJSList (3), QGenericMatrix (QMatrix4x4.toGenericMatrix), QtTaskTree's
  Storage and QCustomTask (4), protobuf message classes (3).
  About 57 rituals by hand in 30 ritual files, 12 test files
  (tests/test_function_templates_rest_*.py). The reviewers repaired 62
  findings and named 62 more outside their files: kept in
  tmp/keep/gaps/outside_findings_20261206.json, NOT fixed, not counted.
  Checked on gcheap: Summon of every part, 147 of 147, none of the new
  rituals left out (132 left out in all: 121 method lists, 11 the
  linker refused); suite 1,038 tests, all pass, 62 skipped. Here, on
  the target files brought home from gcheap: 1,038, the one known D-Bus
  failure, 110 skipped.
  Row 6: 136 -> 13 public; rows 4, 7 and 10 lost 1, 2 and 2 on the way.
  Total 8,222 -> 8,094 (1,136 public).

- 2026-12-06 evening, row 6, the third kind of Function Templates: a
  type taken from the arguments, 37 of the 41 public by hand (his word
  for agents: one workflow, five writers each followed by a fresh
  reviewer that repairs; 4.1 million tokens, 71 minutes). The rule: the
  type is that of the value passed ('toScriptValue(5)' is
  'toScriptValue<int>(5)'); cutienator's sized numbers say width and
  sign; a type C++ writes in angle brackets is an argument after the
  values ('coerceValue(date, str)'); what Qt's enable_if refuses,
  Python refuses before C++. By group:
  - values of any type, 9: QJSEngine toScriptValue, toManagedValue,
    toPrimitiveValue, coerceValue; QDebug toString, toBytes;
    QModelRoleData setData; ResultStoreBase moveResult;
    QMediaCaptureSession setObject (by Qt's own setter of the class).
  - whole numbers, 9: QTypeRevision fromVersion, fromMajorVersion,
    fromMinorVersion, fromEncodedVersion, isValidSegment; QString arg
    for whole numbers; QRandomGenerator fillRange (both forms);
    QAnyStringView encodeType; QQuick3DExtensionHelpers isNull.
  - durations, 6: QMutex and QRecursiveMutex try_lock_for and
    try_lock_until, QSemaphore try_acquire_for and try_acquire_until:
    datetime.timedelta and datetime.datetime, through QDeadlineTimer.
  - QRhi ranges, 7: a pair of iterators is one iterable; the forms
    taking a list in braces came with them (row 15: 35 -> 28 public).
  - Qt's inner ones, 6 of 10: QJsonObject insertAt, QMetaType
    registerMutableView, QVariant canGetTypeFromVariant,
    EnableInternalData internalData, QRhiShaderResourceBinding
    serializeLayoutDescription, QWindowSystemInterfacePrivate
    toNativeTouchPoints.
  Left as stubs, 4: QFutureInterfaceBase::get (no cute QFuture, row
  28); QJSListForInIterator::init, QJSListForOfIterator::hasNext and
  next (no cute QJSList, which stands on QQmlListProperty, row 13).
  16 rituals by hand in 10 ritual files, 24 class files, 5 test files
  (tests/test_function_templates_{any_value, whole_numbers, durations,
  rhi_ranges, internals}.py, 40 tests). The reviewers repaired 49
  findings, among them a crash in ResultStoreBase.clear of QObject
  results and one in QString.arg with a base of 0 or 1.
  Checked on gcheap, which he made 32 cores this day ("You can use
  gcheap"): Summon of every part from the ritual files of the day, 147
  of 147 target files in 6 minutes, then of the five parts touched;
  every new ritual compiled and linked; suite 829 tests, all pass, 48
  skipped. Left out there: 121 method lists (S1) and 13 the linker
  refused (S7's 7, and 6 not seen on GitHub's Linux: QDecompressHelper
  4, QQmlJS::LoggerCategoryPrivate 2; cause not looked at yet).
  Row 6: 173 -> 136 public. Total 8,266 -> 8,222.
  Found by the reviewers, outside their files, NOT fixed, not counted
  in any row:
  - A cute object makes its C++ object at its first use, and nothing
    guards two threads doing that first use together: two C++ QMutex
    behind one cute QMutex (probe: 174 of 3000 with the switch interval
    at a microsecond). In cute/, one place.
  - A whole number too large for the C++ type is cut without a word:
    'QTimer.setInterval(2 ** 40)' sets 0, 'QPoint(2 ** 31, 0).x()' is
    -2147483648. Every cute function taking an int.
  - QMetaType.fromType and registerConverter (kind 2) refuse the sized
    numbers ("'quint32' has no QMetaType"); QVariant.fromValue refuses
    None and a member of an enum, which C++ takes.
  - QSemaphore.tryAcquire(n, timedelta), Qt's third template of that
    class, has no stub and no form; QString.arg's templates for a
    float and for text stay stubs inside the overloaded name.
  - ClassGenerator._keepByHand finds the place for a helper kept by
    hand by the first '  #  Python API' banner, which may be that of a
    class written inside the class (QRandomGenerator's '_findUIntRow');
    it carries few import lines; and a class run writes the class
    docstring anew, so the hand edits of "What exists" and "What to
    expect" of the hand batches go unless the files are put back whole
    after the run, as after the earlier finishing class runs.

- 2026-12-06, row 6, the second kind of the Function Templates talk: a
  type chosen at the call, all 23 public (his go, "yes go ahead", and
  for the expert "You pick a name for the expert and send it!"). In
  Python the type is an argument ('fromType<QColor>()' is
  'fromType(QColor)'). Nearly all stood on the QMetaType of a class,
  which Qt finds by name only once something registered it (QFileInfo,
  QList<int>, Qt::AlignmentFlag were unknown here; QVariant of a
  QFileInfo raised, a gap of the QVariant work of the morning).
  RitualGenerator: MetaTypeExpert (new) writes 'ritual_meta_type_<Class>'
  (QMetaType::fromType<T>()) for every class that is no QObject, and the
  meta-object ritual 'ritual_method_list_<Class>' for a class Qt marks
  Q_GADGET; ListExpert and MapExpert write 'meta_type' and
  'meta_sequence'/'meta_association' rituals for each specialization;
  ProbeExpert takes meta type rituals out first where the compiler
  blames no ritual; qmetatype.h is included where they stand. Sample
  runs on gcheap (QFileInfo, QLocale, QTimer, QColor, QUrl,
  QCameraPermission, QPaintDevice, QVariant, QEasingCurve; QObjectPrivate,
  QPlatformWindow, QPlatformTheme, QAbstractItemModelPrivate,
  QRhiBuffer): written as planned, the include lines without the
  version. By hand: the 23 cute functions (15 class files), the rituals
  of the hand list files, the namespaces' meta-objects
  (cute_namespace_meta_objects, 7 parts), registerConverter's converter,
  the result store's, QWaylandWindow's surface roles, QJSPrimitiveValue's
  20 operator rituals. Checked here against the Qt of this machine with
  the new rituals compiled into a side library: 54 of 54 calls.
  Tests: tests/test_function_templates_type_at_call.py (12, 7 skipped
  until the target files have the new rituals); suite 777, 1 failure
  (test_cute_d_bus_receiver, as before). Row 6: 196 -> 173 public.
  Total 8,289 -> 8,266.

- 2026-12-06, his go "Fix the RitualGenerator" (for Qt 6.12.1 and
  later patch releases): ritual files name the header files Qt keeps
  apart without the version, as Qt's own files do
  ('<QtCore/private/qobject_p.h>', not
  '<QtCore/6.12.0/QtCore/private/qobject_p.h>'); Summon already looks
  in the folder of the version it builds against. RitualGenerator:
  HeaderReader.dropVersion and isApartName (new); RitualFileExpert (the
  private list of the part, every include line, the lines kept out of
  the common header), ConditionExpert, RetakeExpert, RitualTester. The
  shipped ritual files, by hand ones and the 20 .mm included, rewritten
  by HeaderReader.dropVersion: 8,300 files, 20,753 lines, comments
  untouched. Checked here against the Linux kit: 19 files open the very
  same header files before and after (private, qpa, rhi, ssg,
  __has_include); the new test of lines kept apart agrees with the old
  on all 8,180 distinct include lines of the parts the kit has. Not run
  yet: a sample run (gcheap) and the four horsemen.

- 2026-12-06, the scrolls of the full four horsemen run 47644432407
  (d69e48741) read: every target file built on the four systems, all
  green. Rituals left out: Linux 233 -> 130, the other three 252 -> 113;
  S2 to S6 gone (no copied code dropped any more). Left: S1 (accepted),
  S7 now 7 (QQmlSignalNames::changedHandlerNameToPropertyName(
  QUtf8StringView), left out since 2026-12-05, was missed), and S8 (new,
  3 on each system): rituals RetakeExpert added in d69e48741 without the
  copy of Qt's code (QQStyleKitDelegateContainer delegateStyle and
  updateImplicitSize; RenderWidgetHostViewQtDelegateQuickAccessible::
  viewAccessible). Fixed by hand (by_hand.txt): the code copied from
  Qt's source (StyleKit compiled here against the Linux kit; WebEngine
  from qtwebengine-everywhere-src-6.12.0-beta2, checked by the four
  horsemen only). The smart-pointer helper rituals and the 1,017 ritual
  files RetakeExpert changed: nothing else left out. The 147 Linux
  target files brought home (the old ones in
  tmp/scratch/targets_before_20261206); suite 765, 1 failure
  (test_cute_d_bus_receiver, as before). The 2 handleTouchEvent rituals
  of dc7aa3d6f are not in them (after d69e48741).

- 2026-12-06, row 6, the first kind of the Function Templates talk:
  templates whose every parameter has a default are ordinary functions
  in practice; C++ calls them without '<>', and Python now does (his
  go, and "keep support for the deprecated function"). By hand:
  QWindowSystemInterface's 19 names (25 functions, handleCloseEvent,
  handleMouseEvent, ...), each calling the instance with DefaultDelivery
  (23 rituals were written by hand on 2026-11-25 with the Synchronous
  and Asynchronous ones, the 2 of handleTouchEvent added now, syntax
  checked here against the Linux kit), and QShortcut.parentWidget
  (deprecated by Qt, kept). Checked here offscreen against the target
  files of 2026-12-04: 27 calls, Qt delivered the key and mouse events;
  handleTouchEvent waits for the four horsemen. The other 19 such
  templates are private (QV4, QQmlDataBlob, ...). Row 6: 216 -> 196
  public. Tests: tests/test_qtgui_window_system_interface.py (4); suite
  765, 1 failure (test_cute_d_bus_receiver, as before). Total 8,309 ->
  8,289.

- 2026-12-06, after the Function Templates talk, his go "Implement
  QVariant by hand exactly this way": QVariant's templates fromValue and
  value written by hand on Qt's own run-time core, no new ritual (in by
  the QMetaType of the value's class, out as it is or converted by
  Qt's QVariant::convert, raising where Qt cannot), and
  QVariant.__cast_as__, so a value is taken wherever Qt takes a
  QVariant, as C++ takes it by 'operator QVariant()' of its class; a
  Python override may give the value itself (CuteMixin._handBack).
  Fixed on the way: CuteValue.toVariant asked Qt for the type by name
  before the value's part was open (Qt knows 'QColor' only once QtGui
  is). Row 6: 218 -> 216 public; row 30: 144 -> 78 (the 66 'operator
  QVariant()' covered; categoryOfOperator no longer counts them).
  Tests: tests/test_qtcore_q_variant_value.py (7), test_cute_cute_mixin
  test_values_handed_back_by_their_cast; suite 761, 1 failure
  (test_cute_d_bus_receiver, as before). Total 8,377 -> 8,309.

- 2026-12-06, the rest of what this session found, put in the table:
  row 31 (an enum where Qt takes 'int', 52: 'int role' of data/setData/
  setSortRole/setFilterRole of the models and items, 'int alignment' of
  setTextAlignment, QGroupBox, QSplashScreen; counting bytes, as
  QOpenGLPixelTransferOptions::setAlignment, left out). Comparing works
  ('role == Qt.ItemDataRole.DisplayRole'); only passing is refused.
  Row 32 (179 names with static and bound overloads, as QObject.connect,
  QString.compare, QFileInfo.exists, QDate.isValid): worktoy builds the
  static overloads into the dispatcher of the class only, where a bound
  overload shares the name; a worktoy rule, so the road goes through
  WorkToy. S7: the 6 rituals of functions Qt declares and defines
  nowhere, left out on all four systems by the short scrolls of
  2026-12-05 (known since 2026-12-05, in the Log then, not in that
  table). Not measured: 'BarRenderItemArray' (Qt's QList<QList<
  BarRenderItem>>) is made in _bar_render_item.py, but no file makes
  QList<BarRenderItem> (Qt's BarRenderItemRow), so that file and
  _bar_render_slice_item.py raise 'Qt has no list of BarRenderItem'
  at import (private, QtDataVisualization; as before the finishing
  class run). Total 8,146 -> 8,377 (public 1,285 -> 1,419).

- 2026-12-06, operators the class headings leave out with no stub
  ("an operator Python has no name for", 379 items) are counted now,
  found by CutiePy (ProjectFilesModel.data builds 'QVariant(QMetaType(
  QColor), address)' because 'QVariant(color)' is refused). They were
  never counted: count_stubs.py counts stubs, and these have none.
  gap_categories.py reads them (a fourth kind of item,
  categoryOfOperator); 198 are gaps:
  - row 30 (new), 144: 141 conversion operators (66 'operator
    QVariant()' of QColor, QFont, QBrush, QPen, QIcon, ...; 'operator
    int()' 6; 'operator QPointF()' 5) and 3 'operator!()' of a class
    with no '__bool__' (QPixmap: 'not pixmap' is always False in Python,
    where C++ asks isNull).
  - row 12, +43: steps and reads (++, --, *, ->) of iterators Python
    cannot walk otherwise: QTreeWidgetItemIterator, QTextBlock.iterator,
    QTextFrame.iterator, QDirListing.const_iterator, QSequential/
    QAssociative(Const)Iterator and the QtMetaContainerPrivate ones. The
    begin() and end() made real by hand on 2026-12-05 (QDirListing,
    QSequentialIterable, QAssociativeIterable, QtMetaContainerPrivate
    Sequence and Association) give an iterator Python can neither step
    nor read.
  - row 27, +8: QtTaskTree's '!', '&&', '||' (they make a Group; Python
    lets no class take 'not', 'and', 'or'), and compound assignments of
    a class with no Python method for them.
  - 181 not gaps: comparisons with nullptr, '==' written as
    operatorEqualsImpl where '__eq__' exists, '+=' and '++' where '__add__'
    exists, iterator steps of containers with '__iter__' (QJsonArray,
    QCborMap, ...), '->' of classes holding data, 'new', 'delete',
    '<<' of nullptr.
  Total 7,951 -> 8,146 (public 1,139 -> 1,285). 'operator bool()' is
  bound already ('__bool__').
- 2026-12-06, also found by CutiePy, not an item and so not in the
  table: an enum is refused where Qt takes 'int' (QTreeWidgetItem.setData
  with Qt.ItemDataRole.UserRole as the role), though C++ converts an
  unscoped enum to int by itself; CutiePy writes '.value'. The cute enums
  do not record whether Qt's enum is scoped (C++ converts only an
  unscoped one).

- 2026-12-06, gap category 4 (smart pointers) and the tooling fix
  RitualGenerator._findInScope, by the finishing class run on gcheap
  (85 min, 20 workers, tmp/keep/finish/gen/run_fin.sh): 8,813 classes,
  33 stand-ins (16 raised, all known: QDirListing for a heading of
  mine, fixed in the repository; the 8 QT_FT_*; 7 of
  kept_from_before.txt); RetakeExpert changed 1,017 ritual files, none
  raised. New: SmartPointerExpert, FunctionPlan._planSmart and
  _planGivenSmart, ClassText, CuteMixin _cuteShared, _sharedOf,
  _cuteTaken (3 tests). 171 ritual files got the rituals of the copies
  Python holds, 201 class files use them. The 98 class files kept by
  hand and the 16 of kept_from_before.txt were kept as the repository
  had them, and QtCore's package too (its hand exports). Samples
  checked on gcheap first: QFileDialogOptions.create/clone,
  QPlatformFileDialogHelper.options/setOptions, QGrpcClientBase
  call/streams/channel/attachChannel, Qt3D's texture data and aspect
  jobs, QFormDataBuilder.buildMultiPart. Every module imports (8,972;
  2 of QtDataVisualization raise as before the run). Suite here 753, 1
  failure (test_cute_d_bus_receiver, as before). Count
  (stubs_detail_20261206.tsv): 7,951 items, 1,139 public (was 8,198 /
  1,191); smart pointers 612 -> 395 (83 -> 36 public). Not built here:
  the four horsemen are the check of the ritual files.

- 2026-12-06: (1) Text Qt keeps the address of, not a copy: a cute
  object now keeps the bytes the rituals making its C++ object were
  handed, as long as it lives (Rituals.keepBytesIn, CuteMixin.
  _createUglySide). QLatin1String('delta') held other bytes before.
  Constructors of some 40 class files hand such bytes; Qt keeps the
  address in QLatin1String, QLoggingCategory, QMessageLogger,
  QMessageLogContext, QHashedCStringRef, QGenericArgument and the
  QSSGShaderKey classes. Not covered: a copy of such an object made in
  C++ outlives the bytes when the first cute object goes first; a
  function (not a constructor) after which Qt keeps the address.
  (2) RitualGenerator._findInScope checked on gcheap over all 148
  parts: 222 second names now lead to a type (213 to a class with a
  cute class, among them the iterators of QCborMap, QCborArray,
  QDomNodeList, QJsonArray's and QJsonObject's capitalized names, and
  many of QV4's private 'SuperClass' names; also enums, as
  QLocale::Territory, QMessageBox::Button). Sample written there:
  QCborMap 15 -> 5 stubs (the key-value ones left), QCborArray 7 -> 0,
  QDomNodeList 10 -> 4 (the reverse ones left). The rest shows at the
  next class run. (3) Row 6 renamed "Function Templates" (his word).
  Suite here 750, 1 failure (test_cute_d_bus_receiver, as before).

- 2026-12-05, short four horsemen of 521fee706 (20261205-1737): all
  green, target files Linux 19, macOS and Intel Mac 20, Windows 21 (of
  21), the bridges' tests 185 OK on each, Linux's real D-Bus programs
  27 of 27. The two WebEngine rituals that ask the compiler now build on
  every system. Left out besides the method lists of private classes
  (S1): only the 5 known gaps. Why the version check had failed
  (horsemen/webengine.txt): Qt WebEngine 6.12.0's own version header
  says 'QTWEBENGINECORE_VERSION 0x0601200' (and the same for Quick),
  the minor 12 written in decimal digits into a hexadecimal number, so
  it compares above any QT_VERSION_CHECK of Qt 6; never trust that
  macro. The deleted overload of runJavaScript was QJSValue's
  constructor from a pointer.

- 2026-12-05, gap category 12 (C++ iterators), by hand (his pick; his
  decision: Python's way where C++ has no class). A workflow, one fixer
  and one skeptical verifier per class file, none refuted; 21 class
  files edited, each in by_hand.txt. Made real (group a of the
  Triage): begin/end/find/insert/erase and their const forms of
  QCborMap, QCborArray, QAssociativeIterable, QSequentialIterable,
  QtMetaContainerPrivate::Association and ::Sequence, QDirListing,
  QVersionNumber, QDomNodeList, each giving the cute iterator class
  that was there already (QDirListing.const_iterator given its
  destructor ritual as '__delete_ritual__'). Added '__reversed__' to
  QByteArray, QByteArrayView, QString, QStringView, QLatin1String,
  QStringRef, QVersionNumber, QDomNodeList, XmlStringRef; '__iter__'
  to QVersionNumber, XmlStringRef, and (keys, as CuteMap) QCborMap and
  QJsonObject. rbegin and the like stay stubs saying Python's way. No
  dunder where the class has no function giving one element by its
  place: QRegion, QAnimationClipData, QChannel, QChannelComponent (they
  need a ritual for that; their stubs say so). QAssociativeIterator::
  value gives QVariantRef<>, not an iterator: misfiled, left. Checked
  here on one core: QCborMap insert, find, a walk from begin() to end()
  with erase, QVersionNumber list and reversed. Count
  (stubs_detail_20261205.tsv): 8,198 items, 1,191 public (was 8,280 /
  1,273); the iterators 150 -> 74 public (49 sort as iterators, 25
  stubs giving Python's way sort as unsorted). Seen on the way, not
  fixed: QLatin1String('delta') made from Python text holds garbage
  (toString() gives other bytes), a fault of the text handed over.

- 2026-12-05, scrolls of the four horsemen of 9219a7960 (20261205-0741):
  all green, every target file built (Linux 147, macOS, Intel Mac and
  Windows 145), the bridges' tests 45 OK on each, Linux's real D-Bus
  programs 27 of 27. Left out besides the method lists of private
  classes (S1): rituals and copied code in 35 ritual files, 23 of them
  new with the finishing class run. All 35 looked at by hand (a
  workflow: one fixer and one skeptical verifier per file; none
  refuted), 33 edited, each in by_hand.txt: copies RetakeExpert or an
  earlier run put in twice (QQC2::QCommonStyle, QQuickStyleItem,
  QQuickStyleItemScrollViewCorner, QWinOverlappedIoNotifier,
  QJpUnicodeConv), copied code wrapped in a system condition Qt's source
  has not (qCbrt of BezierEvaluator and FCurve, loadRulesFromFile,
  FDot16FixedDiv, qSafeFloatToQScFixed), code of functions Qt does not
  export copied (QDockAreaLayoutItem's copy constructor, which made the
  whole of q_dock_area_layout fail to link; localPort/peerPort of
  QBluetoothSocketPrivateBluezDBus; QUtf8::compareUtf8;
  QQmlValueTypeProvider's populate/createValueType), types spelled for
  every system (Sphere's Vector3D, QProcessEnvironmentPrivate::Map,
  QT_DIRENT), and rituals of functions a system lacks put under Qt's own
  condition (QMutexPrivate wait/wakeUp without futex, QUuid's quint128,
  QBluetoothServiceInfoPrivate on macOS, QWebEngine 6.12's missing
  printToPdfImpl). Known gaps kept, each a function Qt declares and
  defines nowhere: QQmlJS::LoggerCategoryPrivate ==/!=, QQuickTimeLine::
  sync, QWindowSystemInterface::handleExtendedKeyEvent(QInputDevice),
  QDesignerWidgetItem::subjectToStretch, ToolBarEventFilter::
  withinHandleArea; QQuickGraphsItem::calculateLabelRotation(float)
  dropped again. RetakeExpert no longer appends plain rituals to a file
  edited by hand (it had put that one back). Checked here: the 12 of
  QtCore, QtGui and QtWidgets compile for Linux and for Windows.

- 2026-12-04, gap category 3 (lists, maps, sets), the finishing class
  run on gcheap (96 min, 20 workers; tmp/keep/finish/gen/finish_run.py
  with RitualGenerator.retake). RitualGenerator: ListExpert takes
  QVector<T> and number aliases, lists of lists (QList<QList<X>>, as
  QBarDataArray; QList<QStringList> by hand in QtCore); MapExpert takes
  keys and values of any crossing and QMultiMap/QMultiHash (maps of text
  and numbers by hand in QtCore); RetakeExpert appends EVERY ritual the
  shipped file lacks (3,941 added, 1,433 files changed, 268 of them
  edited by hand: appended only). Every ritual is run from its part
  (Rituals.call is gone), which ends the name collisions between parts;
  the code names say 'specialization'. Run: 8,813 classes, 38
  stand-ins (21 raised: 6 of the cycle, fixed and written again with
  the 7 classes naming them; 15 as before: 8 QT_FT_*, 7 of
  kept_from_before.txt). The 89 Python files of by_hand.txt and the
  files of kept_from_before.txt were kept as the repository had them.
  Summon of every part on gcheap: 132 target files (15 parts need
  system libraries gcheap lacks: libpulse, libwayland-server, libnspr4,
  libpcsclite); left out: 137 method lists of private classes (S1), 4
  new rituals the compiler refuses (Qt3DRender::Render::Sphere takes
  Qt3D's own vector, not QVector3D; QFileSystemMetaData::
  fillFromDirEnt), and QtCore's time zone and collator files for want
  of ICU's headers on gcheap. Suite on gcheap 748 OK; here 748, 1 fail
  (test_cute_d_bus_receiver, as before the cycle). End to end on
  gcheap: 5 of 5 map calls, 5 of 5 list calls (QBarDataProxy.addRows of
  lists of Python; Qt's proxy needs its series first). Count
  (stubs_detail_20261204c.tsv): 8,280 items, 1,273 public, 7,007
  private (was 8,438 / 1,353); lists, maps, sets 167 -> 92 public, 528
  -> 376 in all. The hand files keep their stubs of the category until
  done by hand.

- 2026-12-04, gap category 14 QBindable DONE, by hand (his pick): the
  hand class QtCore/_q_bindable.py, QBindable on QUntypedBindable, made
  of a QObject and a property (QMetaProperty::bindable): value and
  setValue in the getter's types (numbers, text, enums and flags,
  QObjects, value classes, durations as a number), setBinding of a
  function of Python as a real Qt binding (a BindingFunctionVTable of
  ctypes functions; its reads of other bindable properties are the
  dependencies), setBinding of a taken binding. QUntypedBindable's
  templates onValueChanged, subscribe, addNotifier give the hand class
  QPropertyChangeHandler (a C++ QPropertyObserver calling the function).
  The 169 'bindable...' stubs of 67 class files give a QBindable
  (one-off script, each file in by_hand.txt). Checked here on one core:
  tests/test_q_bindable.py (7 tests) and QtCore, QtGui, QtNetwork,
  QtDBus by hand. Count (stubs_detail_20261204b.tsv): 8,438 items, 1,353
  public, 7,085 private (was 8,610 / 1,447): -172. Six QML binding items
  stay, under 'not exported' and smart pointers.

- 2026-12-04, D-Bus DONE: the short four horsemen of b8e474e0c and
  after all green on Linux, macOS, Intel Mac and Windows. Count today
  (tmp/keep/stubs/stubs_detail_20261204.tsv): 8,610 items, 1,447 public,
  7,163 private (cycle 1 left 8,602; +8 from new hand classes' stubs
  counted, none of D-Bus). Next: back to the table, one cause at a time.

- 2026-12-04, the short run of a5c61cc43: Linux and macOS green.
  Intel Mac: registering 'org.mpris.MediaPlayer2.cute<pid>' on the
  carrier failed: the path of a local socket is at most 104 bytes on
  macOS, and Qt puts it in the long $TMPDIR. The carrier's servers are
  now files of '/tmp/cutienator-dbus-USER' (0700), a name too long
  hashed with its name in 'HASH.service' beside it
  (DBusCarrier.serverFolder/serverNameOf); named pipes on Windows as
  before. Windows: all new tests green; test_occult_rituals compiled its
  made-up library with '-fPIC', which the target of Windows refuses, and
  exported nothing: fixed in the test.

- 2026-12-04, his "1 through 4" of what was left of D-Bus: (1) Property
  takes 'notify', as Qt's NOTIFY: a property changing with no setter
  called sends PropertiesChanged as its signal is emitted. (2) Where no
  D-Bus runs the names of the carrier's services are found (local
  servers: named pipes on Windows, files of Qt's temporary folder
  elsewhere, each probed): DBusNames, ListNames/NameOwnerChanged of the
  bus translator, 'interface()' gives CarrierBusInterface (Qt gives
  None), QDBusServiceWatcher's signals emitted. (3) callWithCallback by
  hand: the method named as text needs no @Slot, a function works,
  error method gets QDBusError. (4) Inhibit: ScreenSaver Inhibit and
  UnInhibit, org.freedesktop.PowerManagement (new translator), login1
  Inhibit giving a file closed to release (Inhibitions:
  SetThreadExecutionState on Windows, IOKit assertions on macOS).
  Tests: d_bus_serving_check 27 of 27 here, test_d_bus_bridge +2,
  test_d_bus_translators +1 (system means on Windows/macOS),
  test_cute_property +1. Windows/macOS untested until a run.

- 2026-12-04, his "finish dbus", items 1-4 (his order): (1) QDBusContext
  for slots of Python: who called, sendErrorReply, delayed replies, on
  D-Bus and over the carrier (DBusCall; hand QDBusContext, QDBusMessage
  replies, QDBusConnection.send); it crashed before. (2) Adaptors:
  QDBusAbstractAdaptor of Python, of a plain QObject too, with
  ExportAdaptors, signals relayed. (3) call/asyncCall(method, args...)
  with plain values (hand QDBusAbstractInterface, DBusRemote). (4)
  Translators send signals now (DBusTranslator); new: login1 sleep and
  shutdown, ScreenSaver lock (SessionEvents: hidden window on Windows,
  NSWorkspace on macOS), MPRIS of the system's players (MediaSessions:
  media sessions of Windows, Music and Spotify on macOS), the bus
  listing names (BusTranslator), a player of Python shown by the system
  (NowPlayingPublisher: Windows' media controls, macOS Now Playing).
  Tests: d_bus_serving_check (21 of 21 here), test_d_bus_bridge (+3),
  test_d_bus_translators (system means only on Windows and macOS); the
  extra 'native' and both workflows install the new packages.
  Found on the way: an exception raised in a slot while no loop of Qt
  ran (Python itself called into Qt) told Qt to quit, and Qt then ended
  every loop started later at once (QEventLoop.exec gave -1): only
  with a loop running is it told now (Rituals.keepException,
  _loopRuns), test_an_exception_with_no_loop_running.

- 2026-12-03 night, his word "add them": the scrolls of the full run
  (47139951222, 4118ef883) read: every target file on all four, all
  tests green (D-Bus where none runs 25 OK each, real programs 33 of 33
  on Linux). What Summon left out goes in the new table 'Left out on
  the four systems' (S1-S6); reader in the scratchpad, the zips in
  tmp/scrolls-*.zip.

- 2026-12-03, first short four-horsemen run of 32dffb470: macOS and
  Intel Mac pass every step. Windows: QtCore's target file was not
  linked: the regeneration of 2d927b7ef had put back copied code the
  hand had taken out of the three ritual files of the Windows file
  watcher (by_hand.txt 1110-1112), and lld-link refused the inline
  copies beside the one definition (ELF lets it pass, so Linux and
  macOS did not show it). Taken out again, checked with the Windows
  headers here. The regeneration does not keep code taken out by
  hand: open in the tooling. Linux: playerctl 15 of 15; notify-send
  0.8.8 there takes the service for one without actions though gdbus
  and dbus-monitor show it right; a recording of the bus is added.

- 2026-12-03, his wish (real programs in the tests): tests/
  d_bus_apps_check.py, run by tests.test_d_bus_apps and on Linux by a
  new step of both four-horsemen workflows (apt: dbus, libnotify-bin,
  playerctl). 'notify-send' talks to a notification service of Python:
  16 of 16 here (hints a{sv} with a byte, uint32 in and out, actions,
  ActionInvoked and NotificationClosed back). 'playerctl' against an
  MPRIS player of Python (two interfaces at one path, Metadata a{sv}
  with int64 and object path, volume set, seek): not installed here,
  first run on GitHub. Two gaps it hit, fixed: QTimer.singleShot took
  no Python function (Qt's functor templates, now by hand, four
  forms); a QCoreApplication no name held was removed by Python, and
  the next loop crashed (now kept as PySide6 keeps it; CuteMixin).

- 2026-12-03, his rule: PyObjC or PyWinRT missing fails only where used.
  cutienator.native.NativeLibrary.load brings in their modules at use
  and raises NotImplementedError naming the package; NativeWindow and
  the Windows toast use it, and the translator lets it through, not
  wrapped. Checked here, where neither is installed: cutienator, native
  and QtDBus load; test_native.test_library_missing. Then his "they have
  to be optional": pyproject.toml has them only as the extra 'native'
  ('pip install cutienator[native]'); his "drop them then": not in
  requirements.txt either; the workflows' test step tries to install
  them and warns on the run's page when pip cannot.

- 2026-12-03, his "Implement this please! Include testing this on
  windows and macOS as part of the four horsemen workflow": D-Bus code
  runs unchanged where no D-Bus runs. A QDBusConnection that is not
  connected: registerService, registerObject, connect and QDBusInterface
  go to the CARRIER (QtDBus/_d_bus_carrier.py: one QLocalServer per
  service and user, messages of _d_bus_wire.py, JSON with each value's
  D-Bus signature), for programs of cutienator; a service of the desktop
  goes to its TRANSLATOR (_d_bus_translators.py): notifications
  (_notifications_translator.py: a toast through PyWinRT on Windows,
  osascript on macOS). The exporter's logic is one core on plain values
  ('serveCall') under D-Bus and the carrier; DBusFault, DBusTyped,
  SignalEmitter new. Dependencies: winrt-Windows.UI.Notifications and
  winrt-Windows.Data.Xml.Dom on Windows. Both four-horsemen workflows
  build QtCore, QtNetwork and QtDBus and run test_native, test_d_bus_wire,
  test_d_bus_types, test_d_bus_bridge (a second program as service) and
  test_cute_qobject_removal; the step's result goes on the run's page.
  BUG FOUND AND FIXED: every QObject built on a value class with a
  destructor ritual (26 QIODevices: QFile, QBuffer, QProcess, sockets;
  8 more in QML/Quick) was destroyed twice when Python let go of it:
  crash at the next round of Qt's loop. CuteMixin gives a QObject no
  destructor ritual (Qt alone removes it); _cuteOwning refuses QObjects.
  gcloud: suite 708 OK, dbus_check 65/65, bridge tests pass; here too.
  Not yet: MPRIS and system events translators; the workflows not run.

- 2026-12-03, his "implement 1" (the systems' own libraries through
  PyObjC on macOS and PyWinRT on Windows): pyproject.toml and
  requirements.txt depend on pyobjc-core (macOS) and winrt-runtime
  (Windows), Python 3.9 or newer; new package cutienator.native:
  MainThread (a call from any thread runs in Qt's loop's thread, queued
  through a connection tied to the QCoreApplication), NativeTasks
  (awaits PyWinRT's operations beside Qt's loop: 'later', 'wait'),
  NativeValue (cutienator values as plain Python), NativeWindow (NSView
  or HWND of a widget). tests/test_native.py: 4 pass here, the one for
  the libraries runs on macOS and Windows only (release workflows).
  GAP FOUND: the cute QObject.moveToThread cannot be called: Qt 6.12
  declares it 'moveToThread(QThread*, Qt::Disambiguated_t =
  Qt::Disambiguated)' (QT6_DECL_NEW_OVERLOAD_TAIL); ClassGenerator made
  the tag a required argument of a WAIT type that never settles, so no
  signature is left. FINISHED BY HAND the same day (his rule: generated
  classes are finished by hand): QObject.moveToThread(thread), and
  QThread.wait() with Qt's default (wait for ever), which was missing
  too; test_native moves an object to a thread and back; a rerun keeps
  both (all 13 hand-kept files checked).

- 2026-12-03, his go "3,1,2,5,4", the rest of D-Bus: (3) QDBusInterface
  reads what the other program offers itself (QtDBus/_d_bus_remote.py,
  DBusRemote: 'Introspect' parsed, DBusTypes.hintOf of each signature),
  so every method can be called, structs included, arguments in exact
  types; (1) 'player.Volume = 0.5' sets a property of the other program
  (hand __setattr__), read-only raises AttributeError; (2)
  'method.later(callback, *args, failed=...)' (QtDBus/_d_bus_method.py,
  asyncCall and QDBusPendingCallWatcher); (5) 'ExportChildObjects': named
  children of an object of a program at the paths below (virtual object
  with SubPath), signals from their paths; (4) open files ('h',
  QDBusUnixFileDescriptor): given as a file of Python or a descriptor,
  taken as a new descriptor Python owns (hand file cute_d_bus_value).
  gcloud: QtDBus built, dbus_check 65 of 65 (part 12 with a second
  program, dbus_fd_client.py), suite 694 OK; target file brought home,
  65 of 65 here.

- 2026-12-03, his go: an object of a program with no class info 'D-Bus
  Interface' offers the interface Qt would name
  (DBusExporter.interfaceOf, a copy of qDBusInterfaceFromMetaObject of
  qdbusmisc.cpp, which Qt's library does not offer): the application's
  name and domain the other way round, then the class,
  'com.example.notes.Notes'; 'local.' without a name. Test
  test_d_bus_exporter; dbus_check part 9, 47/47 here.

- 2026-12-03, his "allow class HelloDesktop(**{...})": the keywords of
  a cute class statement are its class infos (MetaCute._findClassInfo,
  all but worktoy's own: '_...' and 'trustMeBro'), set before the
  method list is made, one pass; a value not text raises TypeException.
  Before, such keywords were swallowed silently by worktoy's _Chill.
  dbus_check's Notes uses it: 45/45 here.

- 2026-12-03, his design: class infos live in MetaCute,
  'setClassInfo' (joins, makes the method list again) and
  'getClassInfo' (the MRO's, own last); '@ClassInfo' (dict, '**' or
  keywords, as PySide6) only calls 'setClassInfo'. Slot tests and
  dbus_check 45/45 here; the full suite not run again (Python only).

- 2026-12-03, his "Let's do 1 to 3" (a program as a desktop service):
  an object of a program put on the bus by 'registerObject' is served
  by QtDBus/_d_bus_exporter.py (DBusExporter on QDBusVirtualObject;
  registerObject/unregisterObject kept by hand), typed by its hints
  (QtDBus/_d_bus_types.py): (1) sized numbers, cute 'quint32' and
  kin (cute/_cute_number.py, _sized_numbers.py); (2) 'Property'
  (cute/_property.py, as PySide6), Get/Set/GetAll and PropertiesChanged
  sent on each set; (3) structs ('Tuple[...]'), object paths, dicts of
  any key, several values back. Values are written by their signature
  (hand file QtDBus cute_d_bus_value: a meta-type made per signature,
  QDBusArgument's public writer). Several objects at one path, one
  interface each (MPRIS). gcloud: QtDBus built, dbus_check 45 of 45,
  suite 691 OK; target file brought home, the same passes here.

- 2026-12-03, his go on four D-Bus items: (1) a '@Slot' gives its value
  back by its return hint (QMetaMethodBuilder return type; Python puts
  the value in args[0], ritual_cute_slot_give); a wrong value raises
  TypeError here and the caller gets a D-Bus error (cuteMetaInvoke gives
  the place, QtDBus answers InternalError). (2) Signals and slots take
  bytes, lists and dicts (cute.CuteValue: 'List[str]' as QStringList,
  'List[int]' as QList<qlonglong>, list as QVariantList, dict as
  QVariantMap); what D-Bus packs comes plain (hand file QtDBus
  cute_d_bus_value). (3) QDBusInterface: methods and properties of the
  other program as attributes ('dbus.ListNames()'), kept by hand; an
  int is made the 'uint' a method takes. (4) '@ClassInfo' (as PySide6)
  names the D-Bus interface; signals of a Python object put on the bus
  go out. ClassGenerator keeps several new hand functions in order and
  the 'typing' names they use. gcloud: QtCore and QtDBus built, suite
  682 OK, dbus_check 31 of 31; the two target files brought home, the
  same passes here.

- 2026-12-03: the target files brought home (his standing order: after
  every gcloud summon, unasked). The stray QtGrpc in every target file
  FIXED at its cause: Qt's QtCore calls zlib ('uncompress'); under
  '--as-needed' the linker let go of zlib and took it from the copy of
  zlib inside the kit's QtGrpc. 'System.getKeptLibraries' (Linux: zlib
  between '--no-as-needed' and '--as-needed', before the Qt shared
  objects) in Summon.getLinkCommand; test in test_occult_summon. Relinked
  on gcloud (final7, 23 s): only QtGrpc and QtGrpcQuick name QtGrpc,
  suite 675 OK, dbus_check 18/18. Here: 118 of 151 load (the rest are
  parts of Qt not installed here), signal/slot tests and dbus_check pass
  on one core. Old ones kept in tmp/scratch/old_target_files_20261203.

- 2026-12-03, his "ok I accept!": slots of Python classes. 'Slot'
  (cute/_slot.py) marks a method, '@Slot' (types from the hints) or
  '@Slot(str)' (as PySide6; hints must agree), or each form of its
  '@overload' records. MetaCute puts them in the extra method list of
  the class after its signals (Signal._findClassList, codes '2'/'1' to
  ritual_cute_class_meta). The Cute++ class of every QObject hands each
  call of a method of an extra method list to cuteMetaInvoke of the hand
  file cute_slot_object, handed to it with the list
  (CuteClassExpert.writeClassMeta; 2,085 shipped files patched by
  tmp/keep/finish/gen/class_meta2.py): a signal is emitted, a slot goes
  to Python (Signal._callClassSlot), which calls the method of that
  name. Signal.connect still takes any function as before. Checked on
  gcloud: build 151 of 151 (left out exactly as final5), suite 674 OK
  (39 skipped), dbus_check 18 of 18 (another program calls a '@Slot'
  of a Python object put on the bus; an unmarked method is not there).
  bin/check_summon.py now builds the parts side by side (it built them
  one by one, each waiting on its precompiled header on one core).

- 2026-12-03, his "Fine fucking implement it": a D-Bus signal reaches a
  plain method of Python. QDBusConnection.connect and disconnect are
  kept by hand: a slot named as text ('1onChanged(QString)') and a
  function given as one (new overloads, as PyQt5 has) go through a
  DBusReceiver (QtDBus/_d_bus_receiver.py, Python only, no C++): a
  QObject whose one signal 'delivered(QDBusMessage)' Qt is given, which
  QtDBus hands any D-Bus signal. Types from the text, else the hints,
  checked at connect and on each signal (TypeError, where Qt drops it).
  ClassGenerator keeps several hand functions of one name an empty line
  apart, and a 'collections.abc' import. dbus_check 15 of 15 on gcloud,
  suite 669 OK (39 skipped). Slots in the method lists NOT built.

- 2026-12-02 late, his "ad 1 fix it, ad 2 avoid the staticMetaObject,
  ad 4 [decide]": (1) retake.py never writes a ritual file the compiler
  refuses (refusedBy: with copied code, then without, else the shipped
  file stays, 'did': 'kept'), and gives a file edited by hand no copied
  code; the 20 classes redone: 10 take their new rituals, 2 kept
  (QQmlValueTypeProxyBinding, QQmlListModelWorkerAgent::Sync: their
  Cute++ constructor). (2) qt_metacall names no staticMetaObject (a
  list Python made has no static_metacall; class_meta2.py, 2,085
  files); where Qt hides the method list of a class, its first object
  gives it (ritual_cute_meta_of back; Signal fallback). (4) QDBusReply
  (gap category 29, 10 public): hand cute class QtDBus/_q_d_bus_reply.py
  (value() RAISES for a failed call: my decision, he could not judge
  it), hand ritual file QtDBusRituals/cute_d_bus_reply, the ten
  functions kept by hand in _q_d_bus_connection_interface.py. Build
  151/151 (17 min); left out: the 124 method-list rituals (first
  object gives those lists now), and QRasterPaintEnginePrivate's file
  WHOLE (link: ~QRasterizerPrivate; HEAD versions of its files, so
  probably the part's common header; OPEN). Suite 663 OK on gcloud.
  dbus_check 11 of 13 (was 10): 2b a D-Bus signal reaches a Python
  signal (qt_metacall works), 3 QDBusReply serviceOwner; 2 (a Python
  method as the slot) waits for slots in the method lists (his signals
  design). Brought back; VM stopped. Reports in tmp/keep/finish/
  (final5_report.txt, final4b_report.txt).

- 2026-12-02 evening, CYCLE 1 RUN (gcloud fingen/final4, his "send it
  on gcloud"): 9,241 -> 8,602 items (public 1,658 -> 1,457, private
  7,583 -> 7,145). Gap category 3: 941 -> 569; 11: 206 -> 67; 9
  (abstract): 223 -> 136; 16: 81 -> 76. 8,942 modules import (0 fail);
  32 stand-ins. Six classes newly raised and were fixed in
  CuteClassExpert and redone (only_run): 'final' qt_metacall
  (QRemoteObjectSourceBase family: isMetaCallFinal), two QObject bases
  or a 'metaObject' data member (QSoundEffectPrivateSynchronous:
  isMetaObjectAmbiguous, also no method-list ritual), override types
  spelled in full (_spellFor) and overrides naming a class the tree
  does not know left out (_namesUnknownClass). retake.py: '<' -> '<='
  (constructors were dropped), appends list/set/map/method-list
  rituals. Linux build 151/151 target files; left out: 124
  ritual_method_list_X (staticMetaObject not exported for private
  classes; fails only when used) and 3 qt_metacall overrides
  (QDeclarativePlace*Model, same cause). 20 ritual files retake broke
  (copied code: lcAIV, redefinitions, incomplete types) kept as
  shipped, list fingen/regress4.txt on gcloud (QListViewPrivate,
  QTreeViewPrivate, QTableWidgetPrivate, QUtf8, QMutexPrivate,
  QLibraryPrivate, QTextHtmlParser, QSerialPortPrivate,
  QCborContainerPrivate, QRasterizer, QRasterPaintEnginePrivate, ...):
  their few new rituals fail when used; retake's bringCopies is the
  suspect. Suite on gcloud: 660 OK (39 skipped) after two test fixes
  (a Python int signal is 'qlonglong'; a bad signal type is refused by
  the class statement). Brought back into src/ (class files minus the
  9 of kept_from_before.txt, ritual files); libraries NOT brought back
  (Grpc NEEDED issue), so local tests run on stale libraries. Open:
  qt_metacall could tell its own list without staticMetaObject; the 20
  files; QDBusReply (29) waits on his answer about value().

- 2026-12-02: baseline measured, 9,241 items (1,658 public, 7,583
  private). Before it the same day: abstract methods with worktoy's
  `@abstract`, references Qt changes (QValidator.validate), CuteJoin,
  the full class run; public stubs went 1,416 -> 1,381.
