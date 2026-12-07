//  Written by dev_tooling.RitualGenerator from the records of
//  QtWebView/qwebview.h, Qt 6.12.0. Changes made here are lost, save
//  ritual_cute_web_view_run_java_script, written by hand on 2026-12-06 and
//  kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtGui/qtguiglobal.h>
#include <QtWebView/qwebview.h>
#include <QtCore/qstring.h>
#include <QtCore/qurl.h>
#include <QtWebView/qwebviewloadinginfo.h>
#include <QtGui/qsurfaceformat.h>
#include <QtCore/qsize.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qvariant.h>
#include <cstring>
#include <memory>

//  Only a class built on QWebView may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQWebView : QWebView {
  using QWebView::event;
};

//  A QWebView that Python can take functions over in. Every QWebView
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQWebViewCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
typedef int (*CuteQWebViewCall1)(const void *, int *);
typedef const QSurfaceFormat * (*CuteQWebViewCall2)(const void *, int *);
typedef const QSize * (*CuteQWebViewCall3)(const void *, int *);
typedef void * (*CuteQWebViewCall4)(const void *, int *);
typedef void * (*CuteQWebViewCall5)(const void *, int *);
typedef void (*CuteQWebViewCall6)(const void *, QExposeEvent *, int *);
typedef void (*CuteQWebViewCall7)(const void *, QResizeEvent *, int *);
typedef void (*CuteQWebViewCall8)(const void *, QPaintEvent *, int *);
typedef void (*CuteQWebViewCall9)(const void *, QMoveEvent *, int *);
typedef void (*CuteQWebViewCall10)(const void *, QFocusEvent *, int *);
typedef void (*CuteQWebViewCall11)(const void *, QFocusEvent *, int *);
typedef void (*CuteQWebViewCall12)(const void *, QShowEvent *, int *);
typedef void (*CuteQWebViewCall13)(const void *, QHideEvent *, int *);
typedef void (*CuteQWebViewCall14)(const void *, QCloseEvent *, int *);
typedef void (*CuteQWebViewCall15)(const void *, QKeyEvent *, int *);
typedef void (*CuteQWebViewCall16)(const void *, QKeyEvent *, int *);
typedef void (*CuteQWebViewCall17)(const void *, QMouseEvent *, int *);
typedef void (*CuteQWebViewCall18)(const void *, QMouseEvent *, int *);
typedef void (*CuteQWebViewCall19)(const void *, QMouseEvent *, int *);
typedef void (*CuteQWebViewCall20)(const void *, QMouseEvent *, int *);
#if QT_CONFIG(wheelevent)
typedef void (*CuteQWebViewCall21)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(wheelevent)
typedef void (*CuteQWebViewCall22)(const void *, QTouchEvent *, int *);
#if QT_CONFIG(tabletevent)
typedef void (*CuteQWebViewCall23)(const void *, QTabletEvent *, int *);
#endif  // QT_CONFIG(tabletevent)
typedef bool (*CuteQWebViewCall24)(const void *, const QByteArray *, void *, qintptr *, int *);
typedef void * (*CuteQWebViewCall25)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQWebViewCall26)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWebViewCall27)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWebViewCall28)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWebViewCall29)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWebViewCall30)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWebViewCall31)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQWebView : public QWebView {
public:
  using QWebView::QWebView;
  void *taken[32] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZNK8QSurface11surfaceTypeEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSurface6formatEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSurface4sizeEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWindow14accessibleRootEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWindow11focusObjectEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow11exposeEventEP12QExposeEvent")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow11resizeEventEP12QResizeEvent")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow10paintEventEP11QPaintEvent")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow9moveEventEP10QMoveEvent")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow12focusInEventEP11QFocusEvent")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow13focusOutEventEP11QFocusEvent")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow9showEventEP10QShowEvent")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow9hideEventEP10QHideEvent")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow10closeEventEP11QCloseEvent")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow13keyPressEventEP9QKeyEvent")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow15keyReleaseEventEP9QKeyEvent")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow15mousePressEventEP11QMouseEvent")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow17mouseReleaseEventEP11QMouseEvent")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow21mouseDoubleClickEventEP11QMouseEvent")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow14mouseMoveEventEP11QMouseEvent")) {
      taken[20] = call;
      return true;
    }
