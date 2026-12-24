//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qrasterwindow.h, Qt 6.12.0. Changes made here are lost, save what
//  is said here; see bin/dev_tooling/by_hand.txt. Edited by hand on
//  2026-12-24 (the ledger's P261): the Cute++ class has a destructor, which
//  lets no window be made while one goes. Edited by hand on 2026-12-24 (the
//  ledger's P288): 'CuteQRasterWindow', 'CutePlacedQRasterWindow',
//  'ritual_cute_placed_size_QRasterWindow',
//  'ritual_cute_place_QRasterWindow'.
#include <new>
#include <QtCore/qobject.h>
#include <QtGui/qrasterwindow.h>
#include <QtCore/qstring.h>
#include <QtGui/qsurfaceformat.h>
#include <QtCore/qsize.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on QRasterWindow may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQRasterWindow : QRasterWindow {
  using QRasterWindow::metric;
  using QRasterWindow::redirected;
  using QRasterWindow::resizeEvent;
};

//  A QRasterWindow that Python can take functions over in. Every QRasterWindow
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQRasterWindowCall0)(const void *, int, int *);
typedef void * (*CuteQRasterWindowCall1)(const void *, QPoint *, int *);
typedef void (*CuteQRasterWindowCall2)(const void *, QResizeEvent *, int *);
typedef void (*CuteQRasterWindowCall3)(const void *, QExposeEvent *, int *);
typedef void (*CuteQRasterWindowCall4)(const void *, QPaintEvent *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQRasterWindowCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
typedef int (*CuteQRasterWindowCall6)(const void *, int *);
typedef const QSurfaceFormat * (*CuteQRasterWindowCall7)(const void *, int *);
typedef const QSize * (*CuteQRasterWindowCall8)(const void *, int *);
typedef void * (*CuteQRasterWindowCall9)(const void *, int *);
typedef void * (*CuteQRasterWindowCall10)(const void *, int *);
typedef void (*CuteQRasterWindowCall11)(const void *, QMoveEvent *, int *);
typedef void (*CuteQRasterWindowCall12)(const void *, QFocusEvent *, int *);
typedef void (*CuteQRasterWindowCall13)(const void *, QFocusEvent *, int *);
typedef void (*CuteQRasterWindowCall14)(const void *, QShowEvent *, int *);
typedef void (*CuteQRasterWindowCall15)(const void *, QHideEvent *, int *);
typedef void (*CuteQRasterWindowCall16)(const void *, QCloseEvent *, int *);
typedef void (*CuteQRasterWindowCall17)(const void *, QKeyEvent *, int *);
typedef void (*CuteQRasterWindowCall18)(const void *, QKeyEvent *, int *);
typedef void (*CuteQRasterWindowCall19)(const void *, QMouseEvent *, int *);
typedef void (*CuteQRasterWindowCall20)(const void *, QMouseEvent *, int *);
typedef void (*CuteQRasterWindowCall21)(const void *, QMouseEvent *, int *);
typedef void (*CuteQRasterWindowCall22)(const void *, QMouseEvent *, int *);
#if QT_CONFIG(wheelevent)
typedef void (*CuteQRasterWindowCall23)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(wheelevent)
typedef void (*CuteQRasterWindowCall24)(const void *, QTouchEvent *, int *);
#if QT_CONFIG(tabletevent)
typedef void (*CuteQRasterWindowCall25)(const void *, QTabletEvent *, int *);
#endif  // QT_CONFIG(tabletevent)
typedef bool (*CuteQRasterWindowCall26)(const void *, const QByteArray *, void *, qintptr *, int *);
typedef int (*CuteQRasterWindowCall27)(const void *, int *);
typedef void (*CuteQRasterWindowCall28)(const void *, QPainter *, int *);
typedef void * (*CuteQRasterWindowCall29)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQRasterWindowCall30)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRasterWindowCall31)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRasterWindowCall32)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRasterWindowCall33)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRasterWindowCall34)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRasterWindowCall35)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQRasterWindow : public QRasterWindow {
public:
  using QRasterWindow::QRasterWindow;

  //  By hand on 2026-12-24 (the ledger's P261): a window shown inside of one
  //  that is not there yet is made as that one is. Qt's destructor takes it
  //  out of that one, and made it then, for an object half gone.
  ~CuteQRasterWindow() override {
    if (handle() || !isVisible()) return;
    const QSignalBlocker quiet(this);
    setVisible(false);
  }

  void *taken[36] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK12QPaintDevice6metricENS_17PaintDeviceMetricE")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice10redirectedEP6QPoint")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow11resizeEventEP12QResizeEvent")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow11exposeEventEP12QExposeEvent")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow10paintEventEP11QPaintEvent")) {
      taken[4] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZNK8QSurface11surfaceTypeEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSurface6formatEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSurface4sizeEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWindow14accessibleRootEv")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWindow11focusObjectEv")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow9moveEventEP10QMoveEvent")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow12focusInEventEP11QFocusEvent")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow13focusOutEventEP11QFocusEvent")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow9showEventEP10QShowEvent")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow9hideEventEP10QHideEvent")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow10closeEventEP11QCloseEvent")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow13keyPressEventEP9QKeyEvent")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow15keyReleaseEventEP9QKeyEvent")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow15mousePressEventEP11QMouseEvent")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow17mouseReleaseEventEP11QMouseEvent")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow21mouseDoubleClickEventEP11QMouseEvent")) {
      taken[21] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow14mouseMoveEventEP11QMouseEvent")) {
      taken[22] = call;
      return true;
    }
