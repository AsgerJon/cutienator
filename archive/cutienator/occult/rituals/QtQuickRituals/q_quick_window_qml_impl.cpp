//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickwindowmodule_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickwindowmodule_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtGui/qsurfaceformat.h>
#include <QtCore/qsize.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on QQuickWindowQmlImpl may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQQuickWindowQmlImpl : QQuickWindowQmlImpl {
  using QQuickWindowQmlImpl::classBegin;
  using QQuickWindowQmlImpl::componentComplete;
  using QQuickWindowQmlImpl::event;
};

//  A QQuickWindowQmlImpl that Python can take functions over in. Every QQuickWindowQmlImpl
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQuickWindowQmlImplCall0)(const void *, int *);
typedef void (*CuteQQuickWindowQmlImplCall1)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickWindowQmlImplCall2)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
typedef void * (*CuteQQuickWindowQmlImplCall3)(const void *, int *);
#if QT_CONFIG(accessibility)
typedef void * (*CuteQQuickWindowQmlImplCall4)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
typedef void (*CuteQQuickWindowQmlImplCall5)(const void *, QExposeEvent *, int *);
typedef void (*CuteQQuickWindowQmlImplCall6)(const void *, QResizeEvent *, int *);
typedef void (*CuteQQuickWindowQmlImplCall7)(const void *, QShowEvent *, int *);
typedef void (*CuteQQuickWindowQmlImplCall8)(const void *, QHideEvent *, int *);
typedef void (*CuteQQuickWindowQmlImplCall9)(const void *, QCloseEvent *, int *);
typedef void (*CuteQQuickWindowQmlImplCall10)(const void *, QFocusEvent *, int *);
typedef void (*CuteQQuickWindowQmlImplCall11)(const void *, QFocusEvent *, int *);
typedef void (*CuteQQuickWindowQmlImplCall12)(const void *, QKeyEvent *, int *);
typedef void (*CuteQQuickWindowQmlImplCall13)(const void *, QKeyEvent *, int *);
typedef void (*CuteQQuickWindowQmlImplCall14)(const void *, QMouseEvent *, int *);
typedef void (*CuteQQuickWindowQmlImplCall15)(const void *, QMouseEvent *, int *);
typedef void (*CuteQQuickWindowQmlImplCall16)(const void *, QMouseEvent *, int *);
typedef void (*CuteQQuickWindowQmlImplCall17)(const void *, QMouseEvent *, int *);
#if QT_CONFIG(wheelevent)
typedef void (*CuteQQuickWindowQmlImplCall18)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(wheelevent)
#if QT_CONFIG(tabletevent)
typedef void (*CuteQQuickWindowQmlImplCall19)(const void *, QTabletEvent *, int *);
#endif  // QT_CONFIG(tabletevent)
typedef int (*CuteQQuickWindowQmlImplCall20)(const void *, int *);
typedef const QSurfaceFormat * (*CuteQQuickWindowQmlImplCall21)(const void *, int *);
typedef const QSize * (*CuteQQuickWindowQmlImplCall22)(const void *, int *);
typedef void (*CuteQQuickWindowQmlImplCall23)(const void *, QPaintEvent *, int *);
typedef void (*CuteQQuickWindowQmlImplCall24)(const void *, QMoveEvent *, int *);
typedef void (*CuteQQuickWindowQmlImplCall25)(const void *, QTouchEvent *, int *);
typedef bool (*CuteQQuickWindowQmlImplCall26)(const void *, const QByteArray *, void *, qintptr *, int *);
typedef void * (*CuteQQuickWindowQmlImplCall27)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickWindowQmlImplCall28)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickWindowQmlImplCall29)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickWindowQmlImplCall30)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickWindowQmlImplCall31)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickWindowQmlImplCall32)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickWindowQmlImplCall33)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQuickWindowQmlImpl : public QQuickWindowQmlImpl {
public:
  using QQuickWindowQmlImpl::QQuickWindowQmlImpl;
  void *taken[34] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN16QQmlParserStatus10classBeginEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus17componentCompleteEv")) {
      taken[1] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZNK7QWindow11focusObjectEv")) {
      taken[3] = call;
      return true;
    }
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK7QWindow14accessibleRootEv")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN7QWindow11exposeEventEP12QExposeEvent")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow11resizeEventEP12QResizeEvent")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow9showEventEP10QShowEvent")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow9hideEventEP10QHideEvent")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow10closeEventEP11QCloseEvent")) {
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
    if (!std::strcmp(key, "_ZN7QWindow13keyPressEventEP9QKeyEvent")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow15keyReleaseEventEP9QKeyEvent")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow15mousePressEventEP11QMouseEvent")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow17mouseReleaseEventEP11QMouseEvent")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow21mouseDoubleClickEventEP11QMouseEvent")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow14mouseMoveEventEP11QMouseEvent")) {
      taken[17] = call;
      return true;
    }
