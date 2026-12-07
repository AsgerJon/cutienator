//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qshapedpixmapdndwindow_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-26: moc's output for 'QShapedPixmapWindow' is
//  pasted in, cut from what the moc of Qt 6.12.0 writes for its header: Qt's
//  library keeps it to itself; added are 2 rituals that lean on what moc
//  writes for a class of the part Qt keeps to itself, whose ritual file
//  carries moc's output, drafted by a copy of the generator that lets those
//  names through. A copy of a meta-object is a second one: 'qobject_cast'
//  between it and Qt's own does not match. Kept as it is when the generator
//  runs again.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpa/qplatformwindow.h>
#include <QtGui/private/qshapedpixmapdndwindow_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtGui/qpixmap.h>
#include <QtCore/qpoint.h>
#include <QtGui/qsurfaceformat.h>
#include <QtCore/qsize.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmetatype.h>
#include <QtCore/qtmochelpers.h>
#include <memory>
#include <QtCore/qxptype_traits.h>
#include <QtGui/private/qshapedpixmapdndwindow_p.h>
#include <QtGui/QPainter>
#include <QtGui/QCursor>
#include <QtGui/QGuiApplication>
#include <QtGui/QPalette>
#include <QtGui/QBitmap>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from QtGui__QShapedPixmapWindow.cpp, line 1, as moc:QShapedPixmapWindow
#ifndef Q_CONSTINIT
#define Q_CONSTINIT
#endif
QT_WARNING_PUSH
QT_WARNING_DISABLE_DEPRECATED
namespace {
struct qt_meta_tag_ZN19QShapedPixmapWindowE_t {};
} // unnamed namespace

template <> constexpr inline auto QShapedPixmapWindow::qt_create_metaobjectdata<qt_meta_tag_ZN19QShapedPixmapWindowE_t>()
{
    namespace QMC = QtMocConstants;
    QtMocHelpers::StringRefStorage qt_stringData {
        "QShapedPixmapWindow"
    };

    QtMocHelpers::UintData qt_methods {
    };
    QtMocHelpers::UintData qt_properties {
    };
    QtMocHelpers::UintData qt_enums {
    };
    return QtMocHelpers::metaObjectData<QShapedPixmapWindow, qt_meta_tag_ZN19QShapedPixmapWindowE_t>(QMC::MetaObjectFlag{}, qt_stringData,
            qt_methods, qt_properties, qt_enums);
}
Q_CONSTINIT const QMetaObject QShapedPixmapWindow::staticMetaObject = { {
    QMetaObject::SuperData::link<QRasterWindow::staticMetaObject>(),
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN19QShapedPixmapWindowE_t>.stringdata,
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN19QShapedPixmapWindowE_t>.data,
    qt_static_metacall,
    nullptr,
    qt_staticMetaObjectRelocatingContent<qt_meta_tag_ZN19QShapedPixmapWindowE_t>.metaTypes,
    nullptr
} };

void QShapedPixmapWindow::qt_static_metacall(QObject *_o, QMetaObject::Call _c, int _id, void **_a)
{
    auto *_t = static_cast<QShapedPixmapWindow *>(_o);
    (void)_t;
    (void)_c;
    (void)_id;
    (void)_a;
}

const QMetaObject *QShapedPixmapWindow::metaObject() const
{
    return QObject::d_ptr->metaObject ? QObject::d_ptr->dynamicMetaObject() : &staticMetaObject;
}

void *QShapedPixmapWindow::qt_metacast(const char *_clname)
{
    if (!_clname) return nullptr;
    if (!strcmp(_clname, qt_staticMetaObjectStaticContent<qt_meta_tag_ZN19QShapedPixmapWindowE_t>.strings))
        return static_cast<void*>(this);
    return QRasterWindow::qt_metacast(_clname);
}

int QShapedPixmapWindow::qt_metacall(QMetaObject::Call _c, int _id, void **_a)
{
    _id = QRasterWindow::qt_metacall(_c, _id, _a);
    return _id;
}
QT_WARNING_POP