#if QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWindow10wheelEventEP11QWheelEvent")) {
      taken[23] = call;
      return true;
    }
#endif  // QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWindow10touchEventEP11QTouchEvent")) {
      taken[24] = call;
      return true;
    }
#if QT_CONFIG(tabletevent)
    if (!std::strcmp(key, "_ZN7QWindow11tabletEventEP12QTabletEvent")) {
      taken[25] = call;
      return true;
    }
#endif  // QT_CONFIG(tabletevent)
    if (!std::strcmp(key, "_ZN7QWindow11nativeEventERK10QByteArrayPvPx")) {
      taken[26] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice7devTypeEv")) {
      taken[27] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11initPainterEP8QPainter")) {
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

  //  int QRasterWindow::metric(PaintDeviceMetric metric) const
  int metric(QPaintDevice::PaintDeviceMetric metric) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQRasterWindowCall0 cuteCall = reinterpret_cast<CuteQRasterWindowCall0>(taken[0]);
      int cuteGiven = cuteCall(this, static_cast<int>(metric), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRasterWindow::metric(metric);
  }

  //  QPaintDevice *QRasterWindow::redirected(QPoint *a0) const
  QPaintDevice *redirected(QPoint *a0) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQRasterWindowCall1 cuteCall = reinterpret_cast<CuteQRasterWindowCall1>(taken[1]);
      void * cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintDevice *>(cuteGiven);
    }
    return QRasterWindow::redirected(a0);
  }

  //  void QRasterWindow::resizeEvent(QResizeEvent *event)
  void resizeEvent(QResizeEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQRasterWindowCall2 cuteCall = reinterpret_cast<CuteQRasterWindowCall2>(taken[2]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QRasterWindow::resizeEvent(event);
  }

  //  void QPaintDeviceWindow::exposeEvent(QExposeEvent *a0)
  void exposeEvent(QExposeEvent *a0) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQRasterWindowCall3 cuteCall = reinterpret_cast<CuteQRasterWindowCall3>(taken[3]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QPaintDeviceWindow::exposeEvent(a0);
  }

  //  void QPaintDeviceWindow::paintEvent(QPaintEvent *event)
  void paintEvent(QPaintEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQRasterWindowCall4 cuteCall = reinterpret_cast<CuteQRasterWindowCall4>(taken[4]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QPaintDeviceWindow::paintEvent(event);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QPaintDeviceWindow::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQRasterWindowCall5 cuteCall = reinterpret_cast<CuteQRasterWindowCall5>(taken[5]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QPaintDeviceWindow::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  SurfaceType QWindow::surfaceType() const
  QSurface::SurfaceType surfaceType() const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQRasterWindowCall6 cuteCall = reinterpret_cast<CuteQRasterWindowCall6>(taken[6]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QSurface::SurfaceType>(cuteGiven);
    }
    return QWindow::surfaceType();
  }

  //  QSurfaceFormat QWindow::format() const
  QSurfaceFormat format() const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQRasterWindowCall7 cuteCall = reinterpret_cast<CuteQRasterWindowCall7>(taken[7]);
      const QSurfaceFormat * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWindow::format();
  }

  //  QSize QWindow::size() const
  QSize size() const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQRasterWindowCall8 cuteCall = reinterpret_cast<CuteQRasterWindowCall8>(taken[8]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWindow::size();
  }

  //  QAccessibleInterface *QWindow::accessibleRoot() const
  QAccessibleInterface *accessibleRoot() const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQRasterWindowCall9 cuteCall = reinterpret_cast<CuteQRasterWindowCall9>(taken[9]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QWindow::accessibleRoot();
  }

  //  QObject *QWindow::focusObject() const
  QObject *focusObject() const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQRasterWindowCall10 cuteCall = reinterpret_cast<CuteQRasterWindowCall10>(taken[10]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QObject *>(cuteGiven);
    }
    return QWindow::focusObject();
  }

  //  void QWindow::moveEvent(QMoveEvent *a0)
  void moveEvent(QMoveEvent *a0) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQRasterWindowCall11 cuteCall = reinterpret_cast<CuteQRasterWindowCall11>(taken[11]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::moveEvent(a0);
  }

  //  void QWindow::focusInEvent(QFocusEvent *a0)
  void focusInEvent(QFocusEvent *a0) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQRasterWindowCall12 cuteCall = reinterpret_cast<CuteQRasterWindowCall12>(taken[12]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::focusInEvent(a0);
  }

  //  void QWindow::focusOutEvent(QFocusEvent *a0)
  void focusOutEvent(QFocusEvent *a0) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQRasterWindowCall13 cuteCall = reinterpret_cast<CuteQRasterWindowCall13>(taken[13]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::focusOutEvent(a0);
  }

  //  void QWindow::showEvent(QShowEvent *a0)
  void showEvent(QShowEvent *a0) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQRasterWindowCall14 cuteCall = reinterpret_cast<CuteQRasterWindowCall14>(taken[14]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::showEvent(a0);
  }

  //  void QWindow::hideEvent(QHideEvent *a0)
  void hideEvent(QHideEvent *a0) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQRasterWindowCall15 cuteCall = reinterpret_cast<CuteQRasterWindowCall15>(taken[15]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::hideEvent(a0);
  }

  //  void QWindow::closeEvent(QCloseEvent *a0)
  void closeEvent(QCloseEvent *a0) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQRasterWindowCall16 cuteCall = reinterpret_cast<CuteQRasterWindowCall16>(taken[16]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::closeEvent(a0);
  }

  //  void QWindow::keyPressEvent(QKeyEvent *a0)
  void keyPressEvent(QKeyEvent *a0) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQRasterWindowCall17 cuteCall = reinterpret_cast<CuteQRasterWindowCall17>(taken[17]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::keyPressEvent(a0);
  }

  //  void QWindow::keyReleaseEvent(QKeyEvent *a0)
  void keyReleaseEvent(QKeyEvent *a0) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQRasterWindowCall18 cuteCall = reinterpret_cast<CuteQRasterWindowCall18>(taken[18]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::keyReleaseEvent(a0);
  }

  //  void QWindow::mousePressEvent(QMouseEvent *a0)
  void mousePressEvent(QMouseEvent *a0) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQRasterWindowCall19 cuteCall = reinterpret_cast<CuteQRasterWindowCall19>(taken[19]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::mousePressEvent(a0);
  }

  //  void QWindow::mouseReleaseEvent(QMouseEvent *a0)
  void mouseReleaseEvent(QMouseEvent *a0) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQRasterWindowCall20 cuteCall = reinterpret_cast<CuteQRasterWindowCall20>(taken[20]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::mouseReleaseEvent(a0);
  }

  //  void QWindow::mouseDoubleClickEvent(QMouseEvent *a0)
  void mouseDoubleClickEvent(QMouseEvent *a0) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQRasterWindowCall21 cuteCall = reinterpret_cast<CuteQRasterWindowCall21>(taken[21]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::mouseDoubleClickEvent(a0);
  }

  //  void QWindow::mouseMoveEvent(QMouseEvent *a0)
  void mouseMoveEvent(QMouseEvent *a0) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQRasterWindowCall22 cuteCall = reinterpret_cast<CuteQRasterWindowCall22>(taken[22]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::mouseMoveEvent(a0);
  }

#if QT_CONFIG(wheelevent)
  //  void QWindow::wheelEvent(QWheelEvent *a0)
  void wheelEvent(QWheelEvent *a0) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQRasterWindowCall23 cuteCall = reinterpret_cast<CuteQRasterWindowCall23>(taken[23]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::wheelEvent(a0);
  }
#endif  // QT_CONFIG(wheelevent)

  //  void QWindow::touchEvent(QTouchEvent *a0)
  void touchEvent(QTouchEvent *a0) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQRasterWindowCall24 cuteCall = reinterpret_cast<CuteQRasterWindowCall24>(taken[24]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::touchEvent(a0);
  }

#if QT_CONFIG(tabletevent)
  //  void QWindow::tabletEvent(QTabletEvent *a0)
  void tabletEvent(QTabletEvent *a0) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQRasterWindowCall25 cuteCall = reinterpret_cast<CuteQRasterWindowCall25>(taken[25]);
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
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQRasterWindowCall26 cuteCall = reinterpret_cast<CuteQRasterWindowCall26>(taken[26]);
      bool cuteGiven = cuteCall(this, &eventType, message, result, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWindow::nativeEvent(eventType, message, result);
  }

  //  int QPaintDevice::devType() const
  int devType() const override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQRasterWindowCall27 cuteCall = reinterpret_cast<CuteQRasterWindowCall27>(taken[27]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QPaintDevice::devType();
  }

  //  void QPaintDevice::initPainter(QPainter *painter) const
  void initPainter(QPainter *painter) const override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQRasterWindowCall28 cuteCall = reinterpret_cast<CuteQRasterWindowCall28>(taken[28]);
      cuteCall(this, painter, &cuteHandled);
      if (cuteHandled) return;
    }
    QPaintDevice::initPainter(painter);
  }

  //  QPainter *QPaintDevice::sharedPainter() const
  QPainter *sharedPainter() const override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQRasterWindowCall29 cuteCall = reinterpret_cast<CuteQRasterWindowCall29>(taken[29]);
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
      CuteQRasterWindowCall30 cuteCall = reinterpret_cast<CuteQRasterWindowCall30>(taken[30]);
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
      CuteQRasterWindowCall31 cuteCall = reinterpret_cast<CuteQRasterWindowCall31>(taken[31]);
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
      CuteQRasterWindowCall32 cuteCall = reinterpret_cast<CuteQRasterWindowCall32>(taken[32]);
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
      CuteQRasterWindowCall33 cuteCall = reinterpret_cast<CuteQRasterWindowCall33>(taken[33]);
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
      CuteQRasterWindowCall34 cuteCall = reinterpret_cast<CuteQRasterWindowCall34>(taken[34]);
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
      CuteQRasterWindowCall35 cuteCall = reinterpret_cast<CuteQRasterWindowCall35>(taken[35]);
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

  //  By hand on 2026-12-24 (the ledger's P288): the function reading and
  //  writing the properties of the list (cuteMetaProperty of
  //  cute_slot_object), handed over by ritual_cute_set_class_properties.
  bool (*cuteMetaProperty)(QObject *, const QMetaObject *,
                           QMetaObject::Call, int, void **) = nullptr;

  //  The list QML makes for one object that adds something to it, as a
  //  property of 'Page { property int extra }', stands in front of
  //  the list of its class, as for every class moc wrote.
  const QMetaObject *metaObject() const override {
    if (cuteClassMeta && !QObject::d_ptr->metaObject)
      return cuteClassMeta;
    return QRasterWindow::metaObject();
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
    //  By hand on 2026-12-24: the function of the properties, and each
    //  read and write of one handed to it.
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757466) {
      cuteMetaProperty = reinterpret_cast<bool (*)(
          QObject *, const QMetaObject *, QMetaObject::Call, int,
          void **)>(cuteArguments[0]);
      return 1;
    }
    if (cuteClassMeta && cuteMetaProperty
        && cuteMetaProperty(this, cuteClassMeta, cuteKind, cuteIndex,
                            cuteArguments))
      return -1;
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
    return QRasterWindow::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QRasterWindow::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK13QRasterWindow10metaObjectEv(
    const QRasterWindow *self) {
  return self->metaObject();
}