#if QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWindow10wheelEventEP11QWheelEvent")) {
      taken[21] = call;
      return true;
    }
#endif  // QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWindow10touchEventEP11QTouchEvent")) {
      taken[22] = call;
      return true;
    }
#if QT_CONFIG(tabletevent)
    if (!std::strcmp(key, "_ZN7QWindow11tabletEventEP12QTabletEvent")) {
      taken[23] = call;
      return true;
    }
#endif  // QT_CONFIG(tabletevent)
    if (!std::strcmp(key, "_ZN7QWindow11nativeEventERK10QByteArrayPvPx")) {
      taken[24] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSurface13surfaceHandleEv")) {
      taken[25] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[26] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[27] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[28] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[29] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[30] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[31] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QWebView::event(QEvent *a0)
  bool event(QEvent *a0) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQWebViewCall0 cuteCall = reinterpret_cast<CuteQWebViewCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWebView::event(a0);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  SurfaceType QWindow::surfaceType() const
  QSurface::SurfaceType surfaceType() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQWebViewCall1 cuteCall = reinterpret_cast<CuteQWebViewCall1>(taken[1]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QSurface::SurfaceType>(cuteGiven);
    }
    return QWindow::surfaceType();
  }

  //  QSurfaceFormat QWindow::format() const
  QSurfaceFormat format() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQWebViewCall2 cuteCall = reinterpret_cast<CuteQWebViewCall2>(taken[2]);
      const QSurfaceFormat * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWindow::format();
  }

  //  QSize QWindow::size() const
  QSize size() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQWebViewCall3 cuteCall = reinterpret_cast<CuteQWebViewCall3>(taken[3]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWindow::size();
  }

  //  QAccessibleInterface *QWindow::accessibleRoot() const
  QAccessibleInterface *accessibleRoot() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQWebViewCall4 cuteCall = reinterpret_cast<CuteQWebViewCall4>(taken[4]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QWindow::accessibleRoot();
  }

  //  QObject *QWindow::focusObject() const
  QObject *focusObject() const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQWebViewCall5 cuteCall = reinterpret_cast<CuteQWebViewCall5>(taken[5]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QObject *>(cuteGiven);
    }
    return QWindow::focusObject();
  }

  //  void QWindow::exposeEvent(QExposeEvent *a0)
  void exposeEvent(QExposeEvent *a0) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQWebViewCall6 cuteCall = reinterpret_cast<CuteQWebViewCall6>(taken[6]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::exposeEvent(a0);
  }

  //  void QWindow::resizeEvent(QResizeEvent *a0)
  void resizeEvent(QResizeEvent *a0) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQWebViewCall7 cuteCall = reinterpret_cast<CuteQWebViewCall7>(taken[7]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::resizeEvent(a0);
  }

  //  void QWindow::paintEvent(QPaintEvent *a0)
  void paintEvent(QPaintEvent *a0) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQWebViewCall8 cuteCall = reinterpret_cast<CuteQWebViewCall8>(taken[8]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::paintEvent(a0);
  }

  //  void QWindow::moveEvent(QMoveEvent *a0)
  void moveEvent(QMoveEvent *a0) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQWebViewCall9 cuteCall = reinterpret_cast<CuteQWebViewCall9>(taken[9]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::moveEvent(a0);
  }

  //  void QWindow::focusInEvent(QFocusEvent *a0)
  void focusInEvent(QFocusEvent *a0) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQWebViewCall10 cuteCall = reinterpret_cast<CuteQWebViewCall10>(taken[10]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::focusInEvent(a0);
  }

  //  void QWindow::focusOutEvent(QFocusEvent *a0)
  void focusOutEvent(QFocusEvent *a0) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQWebViewCall11 cuteCall = reinterpret_cast<CuteQWebViewCall11>(taken[11]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::focusOutEvent(a0);
  }

  //  void QWindow::showEvent(QShowEvent *a0)
  void showEvent(QShowEvent *a0) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQWebViewCall12 cuteCall = reinterpret_cast<CuteQWebViewCall12>(taken[12]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::showEvent(a0);
  }

  //  void QWindow::hideEvent(QHideEvent *a0)
  void hideEvent(QHideEvent *a0) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQWebViewCall13 cuteCall = reinterpret_cast<CuteQWebViewCall13>(taken[13]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::hideEvent(a0);
  }

  //  void QWindow::closeEvent(QCloseEvent *a0)
  void closeEvent(QCloseEvent *a0) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQWebViewCall14 cuteCall = reinterpret_cast<CuteQWebViewCall14>(taken[14]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::closeEvent(a0);
  }

  //  void QWindow::keyPressEvent(QKeyEvent *a0)
  void keyPressEvent(QKeyEvent *a0) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQWebViewCall15 cuteCall = reinterpret_cast<CuteQWebViewCall15>(taken[15]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::keyPressEvent(a0);
  }

  //  void QWindow::keyReleaseEvent(QKeyEvent *a0)
  void keyReleaseEvent(QKeyEvent *a0) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQWebViewCall16 cuteCall = reinterpret_cast<CuteQWebViewCall16>(taken[16]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::keyReleaseEvent(a0);
  }

  //  void QWindow::mousePressEvent(QMouseEvent *a0)
  void mousePressEvent(QMouseEvent *a0) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQWebViewCall17 cuteCall = reinterpret_cast<CuteQWebViewCall17>(taken[17]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::mousePressEvent(a0);
  }

  //  void QWindow::mouseReleaseEvent(QMouseEvent *a0)
  void mouseReleaseEvent(QMouseEvent *a0) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQWebViewCall18 cuteCall = reinterpret_cast<CuteQWebViewCall18>(taken[18]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::mouseReleaseEvent(a0);
  }

  //  void QWindow::mouseDoubleClickEvent(QMouseEvent *a0)
  void mouseDoubleClickEvent(QMouseEvent *a0) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQWebViewCall19 cuteCall = reinterpret_cast<CuteQWebViewCall19>(taken[19]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::mouseDoubleClickEvent(a0);
  }

  //  void QWindow::mouseMoveEvent(QMouseEvent *a0)
  void mouseMoveEvent(QMouseEvent *a0) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQWebViewCall20 cuteCall = reinterpret_cast<CuteQWebViewCall20>(taken[20]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::mouseMoveEvent(a0);
  }