#if QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWindow10wheelEventEP11QWheelEvent")) {
      taken[18] = call;
      return true;
    }
#endif  // QT_CONFIG(wheelevent)
#if QT_CONFIG(tabletevent)
    if (!std::strcmp(key, "_ZN7QWindow11tabletEventEP12QTabletEvent")) {
      taken[19] = call;
      return true;
    }
#endif  // QT_CONFIG(tabletevent)
    if (!std::strcmp(key, "_ZNK8QSurface11surfaceTypeEv")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSurface6formatEv")) {
      taken[21] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSurface4sizeEv")) {
      taken[22] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow10paintEventEP11QPaintEvent")) {
      taken[23] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow9moveEventEP10QMoveEvent")) {
      taken[24] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow10touchEventEP11QTouchEvent")) {
      taken[25] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow11nativeEventERK10QByteArrayPvPx")) {
      taken[26] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSurface13surfaceHandleEv")) {
      taken[27] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[28] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[29] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[30] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[31] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[32] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[33] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  void QQuickWindowQmlImpl::classBegin()
  void classBegin() override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQQuickWindowQmlImplCall0 cuteCall = reinterpret_cast<CuteQQuickWindowQmlImplCall0>(taken[0]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickWindowQmlImpl::classBegin();
  }

  //  void QQuickWindowQmlImpl::componentComplete()
  void componentComplete() override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQQuickWindowQmlImplCall1 cuteCall = reinterpret_cast<CuteQQuickWindowQmlImplCall1>(taken[1]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickWindowQmlImpl::componentComplete();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QQuickWindowQmlImpl::event(QEvent *a0)
  bool event(QEvent *a0) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQQuickWindowQmlImplCall2 cuteCall = reinterpret_cast<CuteQQuickWindowQmlImplCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickWindowQmlImpl::event(a0);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  QObject *QQuickWindow::focusObject() const
  QObject *focusObject() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQQuickWindowQmlImplCall3 cuteCall = reinterpret_cast<CuteQQuickWindowQmlImplCall3>(taken[3]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QObject *>(cuteGiven);
    }
    return QQuickWindow::focusObject();
  }

#if QT_CONFIG(accessibility)
  //  QAccessibleInterface *QQuickWindow::accessibleRoot() const
  QAccessibleInterface *accessibleRoot() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQQuickWindowQmlImplCall4 cuteCall = reinterpret_cast<CuteQQuickWindowQmlImplCall4>(taken[4]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QQuickWindow::accessibleRoot();
  }
#endif  // QT_CONFIG(accessibility)

  //  void QQuickWindow::exposeEvent(QExposeEvent *a0)
  void exposeEvent(QExposeEvent *a0) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQQuickWindowQmlImplCall5 cuteCall = reinterpret_cast<CuteQQuickWindowQmlImplCall5>(taken[5]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickWindow::exposeEvent(a0);
  }

  //  void QQuickWindow::resizeEvent(QResizeEvent *a0)
  void resizeEvent(QResizeEvent *a0) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQQuickWindowQmlImplCall6 cuteCall = reinterpret_cast<CuteQQuickWindowQmlImplCall6>(taken[6]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickWindow::resizeEvent(a0);
  }

  //  void QQuickWindow::showEvent(QShowEvent *a0)
  void showEvent(QShowEvent *a0) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQQuickWindowQmlImplCall7 cuteCall = reinterpret_cast<CuteQQuickWindowQmlImplCall7>(taken[7]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickWindow::showEvent(a0);
  }

  //  void QQuickWindow::hideEvent(QHideEvent *a0)
  void hideEvent(QHideEvent *a0) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQQuickWindowQmlImplCall8 cuteCall = reinterpret_cast<CuteQQuickWindowQmlImplCall8>(taken[8]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickWindow::hideEvent(a0);
  }

  //  void QQuickWindow::closeEvent(QCloseEvent *a0)
  void closeEvent(QCloseEvent *a0) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQQuickWindowQmlImplCall9 cuteCall = reinterpret_cast<CuteQQuickWindowQmlImplCall9>(taken[9]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickWindow::closeEvent(a0);
  }

  //  void QQuickWindow::focusInEvent(QFocusEvent *a0)
  void focusInEvent(QFocusEvent *a0) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQQuickWindowQmlImplCall10 cuteCall = reinterpret_cast<CuteQQuickWindowQmlImplCall10>(taken[10]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickWindow::focusInEvent(a0);
  }

  //  void QQuickWindow::focusOutEvent(QFocusEvent *a0)
  void focusOutEvent(QFocusEvent *a0) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQQuickWindowQmlImplCall11 cuteCall = reinterpret_cast<CuteQQuickWindowQmlImplCall11>(taken[11]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickWindow::focusOutEvent(a0);
  }

  //  void QQuickWindow::keyPressEvent(QKeyEvent *a0)
  void keyPressEvent(QKeyEvent *a0) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQQuickWindowQmlImplCall12 cuteCall = reinterpret_cast<CuteQQuickWindowQmlImplCall12>(taken[12]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickWindow::keyPressEvent(a0);
  }

  //  void QQuickWindow::keyReleaseEvent(QKeyEvent *a0)
  void keyReleaseEvent(QKeyEvent *a0) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQQuickWindowQmlImplCall13 cuteCall = reinterpret_cast<CuteQQuickWindowQmlImplCall13>(taken[13]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickWindow::keyReleaseEvent(a0);
  }

  //  void QQuickWindow::mousePressEvent(QMouseEvent *a0)
  void mousePressEvent(QMouseEvent *a0) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQQuickWindowQmlImplCall14 cuteCall = reinterpret_cast<CuteQQuickWindowQmlImplCall14>(taken[14]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickWindow::mousePressEvent(a0);
  }

  //  void QQuickWindow::mouseReleaseEvent(QMouseEvent *a0)
  void mouseReleaseEvent(QMouseEvent *a0) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQQuickWindowQmlImplCall15 cuteCall = reinterpret_cast<CuteQQuickWindowQmlImplCall15>(taken[15]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickWindow::mouseReleaseEvent(a0);
  }

  //  void QQuickWindow::mouseDoubleClickEvent(QMouseEvent *a0)
  void mouseDoubleClickEvent(QMouseEvent *a0) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQQuickWindowQmlImplCall16 cuteCall = reinterpret_cast<CuteQQuickWindowQmlImplCall16>(taken[16]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickWindow::mouseDoubleClickEvent(a0);
  }

  //  void QQuickWindow::mouseMoveEvent(QMouseEvent *a0)
  void mouseMoveEvent(QMouseEvent *a0) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQQuickWindowQmlImplCall17 cuteCall = reinterpret_cast<CuteQQuickWindowQmlImplCall17>(taken[17]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickWindow::mouseMoveEvent(a0);
  }

#if QT_CONFIG(wheelevent)
  //  void QQuickWindow::wheelEvent(QWheelEvent *a0)
  void wheelEvent(QWheelEvent *a0) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQQuickWindowQmlImplCall18 cuteCall = reinterpret_cast<CuteQQuickWindowQmlImplCall18>(taken[18]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickWindow::wheelEvent(a0);
  }
#endif  // QT_CONFIG(wheelevent)

#if QT_CONFIG(tabletevent)
  //  void QQuickWindow::tabletEvent(QTabletEvent *a0)
  void tabletEvent(QTabletEvent *a0) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQQuickWindowQmlImplCall19 cuteCall = reinterpret_cast<CuteQQuickWindowQmlImplCall19>(taken[19]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickWindow::tabletEvent(a0);
  }
#endif  // QT_CONFIG(tabletevent)

  //  SurfaceType QWindow::surfaceType() const
  QSurface::SurfaceType surfaceType() const override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQQuickWindowQmlImplCall20 cuteCall = reinterpret_cast<CuteQQuickWindowQmlImplCall20>(taken[20]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QSurface::SurfaceType>(cuteGiven);
    }
    return QWindow::surfaceType();
  }

  //  QSurfaceFormat QWindow::format() const
  QSurfaceFormat format() const override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQQuickWindowQmlImplCall21 cuteCall = reinterpret_cast<CuteQQuickWindowQmlImplCall21>(taken[21]);
      const QSurfaceFormat * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWindow::format();
  }

  //  QSize QWindow::size() const
  QSize size() const override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQQuickWindowQmlImplCall22 cuteCall = reinterpret_cast<CuteQQuickWindowQmlImplCall22>(taken[22]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWindow::size();
  }

  //  void QWindow::paintEvent(QPaintEvent *a0)
  void paintEvent(QPaintEvent *a0) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQQuickWindowQmlImplCall23 cuteCall = reinterpret_cast<CuteQQuickWindowQmlImplCall23>(taken[23]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::paintEvent(a0);
  }

  //  void QWindow::moveEvent(QMoveEvent *a0)
  void moveEvent(QMoveEvent *a0) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQQuickWindowQmlImplCall24 cuteCall = reinterpret_cast<CuteQQuickWindowQmlImplCall24>(taken[24]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::moveEvent(a0);
  }

  //  void QWindow::touchEvent(QTouchEvent *a0)
  void touchEvent(QTouchEvent *a0) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQQuickWindowQmlImplCall25 cuteCall = reinterpret_cast<CuteQQuickWindowQmlImplCall25>(taken[25]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::touchEvent(a0);
  }

  //  bool QWindow::nativeEvent(const QByteArray &eventType, void *message,
  //      qintptr *result)
  bool nativeEvent(
      const QByteArray &eventType,
      void *message,
      qintptr *result) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQQuickWindowQmlImplCall26 cuteCall = reinterpret_cast<CuteQQuickWindowQmlImplCall26>(taken[26]);
      bool cuteGiven = cuteCall(this, &eventType, message, result, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWindow::nativeEvent(eventType, message, result);
  }

  //  QPlatformSurface *QWindow::surfaceHandle() const
  QPlatformSurface *surfaceHandle() const override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQQuickWindowQmlImplCall27 cuteCall = reinterpret_cast<CuteQQuickWindowQmlImplCall27>(taken[27]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPlatformSurface *>(cuteGiven);
    }
    return QWindow::surfaceHandle();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQQuickWindowQmlImplCall28 cuteCall = reinterpret_cast<CuteQQuickWindowQmlImplCall28>(taken[28]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQQuickWindowQmlImplCall29 cuteCall = reinterpret_cast<CuteQQuickWindowQmlImplCall29>(taken[29]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQQuickWindowQmlImplCall30 cuteCall = reinterpret_cast<CuteQQuickWindowQmlImplCall30>(taken[30]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQQuickWindowQmlImplCall31 cuteCall = reinterpret_cast<CuteQQuickWindowQmlImplCall31>(taken[31]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQQuickWindowQmlImplCall32 cuteCall = reinterpret_cast<CuteQQuickWindowQmlImplCall32>(taken[32]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQQuickWindowQmlImplCall33 cuteCall = reinterpret_cast<CuteQQuickWindowQmlImplCall33>(taken[33]);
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
    return cuteClassMeta ? cuteClassMeta : QQuickWindowQmlImpl::metaObject();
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
    return QQuickWindowQmlImpl::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQuickWindowQmlImpl::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK19QQuickWindowQmlImpl10metaObjectEv(
    const QQuickWindowQmlImpl *self) {
  return self->metaObject();
}

//  void *QQuickWindowQmlImpl::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN19QQuickWindowQmlImpl11qt_metacastEPKc(
    QQuickWindowQmlImpl *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickWindowQmlImpl::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN19QQuickWindowQmlImpl11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickWindowQmlImpl *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickWindowQmlImpl::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN19QQuickWindowQmlImpl2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickWindowQmlImpl::tr(s, c, n));
}

//  void QQuickWindowQmlImpl::qt_qmlMarker_attached()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWindowQmlImpl21qt_qmlMarker_attachedEv(
    QQuickWindowQmlImpl *self) {
  self->qt_qmlMarker_attached();
}

//  QQuickWindowQmlImpl::QQuickWindowQmlImpl(QWindow *parent)
extern "C" Q_DECL_EXPORT
QQuickWindowQmlImpl *ritual_ZN19QQuickWindowQmlImplC1EP7QWindow(
    QWindow *parent) {
  return new CuteQQuickWindowQmlImpl(parent);
}

//  QQuickWindowQmlImpl::~QQuickWindowQmlImpl()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWindowQmlImplD1Ev(QQuickWindowQmlImpl *self) {
  delete self;
}

//  void QQuickWindowQmlImpl::setVisible(bool visible)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWindowQmlImpl10setVisibleEb(
    QQuickWindowQmlImpl *self,
    bool visible) {
  self->setVisible(visible);
}