//  void *QRasterWindow::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN13QRasterWindow11qt_metacastEPKc(
    QRasterWindow *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QRasterWindow::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN13QRasterWindow11qt_metacallEN11QMetaObject4CallEiPPv(
    QRasterWindow *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QRasterWindow::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN13QRasterWindow2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QRasterWindow::tr(s, c, n));
}

//  QRasterWindow::QRasterWindow(QWindow *parent)
extern "C" Q_DECL_EXPORT
QRasterWindow *ritual_ZN13QRasterWindowC1EP7QWindow(QWindow *parent) {
  return new CuteQRasterWindow(parent);
}

//  By hand on 2026-12-24 (the ledger's P288): an object of a class of
//  Python made in memory QML reserved for it, for a class of Python that
//  is a type of QML. It is to QML what Qt's own 'QQmlPrivate::
//  QQmlElement' is: as it goes, QML lets go of it first, by the function
//  'end' a ritual of QtQml hands over, and its memory is given back
//  without its size, as QML keeps more behind it.
class CutePlacedQRasterWindow final : public CuteQRasterWindow {
public:
  typedef void (*CuteEnd)(QObject *);
  explicit CutePlacedQRasterWindow(CuteEnd end)
      : CuteQRasterWindow(static_cast<QWindow *>(nullptr)),
        cuteEnd(end) {}
  ~CutePlacedQRasterWindow() override { cuteEnd(this); }
  static void operator delete(void *memory) { ::operator delete(memory); }
  static void operator delete(void *, void *) {}

private:
  CuteEnd cuteEnd;
};