#if QT_CONFIG(wheelevent)
  //  void QWindow::wheelEvent(QWheelEvent *a0)
  void wheelEvent(QWheelEvent *a0) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQWebViewCall21 cuteCall = reinterpret_cast<CuteQWebViewCall21>(taken[21]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::wheelEvent(a0);
  }
#endif  // QT_CONFIG(wheelevent)

  //  void QWindow::touchEvent(QTouchEvent *a0)
  void touchEvent(QTouchEvent *a0) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQWebViewCall22 cuteCall = reinterpret_cast<CuteQWebViewCall22>(taken[22]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::touchEvent(a0);
  }

#if QT_CONFIG(tabletevent)
  //  void QWindow::tabletEvent(QTabletEvent *a0)
  void tabletEvent(QTabletEvent *a0) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQWebViewCall23 cuteCall = reinterpret_cast<CuteQWebViewCall23>(taken[23]);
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
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQWebViewCall24 cuteCall = reinterpret_cast<CuteQWebViewCall24>(taken[24]);
      bool cuteGiven = cuteCall(this, &eventType, message, result, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWindow::nativeEvent(eventType, message, result);
  }

  //  QPlatformSurface *QWindow::surfaceHandle() const
  QPlatformSurface *surfaceHandle() const override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQWebViewCall25 cuteCall = reinterpret_cast<CuteQWebViewCall25>(taken[25]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPlatformSurface *>(cuteGiven);
    }
    return QWindow::surfaceHandle();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQWebViewCall26 cuteCall = reinterpret_cast<CuteQWebViewCall26>(taken[26]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQWebViewCall27 cuteCall = reinterpret_cast<CuteQWebViewCall27>(taken[27]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQWebViewCall28 cuteCall = reinterpret_cast<CuteQWebViewCall28>(taken[28]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQWebViewCall29 cuteCall = reinterpret_cast<CuteQWebViewCall29>(taken[29]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQWebViewCall30 cuteCall = reinterpret_cast<CuteQWebViewCall30>(taken[30]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQWebViewCall31 cuteCall = reinterpret_cast<CuteQWebViewCall31>(taken[31]);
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
    return cuteClassMeta ? cuteClassMeta : QWebView::metaObject();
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
    return QWebView::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QWebView::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK8QWebView10metaObjectEv(const QWebView *self) {
  return self->metaObject();
}

//  void *QWebView::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN8QWebView11qt_metacastEPKc(QWebView *self, const char *a0) {
  return self->qt_metacast(a0);
}

//  int QWebView::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN8QWebView11qt_metacallEN11QMetaObject4CallEiPPv(
    QWebView *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QWebView::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN8QWebView2trEPKcS1_i(const char *s, const char *c, int n) {
  return new QString(QWebView::tr(s, c, n));
}

//  QWebView::QWebView(QScreen *screen)
extern "C" Q_DECL_EXPORT
QWebView *ritual_ZN8QWebViewC1EP7QScreen(QScreen *screen) {
  return new CuteQWebView(screen);
}

//  QWebView::QWebView(QWindow *parent)
extern "C" Q_DECL_EXPORT
QWebView *ritual_ZN8QWebViewC1EP7QWindow(QWindow *parent) {
  return new CuteQWebView(parent);
}

//  QWebView::~QWebView()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QWebViewD1Ev(QWebView *self) {
  delete self;
}

//  QString QWebView::httpUserAgentString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK8QWebView19httpUserAgentStringEv(const QWebView *self) {
  return new QString(self->httpUserAgentString());
}

//  QUrl QWebView::url() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK8QWebView3urlEv(const QWebView *self) {
  return new QUrl(self->url());
}

//  bool QWebView::canGoBack() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QWebView9canGoBackEv(const QWebView *self) {
  return self->canGoBack();
}