//  from src/gui/kernel/qshapedpixmapdndwindow.cpp, line 55, as _ZN19QShapedPixmapWindow10paintEventEP11QPaintEvent
inline void QShapedPixmapWindow::paintEvent(QPaintEvent *)
{
    if (!m_pixmap.isNull()) {
        const QRect rect(QPoint(0, 0), size());
        QPainter painter(this);
        if (m_useCompositing)
            painter.setCompositionMode(QPainter::CompositionMode_Source);
        else
            painter.fillRect(rect, QGuiApplication::palette().base());
        painter.drawPixmap(rect, m_pixmap);
    }
}

//  from src/gui/kernel/qshapedpixmapdndwindow.cpp, line 17, as _ZN19QShapedPixmapWindowC1EP7QScreen
inline QShapedPixmapWindow::QShapedPixmapWindow(QScreen *screen)
    : m_useCompositing(true)
{
    setScreen(screen);
    QSurfaceFormat format;
    format.setAlphaBufferSize(8);
    setFormat(format);
    setFlags(Qt::FramelessWindowHint | Qt::BypassWindowManagerHint
             | Qt::WindowTransparentForInput | Qt::WindowDoesNotAcceptFocus);
}

//  from src/gui/kernel/qshapedpixmapdndwindow.cpp, line 28, as _ZN19QShapedPixmapWindowD1Ev
inline QShapedPixmapWindow::~QShapedPixmapWindow()
{
}

//  from src/gui/kernel/qshapedpixmapdndwindow.cpp, line 32, as _ZN19QShapedPixmapWindow9setPixmapERK7QPixmap
inline void QShapedPixmapWindow::setPixmap(const QPixmap &pixmap)
{
    m_pixmap = pixmap;
    if (!m_useCompositing) {
        const QBitmap mask = m_pixmap.mask();
        if (!mask.isNull()) {
            if (!handle())
                create();
            if (auto platformWindow = handle()) {
                const auto pixmapDpr = m_pixmap.devicePixelRatio();
                const auto winDpr = devicePixelRatio();
                const auto maskSize = (QSizeF(m_pixmap.size()) * winDpr / pixmapDpr).toSize();
                platformWindow->setMask(QBitmap::fromPixmap(mask.scaled(maskSize)));
            }
        }
    }
}

//  from src/gui/kernel/qshapedpixmapdndwindow.cpp, line 50, as _ZN19QShapedPixmapWindow10setHotspotERK6QPoint
inline void QShapedPixmapWindow::setHotspot(const QPoint &hotspot)
{
    m_hotSpot = hotspot;
}

//  from src/gui/kernel/qshapedpixmapdndwindow.cpp, line 68, as _ZN19QShapedPixmapWindow14updateGeometryERK6QPoint
inline void QShapedPixmapWindow::updateGeometry(const QPoint &pos)
{
    QSize size(1, 1);
    if (!m_pixmap.isNull()) {
        size = m_pixmap.deviceIndependentSize().toSize();
    }
    setGeometry(QRect(pos - m_hotSpot, size));
}
//  -----------------------------------------------------------------------

//  Only a class built on QShapedPixmapWindow may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQShapedPixmapWindow : QShapedPixmapWindow {
  using QShapedPixmapWindow::paintEvent;
};