//  How many bytes such an object takes. Where its QQmlParserStatus
//  begins is written to 'status': -1, as it has none.
extern "C" Q_DECL_EXPORT
int ritual_cute_placed_size_QRasterWindow(int *status) {
  *status = -1;
  return static_cast<int>(sizeof(CutePlacedQRasterWindow));
}

//  Makes one at 'memory' and gives its address.
extern "C" Q_DECL_EXPORT
QRasterWindow *ritual_cute_place_QRasterWindow(
    void *memory,
    void *end) {
  return new (memory) CutePlacedQRasterWindow(
      reinterpret_cast<CutePlacedQRasterWindow::CuteEnd>(end));
}

//  QRasterWindow::~QRasterWindow()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QRasterWindowD1Ev(QRasterWindow *self) {
  delete self;
}

//  int QRasterWindow::metric(PaintDeviceMetric metric) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13QRasterWindow6metricEN12QPaintDevice17PaintDeviceMetricE(
    const QRasterWindow *self,
    QPaintDevice::PaintDeviceMetric metric) {
  return self->metric(metric);
}

//  QPaintDevice *QRasterWindow::redirected(QPoint *a0) const
extern "C" Q_DECL_EXPORT
QPaintDevice *ritual_ZNK13QRasterWindow10redirectedEP6QPoint(
    const QRasterWindow *self,
    QPoint *a0) {
  return self->redirected(a0);
}