//  bool QWebView::canGoForward() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QWebView12canGoForwardEv(const QWebView *self) {
  return self->canGoForward();
}

//  QString QWebView::title() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK8QWebView5titleEv(const QWebView *self) {
  return new QString(self->title());
}

//  int QWebView::loadProgress() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK8QWebView12loadProgressEv(const QWebView *self) {
  return self->loadProgress();
}

//  bool QWebView::isLoading() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QWebView9isLoadingEv(const QWebView *self) {
  return self->isLoading();
}

//  QWebViewSettings *QWebView::settings() const
extern "C" Q_DECL_EXPORT
QWebViewSettings *ritual_ZNK8QWebView8settingsEv(const QWebView *self) {
  return self->settings();
}

//  void QWebView::runJavaScript(const QString &script, const
//      std::function<void (const QVariant &)> &resultCallback)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QWebView13runJavaScriptERK7QStringRKSt8functionIFvRK8QVariantEE(
    QWebView *self,
    const QString *script,
    const std::function<void (const QVariant &)> *resultCallback) {
  self->runJavaScript(*script, *resultCallback);
}

//  Written by hand on 2026-12-06, for QWebView.runJavaScript: Qt's function
//  with a functor of C++ around two functions of C that Python hands over,
//  or with no function, as Qt's default, where 'call' is none. Qt calls the
//  functor with the result of the script once it has run; it calls 'call'
//  with 'key' and the address of the result, which Python copies for its
//  function and leaves; while Python keeps an exception, it calls no
//  function and makes no copy. Qt keeps the functor until then, and Python
//  its function as long: 'drop' is called with 'key' when the last copy of
//  the functor goes; the shared pointer counts the copies, as C++ copies the
//  functor on its way in.
extern "C" Q_DECL_EXPORT
void ritual_cute_web_view_run_java_script(
    QWebView *self,
    const QString *script,
    void (*call)(void *, const QVariant *),
    void (*drop)(void *),
    void *key) {
  if (!call) {
    self->runJavaScript(*script);
    return;
  }
  std::shared_ptr<void> held(key, drop);
  self->runJavaScript(*script, [call, held](const QVariant &result) {
    call(held.get(), &result);
  });
}

//  void QWebView::setHttpUserAgentString(const QString &httpUserAgent)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QWebView22setHttpUserAgentStringERK7QString(
    QWebView *self,
    const QString *httpUserAgent) {
  self->setHttpUserAgentString(*httpUserAgent);
}