//  A QShapedPixmapWindow that Python can take functions over in. Every QShapedPixmapWindow
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(draganddrop)
typedef void (*CuteQShapedPixmapWindowCall0)(const void *, QPaintEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
typedef int (*CuteQShapedPixmapWindowCall1)(const void *, int, int *);
typedef void * (*CuteQShapedPixmapWindowCall2)(const void *, QPoint *, int *);
typedef void (*CuteQShapedPixmapWindowCall3)(const void *, QResizeEvent *, int *);
typedef void (*CuteQShapedPixmapWindowCall4)(const void *, QExposeEvent *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQShapedPixmapWindowCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
typedef void * (*CuteQShapedPixmapWindowCall6)(const void *, int *);
typedef int (*CuteQShapedPixmapWindowCall7)(const void *, int *);
typedef const QSurfaceFormat * (*CuteQShapedPixmapWindowCall8)(const void *, int *);
typedef const QSize * (*CuteQShapedPixmapWindowCall9)(const void *, int *);
typedef void * (*CuteQShapedPixmapWindowCall10)(const void *, int *);
typedef void * (*CuteQShapedPixmapWindowCall11)(const void *, int *);
typedef void (*CuteQShapedPixmapWindowCall12)(const void *, QMoveEvent *, int *);
typedef void (*CuteQShapedPixmapWindowCall13)(const void *, QFocusEvent *, int *);
typedef void (*CuteQShapedPixmapWindowCall14)(const void *, QFocusEvent *, int *);
typedef void (*CuteQShapedPixmapWindowCall15)(const void *, QShowEvent *, int *);
typedef void (*CuteQShapedPixmapWindowCall16)(const void *, QHideEvent *, int *);
typedef void (*CuteQShapedPixmapWindowCall17)(const void *, QCloseEvent *, int *);
typedef void (*CuteQShapedPixmapWindowCall18)(const void *, QKeyEvent *, int *);
typedef void (*CuteQShapedPixmapWindowCall19)(const void *, QKeyEvent *, int *);
typedef void (*CuteQShapedPixmapWindowCall20)(const void *, QMouseEvent *, int *);
typedef void (*CuteQShapedPixmapWindowCall21)(const void *, QMouseEvent *, int *);
typedef void (*CuteQShapedPixmapWindowCall22)(const void *, QMouseEvent *, int *);
typedef void (*CuteQShapedPixmapWindowCall23)(const void *, QMouseEvent *, int *);
#if QT_CONFIG(wheelevent)
typedef void (*CuteQShapedPixmapWindowCall24)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(wheelevent)
typedef void (*CuteQShapedPixmapWindowCall25)(const void *, QTouchEvent *, int *);
#if QT_CONFIG(tabletevent)
typedef void (*CuteQShapedPixmapWindowCall26)(const void *, QTabletEvent *, int *);
#endif  // QT_CONFIG(tabletevent)
typedef bool (*CuteQShapedPixmapWindowCall27)(const void *, const QByteArray *, void *, qintptr *, int *);
typedef void * (*CuteQShapedPixmapWindowCall28)(const void *, int *);
typedef int (*CuteQShapedPixmapWindowCall29)(const void *, int *);
typedef void (*CuteQShapedPixmapWindowCall30)(const void *, QPainter *, int *);
typedef void * (*CuteQShapedPixmapWindowCall31)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQShapedPixmapWindowCall32)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQShapedPixmapWindowCall33)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQShapedPixmapWindowCall34)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQShapedPixmapWindowCall35)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQShapedPixmapWindowCall36)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQShapedPixmapWindowCall37)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQShapedPixmapWindow : public QShapedPixmapWindow {
public:
  using QShapedPixmapWindow::QShapedPixmapWindow;
  void *taken[38] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWindow10paintEventEP11QPaintEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZNK12QPaintDevice6metricENS_17PaintDeviceMetricE")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice10redirectedEP6QPoint")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow11resizeEventEP12QResizeEvent")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow11exposeEventEP12QExposeEvent")) {
      taken[4] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZNK12QPaintDevice11paintEngineEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSurface11surfaceTypeEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSurface6formatEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSurface4sizeEv")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWindow14accessibleRootEv")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWindow11focusObjectEv")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow9moveEventEP10QMoveEvent")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow12focusInEventEP11QFocusEvent")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow13focusOutEventEP11QFocusEvent")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow9showEventEP10QShowEvent")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow9hideEventEP10QHideEvent")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow10closeEventEP11QCloseEvent")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow13keyPressEventEP9QKeyEvent")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow15keyReleaseEventEP9QKeyEvent")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow15mousePressEventEP11QMouseEvent")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow17mouseReleaseEventEP11QMouseEvent")) {
      taken[21] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow21mouseDoubleClickEventEP11QMouseEvent")) {
      taken[22] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow14mouseMoveEventEP11QMouseEvent")) {
      taken[23] = call;
      return true;
    }