//  void QQuickWindowQmlImpl::setVisibility(QWindow::Visibility visibility)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWindowQmlImpl13setVisibilityEN7QWindow10VisibilityE(
    QQuickWindowQmlImpl *self,
    QWindow::Visibility visibility) {
  self->setVisibility(visibility);
}

//  QQuickScreenInfo *QQuickWindowQmlImpl::screen() const
extern "C" Q_DECL_EXPORT
QQuickScreenInfo *ritual_ZNK19QQuickWindowQmlImpl6screenEv(
    const QQuickWindowQmlImpl *self) {
  return self->screen();
}

//  void QQuickWindowQmlImpl::setScreen(QQuickScreenInfo *screen)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWindowQmlImpl9setScreenEP16QQuickScreenInfo(
    QQuickWindowQmlImpl *self,
    QQuickScreenInfo *screen) {
  self->setScreen(screen);
}

//  QObject *QQuickWindowQmlImpl::visualParent() const
extern "C" Q_DECL_EXPORT
QObject *ritual_ZNK19QQuickWindowQmlImpl12visualParentEv(
    const QQuickWindowQmlImpl *self) {
  return self->visualParent();
}

//  void QQuickWindowQmlImpl::setVisualParent(QObject *parent)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWindowQmlImpl15setVisualParentEP7QObject(
    QQuickWindowQmlImpl *self,
    QObject *parent) {
  self->setVisualParent(parent);
}

