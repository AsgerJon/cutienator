//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qpaintdevicewindow.h, Qt 6.12.0. Changes made here are lost,
//  save what is said here; see bin/dev_tooling/by_hand.txt.
//  Edited by hand on 2026-12-24 (the ledger's P261): the Cute++ class has a
//  destructor, which lets no window be made while one goes.
#include <QtCore/qobject.h>
#include <QtGui/qpaintdevicewindow.h>
#include <QtCore/qstring.h>
#include <QtCore/qrect.h>
#include <QtGui/qregion.h>
#include <QtGui/qsurfaceformat.h>
#include <QtCore/qsize.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on QPaintDeviceWindow may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQPaintDeviceWindow : QPaintDeviceWindow {
  using QPaintDeviceWindow::exposeEvent;
  using QPaintDeviceWindow::paintEvent;
  using QPaintDeviceWindow::metric;
  using QPaintDeviceWindow::event;
};

//  A QPaintDeviceWindow that Python can take functions over in. Every QPaintDeviceWindow
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQPaintDeviceWindowCall0)(const void *, QExposeEvent *, int *);
typedef void (*CuteQPaintDeviceWindowCall1)(const void *, QPaintEvent *, int *);
typedef int (*CuteQPaintDeviceWindowCall2)(const void *, int, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQPaintDeviceWindowCall3)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
typedef int (*CuteQPaintDeviceWindowCall4)(const void *, int *);
typedef const QSurfaceFormat * (*CuteQPaintDeviceWindowCall5)(const void *, int *);
typedef const QSize * (*CuteQPaintDeviceWindowCall6)(const void *, int *);
typedef void * (*CuteQPaintDeviceWindowCall7)(const void *, int *);
typedef void * (*CuteQPaintDeviceWindowCall8)(const void *, int *);
typedef void (*CuteQPaintDeviceWindowCall9)(const void *, QResizeEvent *, int *);
typedef void (*CuteQPaintDeviceWindowCall10)(const void *, QMoveEvent *, int *);
typedef void (*CuteQPaintDeviceWindowCall11)(const void *, QFocusEvent *, int *);
typedef void (*CuteQPaintDeviceWindowCall12)(const void *, QFocusEvent *, int *);
typedef void (*CuteQPaintDeviceWindowCall13)(const void *, QShowEvent *, int *);
typedef void (*CuteQPaintDeviceWindowCall14)(const void *, QHideEvent *, int *);
typedef void (*CuteQPaintDeviceWindowCall15)(const void *, QCloseEvent *, int *);
typedef void (*CuteQPaintDeviceWindowCall16)(const void *, QKeyEvent *, int *);
typedef void (*CuteQPaintDeviceWindowCall17)(const void *, QKeyEvent *, int *);
typedef void (*CuteQPaintDeviceWindowCall18)(const void *, QMouseEvent *, int *);
typedef void (*CuteQPaintDeviceWindowCall19)(const void *, QMouseEvent *, int *);
typedef void (*CuteQPaintDeviceWindowCall20)(const void *, QMouseEvent *, int *);
typedef void (*CuteQPaintDeviceWindowCall21)(const void *, QMouseEvent *, int *);
#if QT_CONFIG(wheelevent)
typedef void (*CuteQPaintDeviceWindowCall22)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(wheelevent)
typedef void (*CuteQPaintDeviceWindowCall23)(const void *, QTouchEvent *, int *);
#if QT_CONFIG(tabletevent)
typedef void (*CuteQPaintDeviceWindowCall24)(const void *, QTabletEvent *, int *);
#endif  // QT_CONFIG(tabletevent)
typedef bool (*CuteQPaintDeviceWindowCall25)(const void *, const QByteArray *, void *, qintptr *, int *);
typedef int (*CuteQPaintDeviceWindowCall26)(const void *, int *);
typedef void (*CuteQPaintDeviceWindowCall27)(const void *, QPainter *, int *);
typedef void * (*CuteQPaintDeviceWindowCall28)(const void *, QPoint *, int *);
typedef void * (*CuteQPaintDeviceWindowCall29)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQPaintDeviceWindowCall30)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPaintDeviceWindowCall31)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPaintDeviceWindowCall32)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPaintDeviceWindowCall33)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPaintDeviceWindowCall34)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPaintDeviceWindowCall35)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQPaintDeviceWindow : public QPaintDeviceWindow {
public:
  using QPaintDeviceWindow::QPaintDeviceWindow;

  //  By hand on 2026-12-24 (the ledger's P261): a window shown inside of one
  //  that is not there yet is made as that one is. Qt's destructor takes it
  //  out of that one, and made it then, for an object half gone.
  ~CuteQPaintDeviceWindow() override {
    if (handle() || !isVisible()) return;
    const QSignalBlocker quiet(this);
    setVisible(false);
  }

  void *taken[36] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN7QWindow11exposeEventEP12QExposeEvent")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow10paintEventEP11QPaintEvent")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice6metricENS_17PaintDeviceMetricE")) {
      taken[2] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZNK8QSurface11surfaceTypeEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSurface6formatEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSurface4sizeEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWindow14accessibleRootEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWindow11focusObjectEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow11resizeEventEP12QResizeEvent")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow9moveEventEP10QMoveEvent")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow12focusInEventEP11QFocusEvent")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow13focusOutEventEP11QFocusEvent")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow9showEventEP10QShowEvent")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow9hideEventEP10QHideEvent")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow10closeEventEP11QCloseEvent")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow13keyPressEventEP9QKeyEvent")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow15keyReleaseEventEP9QKeyEvent")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow15mousePressEventEP11QMouseEvent")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow17mouseReleaseEventEP11QMouseEvent")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow21mouseDoubleClickEventEP11QMouseEvent")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow14mouseMoveEventEP11QMouseEvent")) {
      taken[21] = call;
      return true;
    }