#if QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWindow10wheelEventEP11QWheelEvent")) {
      taken[24] = call;
      return true;
    }
#endif  // QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWindow10touchEventEP11QTouchEvent")) {
      taken[25] = call;
      return true;
    }
#if QT_CONFIG(tabletevent)
    if (!std::strcmp(key, "_ZN7QWindow11tabletEventEP12QTabletEvent")) {
      taken[26] = call;
      return true;
    }
#endif  // QT_CONFIG(tabletevent)
    if (!std::strcmp(key, "_ZN7QWindow11nativeEventERK10QByteArrayPvPx")) {
      taken[27] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSurface13surfaceHandleEv")) {
      taken[28] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice7devTypeEv")) {
      taken[29] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11initPainterEP8QPainter")) {
      taken[30] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice13sharedPainterEv")) {
      taken[31] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[32] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[33] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[34] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[35] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[36] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[37] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if QT_CONFIG(draganddrop)
  //  void QShapedPixmapWindow::paintEvent(QPaintEvent *a0)
  void paintEvent(QPaintEvent *a0) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQShapedPixmapWindowCall0 cuteCall = reinterpret_cast<CuteQShapedPixmapWindowCall0>(taken[0]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QShapedPixmapWindow::paintEvent(a0);
  }
#endif  // QT_CONFIG(draganddrop)

  //  int QRasterWindow::metric(PaintDeviceMetric metric) const
  int metric(QPaintDevice::PaintDeviceMetric metric) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQShapedPixmapWindowCall1 cuteCall = reinterpret_cast<CuteQShapedPixmapWindowCall1>(taken[1]);
      int cuteGiven = cuteCall(this, static_cast<int>(metric), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRasterWindow::metric(metric);
  }

  //  QPaintDevice *QRasterWindow::redirected(QPoint *a0) const
  QPaintDevice *redirected(QPoint *a0) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQShapedPixmapWindowCall2 cuteCall = reinterpret_cast<CuteQShapedPixmapWindowCall2>(taken[2]);
      void * cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintDevice *>(cuteGiven);
    }
    return QRasterWindow::redirected(a0);
  }

  //  void QRasterWindow::resizeEvent(QResizeEvent *event)
  void resizeEvent(QResizeEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQShapedPixmapWindowCall3 cuteCall = reinterpret_cast<CuteQShapedPixmapWindowCall3>(taken[3]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QRasterWindow::resizeEvent(event);
  }

  //  void QPaintDeviceWindow::exposeEvent(QExposeEvent *a0)
  void exposeEvent(QExposeEvent *a0) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQShapedPixmapWindowCall4 cuteCall = reinterpret_cast<CuteQShapedPixmapWindowCall4>(taken[4]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QPaintDeviceWindow::exposeEvent(a0);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QPaintDeviceWindow::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQShapedPixmapWindowCall5 cuteCall = reinterpret_cast<CuteQShapedPixmapWindowCall5>(taken[5]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QPaintDeviceWindow::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  QPaintEngine *QPaintDeviceWindow::paintEngine() const
  QPaintEngine *paintEngine() const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQShapedPixmapWindowCall6 cuteCall = reinterpret_cast<CuteQShapedPixmapWindowCall6>(taken[6]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintEngine *>(cuteGiven);
    }
    return QPaintDeviceWindow::paintEngine();
  }

  //  SurfaceType QWindow::surfaceType() const
  QSurface::SurfaceType surfaceType() const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQShapedPixmapWindowCall7 cuteCall = reinterpret_cast<CuteQShapedPixmapWindowCall7>(taken[7]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QSurface::SurfaceType>(cuteGiven);
    }
    return QWindow::surfaceType();
  }

  //  QSurfaceFormat QWindow::format() const
  QSurfaceFormat format() const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQShapedPixmapWindowCall8 cuteCall = reinterpret_cast<CuteQShapedPixmapWindowCall8>(taken[8]);
      const QSurfaceFormat * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWindow::format();
  }

  //  QSize QWindow::size() const
  QSize size() const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQShapedPixmapWindowCall9 cuteCall = reinterpret_cast<CuteQShapedPixmapWindowCall9>(taken[9]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWindow::size();
  }

  //  QAccessibleInterface *QWindow::accessibleRoot() const
  QAccessibleInterface *accessibleRoot() const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQShapedPixmapWindowCall10 cuteCall = reinterpret_cast<CuteQShapedPixmapWindowCall10>(taken[10]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QWindow::accessibleRoot();
  }

  //  QObject *QWindow::focusObject() const
  QObject *focusObject() const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQShapedPixmapWindowCall11 cuteCall = reinterpret_cast<CuteQShapedPixmapWindowCall11>(taken[11]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QObject *>(cuteGiven);
    }
    return QWindow::focusObject();
  }

  //  void QWindow::moveEvent(QMoveEvent *a0)
  void moveEvent(QMoveEvent *a0) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQShapedPixmapWindowCall12 cuteCall = reinterpret_cast<CuteQShapedPixmapWindowCall12>(taken[12]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::moveEvent(a0);
  }

  //  void QWindow::focusInEvent(QFocusEvent *a0)
  void focusInEvent(QFocusEvent *a0) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQShapedPixmapWindowCall13 cuteCall = reinterpret_cast<CuteQShapedPixmapWindowCall13>(taken[13]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::focusInEvent(a0);
  }

  //  void QWindow::focusOutEvent(QFocusEvent *a0)
  void focusOutEvent(QFocusEvent *a0) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQShapedPixmapWindowCall14 cuteCall = reinterpret_cast<CuteQShapedPixmapWindowCall14>(taken[14]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::focusOutEvent(a0);
  }

  //  void QWindow::showEvent(QShowEvent *a0)
  void showEvent(QShowEvent *a0) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQShapedPixmapWindowCall15 cuteCall = reinterpret_cast<CuteQShapedPixmapWindowCall15>(taken[15]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::showEvent(a0);
  }

  //  void QWindow::hideEvent(QHideEvent *a0)
  void hideEvent(QHideEvent *a0) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQShapedPixmapWindowCall16 cuteCall = reinterpret_cast<CuteQShapedPixmapWindowCall16>(taken[16]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::hideEvent(a0);
  }

  //  void QWindow::closeEvent(QCloseEvent *a0)
  void closeEvent(QCloseEvent *a0) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQShapedPixmapWindowCall17 cuteCall = reinterpret_cast<CuteQShapedPixmapWindowCall17>(taken[17]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::closeEvent(a0);
  }

  //  void QWindow::keyPressEvent(QKeyEvent *a0)
  void keyPressEvent(QKeyEvent *a0) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQShapedPixmapWindowCall18 cuteCall = reinterpret_cast<CuteQShapedPixmapWindowCall18>(taken[18]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::keyPressEvent(a0);
  }

  //  void QWindow::keyReleaseEvent(QKeyEvent *a0)
  void keyReleaseEvent(QKeyEvent *a0) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQShapedPixmapWindowCall19 cuteCall = reinterpret_cast<CuteQShapedPixmapWindowCall19>(taken[19]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::keyReleaseEvent(a0);
  }

  //  void QWindow::mousePressEvent(QMouseEvent *a0)
  void mousePressEvent(QMouseEvent *a0) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQShapedPixmapWindowCall20 cuteCall = reinterpret_cast<CuteQShapedPixmapWindowCall20>(taken[20]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::mousePressEvent(a0);
  }

  //  void QWindow::mouseReleaseEvent(QMouseEvent *a0)
  void mouseReleaseEvent(QMouseEvent *a0) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQShapedPixmapWindowCall21 cuteCall = reinterpret_cast<CuteQShapedPixmapWindowCall21>(taken[21]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::mouseReleaseEvent(a0);
  }

  //  void QWindow::mouseDoubleClickEvent(QMouseEvent *a0)
  void mouseDoubleClickEvent(QMouseEvent *a0) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQShapedPixmapWindowCall22 cuteCall = reinterpret_cast<CuteQShapedPixmapWindowCall22>(taken[22]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::mouseDoubleClickEvent(a0);
  }

  //  void QWindow::mouseMoveEvent(QMouseEvent *a0)
  void mouseMoveEvent(QMouseEvent *a0) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQShapedPixmapWindowCall23 cuteCall = reinterpret_cast<CuteQShapedPixmapWindowCall23>(taken[23]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::mouseMoveEvent(a0);
  }