//  void QRasterWindow::resizeEvent(QResizeEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QRasterWindow11resizeEventEP12QResizeEvent(
    QRasterWindow *self,
    QResizeEvent *event) {
  self->resizeEvent(event);
}

//  a Python function taken by a CuteQRasterWindow, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QRasterWindow(
    QRasterWindow *self,
    const char *key,
    void *call) {
  return static_cast<CuteQRasterWindow *>(self)->take(key, call);
}

//  the method list moc wrote for QRasterWindow, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QRasterWindow() {
  return &QRasterWindow::staticMetaObject;
}

//  int QRasterWindow::metric(PaintDeviceMetric metric) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK13QRasterWindow6metricEN12QPaintDevice17PaintDeviceMetricE(
    const QRasterWindow *self,
    QPaintDevice::PaintDeviceMetric metric) {
  return static_cast<const OwnQRasterWindow *>(self)->OwnQRasterWindow::metric(
      metric);
}

//  QPaintDevice *QRasterWindow::redirected(QPoint *a0) const
extern "C" Q_DECL_EXPORT
QPaintDevice *ritual_own_ZNK13QRasterWindow10redirectedEP6QPoint(
    const QRasterWindow *self,
    QPoint *a0) {
  return static_cast<const OwnQRasterWindow *>(self)->OwnQRasterWindow::redirected(
      a0);
}

//  void QRasterWindow::resizeEvent(QResizeEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QRasterWindow11resizeEventEP12QResizeEvent(
    QRasterWindow *self,
    QResizeEvent *event) {
  static_cast<OwnQRasterWindow *>(self)->OwnQRasterWindow::resizeEvent(
      event);
}