#if QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWindow10wheelEventEP11QWheelEvent")) {
      taken[22] = call;
      return true;
    }
#endif  // QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWindow10touchEventEP11QTouchEvent")) {
      taken[23] = call;
      return true;
    }
#if QT_CONFIG(tabletevent)
    if (!std::strcmp(key, "_ZN7QWindow11tabletEventEP12QTabletEvent")) {
      taken[24] = call;
      return true;
    }
#endif  // QT_CONFIG(tabletevent)
    if (!std::strcmp(key, "_ZN7QWindow11nativeEventERK10QByteArrayPvPx")) {
      taken[25] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice7devTypeEv")) {
      taken[26] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11initPainterEP8QPainter")) {
      taken[27] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice10redirectedEP6QPoint")) {
      taken[28] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice13sharedPainterEv")) {
      taken[29] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[30] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[31] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[32] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[33] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[34] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[35] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  void QPaintDeviceWindow::exposeEvent(QExposeEvent *a0)
  void exposeEvent(QExposeEvent *a0) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQPaintDeviceWindowCall0 cuteCall = reinterpret_cast<CuteQPaintDeviceWindowCall0>(taken[0]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QPaintDeviceWindow::exposeEvent(a0);
  }

  //  void QPaintDeviceWindow::paintEvent(QPaintEvent *event)
  void paintEvent(QPaintEvent *event) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQPaintDeviceWindowCall1 cuteCall = reinterpret_cast<CuteQPaintDeviceWindowCall1>(taken[1]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QPaintDeviceWindow::paintEvent(event);
  }

  //  int QPaintDeviceWindow::metric(PaintDeviceMetric metric) const
  int metric(QPaintDevice::PaintDeviceMetric metric) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQPaintDeviceWindowCall2 cuteCall = reinterpret_cast<CuteQPaintDeviceWindowCall2>(taken[2]);
      int cuteGiven = cuteCall(this, static_cast<int>(metric), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QPaintDeviceWindow::metric(metric);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QPaintDeviceWindow::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQPaintDeviceWindowCall3 cuteCall = reinterpret_cast<CuteQPaintDeviceWindowCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QPaintDeviceWindow::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  SurfaceType QWindow::surfaceType() const
  QSurface::SurfaceType surfaceType() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQPaintDeviceWindowCall4 cuteCall = reinterpret_cast<CuteQPaintDeviceWindowCall4>(taken[4]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QSurface::SurfaceType>(cuteGiven);
    }
    return QWindow::surfaceType();
  }

  //  QSurfaceFormat QWindow::format() const
  QSurfaceFormat format() const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQPaintDeviceWindowCall5 cuteCall = reinterpret_cast<CuteQPaintDeviceWindowCall5>(taken[5]);
      const QSurfaceFormat * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWindow::format();
  }

  //  QSize QWindow::size() const
  QSize size() const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQPaintDeviceWindowCall6 cuteCall = reinterpret_cast<CuteQPaintDeviceWindowCall6>(taken[6]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWindow::size();
  }

  //  QAccessibleInterface *QWindow::accessibleRoot() const
  QAccessibleInterface *accessibleRoot() const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQPaintDeviceWindowCall7 cuteCall = reinterpret_cast<CuteQPaintDeviceWindowCall7>(taken[7]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QWindow::accessibleRoot();
  }

  //  QObject *QWindow::focusObject() const
  QObject *focusObject() const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQPaintDeviceWindowCall8 cuteCall = reinterpret_cast<CuteQPaintDeviceWindowCall8>(taken[8]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QObject *>(cuteGiven);
    }
    return QWindow::focusObject();
  }

  //  void QWindow::resizeEvent(QResizeEvent *a0)
  void resizeEvent(QResizeEvent *a0) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQPaintDeviceWindowCall9 cuteCall = reinterpret_cast<CuteQPaintDeviceWindowCall9>(taken[9]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::resizeEvent(a0);
  }

  //  void QWindow::moveEvent(QMoveEvent *a0)
  void moveEvent(QMoveEvent *a0) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQPaintDeviceWindowCall10 cuteCall = reinterpret_cast<CuteQPaintDeviceWindowCall10>(taken[10]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::moveEvent(a0);
  }

  //  void QWindow::focusInEvent(QFocusEvent *a0)
  void focusInEvent(QFocusEvent *a0) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQPaintDeviceWindowCall11 cuteCall = reinterpret_cast<CuteQPaintDeviceWindowCall11>(taken[11]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::focusInEvent(a0);
  }

  //  void QWindow::focusOutEvent(QFocusEvent *a0)
  void focusOutEvent(QFocusEvent *a0) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQPaintDeviceWindowCall12 cuteCall = reinterpret_cast<CuteQPaintDeviceWindowCall12>(taken[12]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::focusOutEvent(a0);
  }

  //  void QWindow::showEvent(QShowEvent *a0)
  void showEvent(QShowEvent *a0) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQPaintDeviceWindowCall13 cuteCall = reinterpret_cast<CuteQPaintDeviceWindowCall13>(taken[13]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::showEvent(a0);
  }

  //  void QWindow::hideEvent(QHideEvent *a0)
  void hideEvent(QHideEvent *a0) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQPaintDeviceWindowCall14 cuteCall = reinterpret_cast<CuteQPaintDeviceWindowCall14>(taken[14]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::hideEvent(a0);
  }

  //  void QWindow::closeEvent(QCloseEvent *a0)
  void closeEvent(QCloseEvent *a0) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQPaintDeviceWindowCall15 cuteCall = reinterpret_cast<CuteQPaintDeviceWindowCall15>(taken[15]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::closeEvent(a0);
  }

  //  void QWindow::keyPressEvent(QKeyEvent *a0)
  void keyPressEvent(QKeyEvent *a0) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQPaintDeviceWindowCall16 cuteCall = reinterpret_cast<CuteQPaintDeviceWindowCall16>(taken[16]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::keyPressEvent(a0);
  }

  //  void QWindow::keyReleaseEvent(QKeyEvent *a0)
  void keyReleaseEvent(QKeyEvent *a0) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQPaintDeviceWindowCall17 cuteCall = reinterpret_cast<CuteQPaintDeviceWindowCall17>(taken[17]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::keyReleaseEvent(a0);
  }

  //  void QWindow::mousePressEvent(QMouseEvent *a0)
  void mousePressEvent(QMouseEvent *a0) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQPaintDeviceWindowCall18 cuteCall = reinterpret_cast<CuteQPaintDeviceWindowCall18>(taken[18]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::mousePressEvent(a0);
  }

  //  void QWindow::mouseReleaseEvent(QMouseEvent *a0)
  void mouseReleaseEvent(QMouseEvent *a0) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQPaintDeviceWindowCall19 cuteCall = reinterpret_cast<CuteQPaintDeviceWindowCall19>(taken[19]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::mouseReleaseEvent(a0);
  }

  //  void QWindow::mouseDoubleClickEvent(QMouseEvent *a0)
  void mouseDoubleClickEvent(QMouseEvent *a0) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQPaintDeviceWindowCall20 cuteCall = reinterpret_cast<CuteQPaintDeviceWindowCall20>(taken[20]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::mouseDoubleClickEvent(a0);
  }

  //  void QWindow::mouseMoveEvent(QMouseEvent *a0)
  void mouseMoveEvent(QMouseEvent *a0) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQPaintDeviceWindowCall21 cuteCall = reinterpret_cast<CuteQPaintDeviceWindowCall21>(taken[21]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::mouseMoveEvent(a0);
  }