//  void QWebView::setUrl(const QUrl &url)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QWebView6setUrlERK4QUrl(QWebView *self, const QUrl *url) {
  self->setUrl(*url);
}

//  void QWebView::goBack()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QWebView6goBackEv(QWebView *self) {
  self->goBack();
}

//  void QWebView::goForward()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QWebView9goForwardEv(QWebView *self) {
  self->goForward();
}

//  void QWebView::reload()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QWebView6reloadEv(QWebView *self) {
  self->reload();
}

//  void QWebView::stop()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QWebView4stopEv(QWebView *self) {
  self->stop();
}

//  void QWebView::loadHtml(const QString &html, const QUrl &baseUrl)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QWebView8loadHtmlERK7QStringRK4QUrl(
    QWebView *self,
    const QString *html,
    const QUrl *baseUrl) {
  self->loadHtml(*html, *baseUrl);
}

//  void QWebView::setCookie(const QString &domain, const QString &name,
//      const QString &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QWebView9setCookieERK7QStringS2_S2_(
    QWebView *self,
    const QString *domain,
    const QString *name,
    const QString *value) {
  self->setCookie(*domain, *name, *value);
}

//  void QWebView::deleteCookie(const QString &domain, const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QWebView12deleteCookieERK7QStringS2_(
    QWebView *self,
    const QString *domain,
    const QString *name) {
  self->deleteCookie(*domain, *name);
}

//  void QWebView::deleteAllCookies()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QWebView16deleteAllCookiesEv(QWebView *self) {
  self->deleteAllCookies();
}

//  void QWebView::titleChanged(const QString &title)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QWebView12titleChangedERK7QString(
    QWebView *self,
    const QString *title) {
  self->titleChanged(*title);
}

//  void QWebView::urlChanged(const QUrl &url)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QWebView10urlChangedERK4QUrl(
    QWebView *self,
    const QUrl *url) {
  self->urlChanged(*url);
}

//  void QWebView::loadingChanged(const QWebViewLoadingInfo &loadingInfo)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QWebView14loadingChangedERK19QWebViewLoadingInfo(
    QWebView *self,
    const QWebViewLoadingInfo *loadingInfo) {
  self->loadingChanged(*loadingInfo);
}

//  void QWebView::loadProgressChanged(int loadProgress)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QWebView19loadProgressChangedEi(
    QWebView *self,
    int loadProgress) {
  self->loadProgressChanged(loadProgress);
}

//  void QWebView::httpUserAgentStringChanged(const QString &userAgent)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QWebView26httpUserAgentStringChangedERK7QString(
    QWebView *self,
    const QString *userAgent) {
  self->httpUserAgentStringChanged(*userAgent);
}

//  void QWebView::cookieAdded(const QString &domain, const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QWebView11cookieAddedERK7QStringS2_(
    QWebView *self,
    const QString *domain,
    const QString *name) {
  self->cookieAdded(*domain, *name);
}

//  void QWebView::cookieRemoved(const QString &domain, const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QWebView13cookieRemovedERK7QStringS2_(
    QWebView *self,
    const QString *domain,
    const QString *name) {
  self->cookieRemoved(*domain, *name);
}

//  bool QWebView::event(QEvent *a0)
extern "C" Q_DECL_EXPORT
bool ritual_ZN8QWebView5eventEP6QEvent(QWebView *self, QEvent *a0) {
  return self->event(a0);
}

//  QWebView::QWebView(QWebViewFactory::Hint a0)
extern "C" Q_DECL_EXPORT
QWebView *ritual_ZN8QWebViewC1EN15QWebViewFactory4HintE(
    QWebViewFactory::Hint a0) {
  return new CuteQWebView(a0);
}

//  a Python function taken by a CuteQWebView, for the function named by the
//      key
extern "C" Q_DECL_EXPORT
bool ritual_take_QWebView(QWebView *self, const char *key, void *call) {
  return static_cast<CuteQWebView *>(self)->take(key, call);
}

//  the method list moc wrote for QWebView, for the extra method lists of the
//      classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QWebView() {
  return &QWebView::staticMetaObject;
}

//  bool QWebView::event(QEvent *a0)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN8QWebView5eventEP6QEvent(QWebView *self, QEvent *a0) {
  return static_cast<OwnQWebView *>(self)->OwnQWebView::event(a0);
}