//  void QQuickWindowQmlImpl::visualParentChanged(QObject *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWindowQmlImpl19visualParentChangedEP7QObject(
    QQuickWindowQmlImpl *self,
    QObject *a0) {
  self->visualParentChanged(a0);
}

//  void QQuickWindowQmlImpl::setX(int arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWindowQmlImpl4setXEi(
    QQuickWindowQmlImpl *self,
    int arg) {
  self->setX(arg);
}

//  int QQuickWindowQmlImpl::x() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK19QQuickWindowQmlImpl1xEv(const QQuickWindowQmlImpl *self) {
  return self->x();
}

//  void QQuickWindowQmlImpl::setY(int arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWindowQmlImpl4setYEi(
    QQuickWindowQmlImpl *self,
    int arg) {
  self->setY(arg);
}

//  int QQuickWindowQmlImpl::y() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK19QQuickWindowQmlImpl1yEv(const QQuickWindowQmlImpl *self) {
  return self->y();
}

//  void QQuickWindowQmlImpl::setZ(qreal arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWindowQmlImpl4setZEd(
    QQuickWindowQmlImpl *self,
    qreal arg) {
  self->setZ(arg);
}

//  qreal QQuickWindowQmlImpl::z() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK19QQuickWindowQmlImpl1zEv(const QQuickWindowQmlImpl *self) {
  return self->z();
}