#if QT_CONFIG(wheelevent)
  //  void QWindow::wheelEvent(QWheelEvent *a0)
  void wheelEvent(QWheelEvent *a0) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQPaintDeviceWindowCall22 cuteCall = reinterpret_cast<CuteQPaintDeviceWindowCall22>(taken[22]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::wheelEvent(a0);
  }
#endif  // QT_CONFIG(wheelevent)

  //  void QWindow::touchEvent(QTouchEvent *a0)
  void touchEvent(QTouchEvent *a0) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQPaintDeviceWindowCall23 cuteCall = reinterpret_cast<CuteQPaintDeviceWindowCall23>(taken[23]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::touchEvent(a0);
  }

#if QT_CONFIG(tabletevent)
  //  void QWindow::tabletEvent(QTabletEvent *a0)
  void tabletEvent(QTabletEvent *a0) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQPaintDeviceWindowCall24 cuteCall = reinterpret_cast<CuteQPaintDeviceWindowCall24>(taken[24]);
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
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQPaintDeviceWindowCall25 cuteCall = reinterpret_cast<CuteQPaintDeviceWindowCall25>(taken[25]);
      bool cuteGiven = cuteCall(this, &eventType, message, result, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWindow::nativeEvent(eventType, message, result);
  }

  //  int QPaintDevice::devType() const
  int devType() const override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQPaintDeviceWindowCall26 cuteCall = reinterpret_cast<CuteQPaintDeviceWindowCall26>(taken[26]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QPaintDevice::devType();
  }

  //  void QPaintDevice::initPainter(QPainter *painter) const
  void initPainter(QPainter *painter) const override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQPaintDeviceWindowCall27 cuteCall = reinterpret_cast<CuteQPaintDeviceWindowCall27>(taken[27]);
      cuteCall(this, painter, &cuteHandled);
      if (cuteHandled) return;
    }
    QPaintDevice::initPainter(painter);
  }

  //  QPaintDevice *QPaintDevice::redirected(QPoint *offset) const
  QPaintDevice *redirected(QPoint *offset) const override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQPaintDeviceWindowCall28 cuteCall = reinterpret_cast<CuteQPaintDeviceWindowCall28>(taken[28]);
      void * cuteGiven = cuteCall(this, offset, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintDevice *>(cuteGiven);
    }
    return QPaintDevice::redirected(offset);
  }

  //  QPainter *QPaintDevice::sharedPainter() const
  QPainter *sharedPainter() const override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQPaintDeviceWindowCall29 cuteCall = reinterpret_cast<CuteQPaintDeviceWindowCall29>(taken[29]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPainter *>(cuteGiven);
    }
    return QPaintDevice::sharedPainter();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQPaintDeviceWindowCall30 cuteCall = reinterpret_cast<CuteQPaintDeviceWindowCall30>(taken[30]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQPaintDeviceWindowCall31 cuteCall = reinterpret_cast<CuteQPaintDeviceWindowCall31>(taken[31]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQPaintDeviceWindowCall32 cuteCall = reinterpret_cast<CuteQPaintDeviceWindowCall32>(taken[32]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQPaintDeviceWindowCall33 cuteCall = reinterpret_cast<CuteQPaintDeviceWindowCall33>(taken[33]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQPaintDeviceWindowCall34 cuteCall = reinterpret_cast<CuteQPaintDeviceWindowCall34>(taken[34]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQPaintDeviceWindowCall35 cuteCall = reinterpret_cast<CuteQPaintDeviceWindowCall35>(taken[35]);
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
    return cuteClassMeta ? cuteClassMeta : QPaintDeviceWindow::metaObject();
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
    return QPaintDeviceWindow::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QPaintDeviceWindow::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK18QPaintDeviceWindow10metaObjectEv(
    const QPaintDeviceWindow *self) {
  return self->metaObject();
}

//  void *QPaintDeviceWindow::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN18QPaintDeviceWindow11qt_metacastEPKc(
    QPaintDeviceWindow *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QPaintDeviceWindow::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN18QPaintDeviceWindow11qt_metacallEN11QMetaObject4CallEiPPv(
    QPaintDeviceWindow *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QPaintDeviceWindow::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18QPaintDeviceWindow2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QPaintDeviceWindow::tr(s, c, n));
}

//  void QPaintDeviceWindow::update(const QRect &rect)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QPaintDeviceWindow6updateERK5QRect(
    QPaintDeviceWindow *self,
    const QRect *rect) {
  self->update(*rect);
}

//  void QPaintDeviceWindow::update(const QRegion &region)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QPaintDeviceWindow6updateERK7QRegion(
    QPaintDeviceWindow *self,
    const QRegion *region) {
  self->update(*region);
}

//  void QPaintDeviceWindow::update()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QPaintDeviceWindow6updateEv(QPaintDeviceWindow *self) {
  self->update();
}

//  void QPaintDeviceWindow::exposeEvent(QExposeEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QPaintDeviceWindow11exposeEventEP12QExposeEvent(
    QPaintDeviceWindow *self,
    QExposeEvent *a0) {
  self->exposeEvent(a0);
}