#if QT_CONFIG(wheelevent)
  //  void QWindow::wheelEvent(QWheelEvent *a0)
  void wheelEvent(QWheelEvent *a0) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQShapedPixmapWindowCall24 cuteCall = reinterpret_cast<CuteQShapedPixmapWindowCall24>(taken[24]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::wheelEvent(a0);
  }
#endif  // QT_CONFIG(wheelevent)

  //  void QWindow::touchEvent(QTouchEvent *a0)
  void touchEvent(QTouchEvent *a0) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQShapedPixmapWindowCall25 cuteCall = reinterpret_cast<CuteQShapedPixmapWindowCall25>(taken[25]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::touchEvent(a0);
  }

#if QT_CONFIG(tabletevent)
  //  void QWindow::tabletEvent(QTabletEvent *a0)
  void tabletEvent(QTabletEvent *a0) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQShapedPixmapWindowCall26 cuteCall = reinterpret_cast<CuteQShapedPixmapWindowCall26>(taken[26]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::tabletEvent(a0);
  }
#endif  // QT_CONFIG(tabletevent)

  //  bool QWindow::nativeEvent(const QByteArray &eventType, void *message,
  //      qintptr *result)
  bool nativeEvent(
      const QByteArray &eventType,
      void *message,
      qintptr *result) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQShapedPixmapWindowCall27 cuteCall = reinterpret_cast<CuteQShapedPixmapWindowCall27>(taken[27]);
      bool cuteGiven = cuteCall(this, &eventType, message, result, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWindow::nativeEvent(eventType, message, result);
  }

  //  QPlatformSurface *QWindow::surfaceHandle() const
  QPlatformSurface *surfaceHandle() const override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQShapedPixmapWindowCall28 cuteCall = reinterpret_cast<CuteQShapedPixmapWindowCall28>(taken[28]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPlatformSurface *>(cuteGiven);
    }
    return QWindow::surfaceHandle();
  }

  //  int QPaintDevice::devType() const
  int devType() const override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQShapedPixmapWindowCall29 cuteCall = reinterpret_cast<CuteQShapedPixmapWindowCall29>(taken[29]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QPaintDevice::devType();
  }

  //  void QPaintDevice::initPainter(QPainter *painter) const
  void initPainter(QPainter *painter) const override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQShapedPixmapWindowCall30 cuteCall = reinterpret_cast<CuteQShapedPixmapWindowCall30>(taken[30]);
      cuteCall(this, painter, &cuteHandled);
      if (cuteHandled) return;
    }
    QPaintDevice::initPainter(painter);
  }

  //  QPainter *QPaintDevice::sharedPainter() const
  QPainter *sharedPainter() const override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQShapedPixmapWindowCall31 cuteCall = reinterpret_cast<CuteQShapedPixmapWindowCall31>(taken[31]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPainter *>(cuteGiven);
    }
    return QPaintDevice::sharedPainter();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQShapedPixmapWindowCall32 cuteCall = reinterpret_cast<CuteQShapedPixmapWindowCall32>(taken[32]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQShapedPixmapWindowCall33 cuteCall = reinterpret_cast<CuteQShapedPixmapWindowCall33>(taken[33]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQShapedPixmapWindowCall34 cuteCall = reinterpret_cast<CuteQShapedPixmapWindowCall34>(taken[34]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQShapedPixmapWindowCall35 cuteCall = reinterpret_cast<CuteQShapedPixmapWindowCall35>(taken[35]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQShapedPixmapWindowCall36 cuteCall = reinterpret_cast<CuteQShapedPixmapWindowCall36>(taken[36]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQShapedPixmapWindowCall37 cuteCall = reinterpret_cast<CuteQShapedPixmapWindowCall37>(taken[37]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  The extra method list of the class of Python this object is
  //  of: one for each class, made by ritual_cute_class_meta and
  //  handed over by ritual_cute_set_class_meta, with the function
  //  running its methods (cuteMetaInvoke of cute_slot_object). Qt
  //  asks 'metaObject()' for the list, as of every class moc
  //  wrote.
  const QMetaObject *cuteClassMeta = nullptr;
  int (*cuteMetaInvoke)(QObject *, const QMetaObject *, int,
                        void **) = nullptr;

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : QShapedPixmapWindow::metaObject();
  }

  //  Takes the extra method list (the index -0x43757465 is 'Cute'
  //  in ASCII) and its function, and hands that function each
  //  call of a method of the list by its number, with the list
  //  the method is in and its place there; every other call goes
  //  to Qt. The lists of the classes of Python a class is built
  //  on come before its own, as moc chains them. A list Python
  //  made has no 'static_metacall', where every one moc wrote has
  //  one: so no 'staticMetaObject' is named, which Qt does not
  //  offer for every class.
  int qt_metacall(QMetaObject::Call cuteKind, int cuteIndex,
                  void **cuteArguments) override {
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757465) {
      cuteClassMeta =
          static_cast<const QMetaObject *>(cuteArguments[0]);
      cuteMetaInvoke = reinterpret_cast<int (*)(
          QObject *, const QMetaObject *, int, void **)>(
          cuteArguments[1]);
      return 1;
    }
    if (cuteKind == QMetaObject::InvokeMetaMethod
        && cuteClassMeta && cuteMetaInvoke) {
      const QMetaObject *cuteOwner = cuteClassMeta;
      while (cuteOwner && cuteIndex < cuteOwner->methodOffset())
        cuteOwner = cuteOwner->superClass();
      if (cuteOwner && !cuteOwner->d.static_metacall)
        return cuteMetaInvoke(this, cuteOwner,
                              cuteIndex
                              - cuteOwner->methodOffset(),
                              cuteArguments);
    }
    return QShapedPixmapWindow::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QShapedPixmapWindow::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK19QShapedPixmapWindow10metaObjectEv(
    const QShapedPixmapWindow *self) {
  return self->metaObject();
}

//  void *QShapedPixmapWindow::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN19QShapedPixmapWindow11qt_metacastEPKc(
    QShapedPixmapWindow *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QShapedPixmapWindow::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN19QShapedPixmapWindow11qt_metacallEN11QMetaObject4CallEiPPv(
    QShapedPixmapWindow *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QShapedPixmapWindow::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN19QShapedPixmapWindow2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QShapedPixmapWindow::tr(s, c, n));
}

//  QShapedPixmapWindow::QShapedPixmapWindow(QScreen *screen)
extern "C" Q_DECL_EXPORT
QShapedPixmapWindow *ritual_ZN19QShapedPixmapWindowC1EP7QScreen(
    QScreen *screen) {
  return new CuteQShapedPixmapWindow(screen);
}

//  QShapedPixmapWindow::~QShapedPixmapWindow()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QShapedPixmapWindowD1Ev(QShapedPixmapWindow *self) {
  delete self;
}

//  void QShapedPixmapWindow::setUseCompositing(bool on)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QShapedPixmapWindow17setUseCompositingEb(
    QShapedPixmapWindow *self,
    bool on) {
  self->setUseCompositing(on);
}

//  void QShapedPixmapWindow::setPixmap(const QPixmap &pixmap)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QShapedPixmapWindow9setPixmapERK7QPixmap(
    QShapedPixmapWindow *self,
    const QPixmap *pixmap) {
  self->setPixmap(*pixmap);
}

//  void QShapedPixmapWindow::setHotspot(const QPoint &hotspot)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QShapedPixmapWindow10setHotspotERK6QPoint(
    QShapedPixmapWindow *self,
    const QPoint *hotspot) {
  self->setHotspot(*hotspot);
}