//  void QQuickWindowQmlImpl::zChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWindowQmlImpl8zChangedEv(QQuickWindowQmlImpl *self) {
  self->zChanged();
}

//  QQuickWindowAttached *QQuickWindowQmlImpl::qmlAttachedProperties(QObject
//      *object)
extern "C" Q_DECL_EXPORT
QQuickWindowAttached *ritual_ZN19QQuickWindowQmlImpl21qmlAttachedPropertiesEP7QObject(
    QObject *object) {
  return QQuickWindowQmlImpl::qmlAttachedProperties(object);
}

//  void QQuickWindowQmlImpl::visibleChanged(bool arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWindowQmlImpl14visibleChangedEb(
    QQuickWindowQmlImpl *self,
    bool arg) {
  self->visibleChanged(arg);
}

//  void QQuickWindowQmlImpl::visibilityChanged(QWindow::Visibility
//      visibility)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWindowQmlImpl17visibilityChangedEN7QWindow10VisibilityE(
    QQuickWindowQmlImpl *self,
    QWindow::Visibility visibility) {
  self->visibilityChanged(visibility);
}

//  void QQuickWindowQmlImpl::screenChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWindowQmlImpl13screenChangedEv(
    QQuickWindowQmlImpl *self) {
  self->screenChanged();
}

//  void QQuickWindowQmlImpl::xChanged(int arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWindowQmlImpl8xChangedEi(
    QQuickWindowQmlImpl *self,
    int arg) {
  self->xChanged(arg);
}