//  void QPaintDeviceWindow::paintEvent(QPaintEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QPaintDeviceWindow10paintEventEP11QPaintEvent(
    QPaintDeviceWindow *self,
    QPaintEvent *event) {
  self->paintEvent(event);
}

//  int QPaintDeviceWindow::metric(PaintDeviceMetric metric) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18QPaintDeviceWindow6metricEN12QPaintDevice17PaintDeviceMetricE(
    const QPaintDeviceWindow *self,
    QPaintDevice::PaintDeviceMetric metric) {
  return self->metric(metric);
}

//  bool QPaintDeviceWindow::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QPaintDeviceWindow5eventEP6QEvent(
    QPaintDeviceWindow *self,
    QEvent *event) {
  return self->event(event);
}

//  QPaintEngine *QPaintDeviceWindow::paintEngine() const
extern "C" Q_DECL_EXPORT
QPaintEngine *ritual_ZNK18QPaintDeviceWindow11paintEngineEv(
    const QPaintDeviceWindow *self) {
  return static_cast<const QPaintDevice *>(self)->paintEngine();
}

//  QPaintDeviceWindow as the QPaintDevice it is built on
extern "C" Q_DECL_EXPORT
QPaintDevice *ritual_cast_QPaintDeviceWindow_QPaintDevice(
    QPaintDeviceWindow *self) {
  return static_cast<QPaintDevice *>(self);
}