//  void QShapedPixmapWindow::updateGeometry(const QPoint &pos)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QShapedPixmapWindow14updateGeometryERK6QPoint(
    QShapedPixmapWindow *self,
    const QPoint *pos) {
  self->updateGeometry(*pos);
}

//  void QShapedPixmapWindow::paintEvent(QPaintEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QShapedPixmapWindow10paintEventEP11QPaintEvent(
    QShapedPixmapWindow *self,
    QPaintEvent *a0) {
  self->paintEvent(a0);
}

//  a Python function taken by a CuteQShapedPixmapWindow, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QShapedPixmapWindow(
    QShapedPixmapWindow *self,
    const char *key,
    void *call) {
  return static_cast<CuteQShapedPixmapWindow *>(self)->take(key, call);
}

//  the method list moc wrote for QShapedPixmapWindow, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QShapedPixmapWindow() {
  return &QShapedPixmapWindow::staticMetaObject;
}

//  void QShapedPixmapWindow::paintEvent(QPaintEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QShapedPixmapWindow10paintEventEP11QPaintEvent(
    QShapedPixmapWindow *self,
    QPaintEvent *a0) {
  static_cast<OwnQShapedPixmapWindow *>(self)->OwnQShapedPixmapWindow::paintEvent(
      a0);
}