//  void QQuickWindowQmlImpl::yChanged(int arg)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWindowQmlImpl8yChangedEi(
    QQuickWindowQmlImpl *self,
    int arg) {
  self->yChanged(arg);
}

//  void QQuickWindowQmlImpl::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWindowQmlImpl10classBeginEv(
    QQuickWindowQmlImpl *self) {
  self->classBegin();
}

//  void QQuickWindowQmlImpl::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWindowQmlImpl17componentCompleteEv(
    QQuickWindowQmlImpl *self) {
  self->componentComplete();
}

//  bool QQuickWindowQmlImpl::event(QEvent *a0)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QQuickWindowQmlImpl5eventEP6QEvent(
    QQuickWindowQmlImpl *self,
    QEvent *a0) {
  return self->event(a0);
}

//  QQuickWindowQmlImpl::QQuickWindowQmlImpl(QQuickWindowQmlImplPrivate &dd,
//      QWindow *parent)
extern "C" Q_DECL_EXPORT
QQuickWindowQmlImpl *ritual_ZN19QQuickWindowQmlImplC1ER26QQuickWindowQmlImplPrivateP7QWindow(
    QQuickWindowQmlImplPrivate *dd,
    QWindow *parent) {
  return new CuteQQuickWindowQmlImpl(*dd, parent);
}

//  void QQuickWindowQmlImpl::applyWindowVisibility()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWindowQmlImpl21applyWindowVisibilityEv(
    QQuickWindowQmlImpl *self) {
  self->applyWindowVisibility();
}

//  void QQuickWindowQmlImpl::updateTransientParent()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWindowQmlImpl21updateTransientParentEv(
    QQuickWindowQmlImpl *self) {
  self->updateTransientParent();
}

//  bool QQuickWindowQmlImpl::transientParentVisible()
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QQuickWindowQmlImpl22transientParentVisibleEv(
    QQuickWindowQmlImpl *self) {
  return self->transientParentVisible();
}

//  void QQuickWindowQmlImpl::applyVisualParent()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWindowQmlImpl17applyVisualParentEv(
    QQuickWindowQmlImpl *self) {
  self->applyVisualParent();
}

//  QQuickWindowQmlImplPrivate *QQuickWindowQmlImpl::d_func()
extern "C" Q_DECL_EXPORT
QQuickWindowQmlImplPrivate *ritual_ZN19QQuickWindowQmlImpl6d_funcEv(
    QQuickWindowQmlImpl *self) {
  return self->d_func();
}

//  const QQuickWindowQmlImplPrivate *QQuickWindowQmlImpl::d_func() const
extern "C" Q_DECL_EXPORT
const QQuickWindowQmlImplPrivate *ritual_ZNK19QQuickWindowQmlImpl6d_funcEv(
    const QQuickWindowQmlImpl *self) {
  return self->d_func();
}

//  QQuickWindowQmlImpl as the QQmlParserStatus it is built on
extern "C" Q_DECL_EXPORT
QQmlParserStatus *ritual_cast_QQuickWindowQmlImpl_QQmlParserStatus(
    QQuickWindowQmlImpl *self) {
  return static_cast<QQmlParserStatus *>(self);
}

//  a Python function taken by a CuteQQuickWindowQmlImpl, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickWindowQmlImpl(
    QQuickWindowQmlImpl *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickWindowQmlImpl *>(self)->take(key, call);
}

//  the method list moc wrote for QQuickWindowQmlImpl, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQuickWindowQmlImpl() {
  return &QQuickWindowQmlImpl::staticMetaObject;
}

//  void QQuickWindowQmlImpl::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QQuickWindowQmlImpl10classBeginEv(
    QQuickWindowQmlImpl *self) {
  static_cast<OwnQQuickWindowQmlImpl *>(self)->OwnQQuickWindowQmlImpl::classBegin();
}

//  void QQuickWindowQmlImpl::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QQuickWindowQmlImpl17componentCompleteEv(
    QQuickWindowQmlImpl *self) {
  static_cast<OwnQQuickWindowQmlImpl *>(self)->OwnQQuickWindowQmlImpl::componentComplete();
}

//  bool QQuickWindowQmlImpl::event(QEvent *a0)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN19QQuickWindowQmlImpl5eventEP6QEvent(
    QQuickWindowQmlImpl *self,
    QEvent *a0) {
  return static_cast<OwnQQuickWindowQmlImpl *>(self)->OwnQQuickWindowQmlImpl::event(
      a0);
}