//  a Python function taken by a CuteQPaintDeviceWindow, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QPaintDeviceWindow(
    QPaintDeviceWindow *self,
    const char *key,
    void *call) {
  return static_cast<CuteQPaintDeviceWindow *>(self)->take(key, call);
}

//  the method list moc wrote for QPaintDeviceWindow, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QPaintDeviceWindow() {
  return &QPaintDeviceWindow::staticMetaObject;
}

//  void QPaintDeviceWindow::exposeEvent(QExposeEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18QPaintDeviceWindow11exposeEventEP12QExposeEvent(
    QPaintDeviceWindow *self,
    QExposeEvent *a0) {
  static_cast<OwnQPaintDeviceWindow *>(self)->OwnQPaintDeviceWindow::exposeEvent(
      a0);
}

//  void QPaintDeviceWindow::paintEvent(QPaintEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18QPaintDeviceWindow10paintEventEP11QPaintEvent(
    QPaintDeviceWindow *self,
    QPaintEvent *event) {
  static_cast<OwnQPaintDeviceWindow *>(self)->OwnQPaintDeviceWindow::paintEvent(
      event);
}

//  int QPaintDeviceWindow::metric(PaintDeviceMetric metric) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK18QPaintDeviceWindow6metricEN12QPaintDevice17PaintDeviceMetricE(
    const QPaintDeviceWindow *self,
    QPaintDevice::PaintDeviceMetric metric) {
  return static_cast<const OwnQPaintDeviceWindow *>(self)->OwnQPaintDeviceWindow::metric(
      metric);
}

//  bool QPaintDeviceWindow::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN18QPaintDeviceWindow5eventEP6QEvent(
    QPaintDeviceWindow *self,
    QEvent *event) {
  return static_cast<OwnQPaintDeviceWindow *>(self)->OwnQPaintDeviceWindow::event(
      event);
}