#endif  // QT_CONFIG(draganddrop)
#endif  // QT_CONFIG(draganddrop)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)

//  reads the data member QPixmap QShapedPixmapWindow::m_pixmap
extern "C" Q_DECL_EXPORT
QPixmap *ritual_get_19QShapedPixmapWindow8m_pixmap(
    QShapedPixmapWindow *self) {
  return &self->m_pixmap;
}

//  writes the data member QPixmap QShapedPixmapWindow::m_pixmap
extern "C" Q_DECL_EXPORT
void ritual_set_19QShapedPixmapWindow8m_pixmap(
    QShapedPixmapWindow *self,
    const QPixmap *value) {
  self->m_pixmap = *value;
}

//  reads the data member QPoint QShapedPixmapWindow::m_hotSpot
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_19QShapedPixmapWindow9m_hotSpot(
    QShapedPixmapWindow *self) {
  return &self->m_hotSpot;
}

//  writes the data member QPoint QShapedPixmapWindow::m_hotSpot
extern "C" Q_DECL_EXPORT
void ritual_set_19QShapedPixmapWindow9m_hotSpot(
    QShapedPixmapWindow *self,
    const QPoint *value) {
  self->m_hotSpot = *value;
}

//  reads the data member bool QShapedPixmapWindow::m_useCompositing
extern "C" Q_DECL_EXPORT
bool ritual_get_19QShapedPixmapWindow16m_useCompositing(
    QShapedPixmapWindow *self) {
  return self->m_useCompositing;
}

//  writes the data member bool QShapedPixmapWindow::m_useCompositing
extern "C" Q_DECL_EXPORT
void ritual_set_19QShapedPixmapWindow16m_useCompositing(
    QShapedPixmapWindow *self,
    bool value) {
  self->m_useCompositing = value;
}

#endif  // QT_CONFIG(draganddrop)
#endif  // QT_CONFIG(draganddrop)
