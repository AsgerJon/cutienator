//  Written by dev_tooling.RitualGenerator from the records of QtQuickTemplat
//  es2/6.12.0/QtQuickTemplates2/private/qquickapplicationwindow_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtQuickTemplates2/private/qtquicktemplates2global_p.h>
#include <QtQuickTemplates2/QtQuickTemplates2>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickTemplates2/private/qquickapplicationwindow_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtGui/qfont.h>
#include <QtCore/qlocale.h>
#include <QtGui/qsurfaceformat.h>
#include <QtCore/qsize.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on QQuickApplicationWindow may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQQuickApplicationWindow : QQuickApplicationWindow {
  using QQuickApplicationWindow::classBegin;
  using QQuickApplicationWindow::componentComplete;
  using QQuickApplicationWindow::resizeEvent;
};

//  A QQuickApplicationWindow that Python can take functions over in. Every QQuickApplicationWindow
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQuickApplicationWindowCall0)(const void *, int *);
typedef void (*CuteQQuickApplicationWindowCall1)(const void *, int *);
typedef void (*CuteQQuickApplicationWindowCall2)(const void *, QResizeEvent *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickApplicationWindowCall3)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
typedef void * (*CuteQQuickApplicationWindowCall4)(const void *, int *);
#if QT_CONFIG(accessibility)
typedef void * (*CuteQQuickApplicationWindowCall5)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
typedef void (*CuteQQuickApplicationWindowCall6)(const void *, QExposeEvent *, int *);
typedef void (*CuteQQuickApplicationWindowCall7)(const void *, QShowEvent *, int *);
typedef void (*CuteQQuickApplicationWindowCall8)(const void *, QHideEvent *, int *);
typedef void (*CuteQQuickApplicationWindowCall9)(const void *, QCloseEvent *, int *);
typedef void (*CuteQQuickApplicationWindowCall10)(const void *, QFocusEvent *, int *);
typedef void (*CuteQQuickApplicationWindowCall11)(const void *, QFocusEvent *, int *);
typedef void (*CuteQQuickApplicationWindowCall12)(const void *, QKeyEvent *, int *);
typedef void (*CuteQQuickApplicationWindowCall13)(const void *, QKeyEvent *, int *);
typedef void (*CuteQQuickApplicationWindowCall14)(const void *, QMouseEvent *, int *);
typedef void (*CuteQQuickApplicationWindowCall15)(const void *, QMouseEvent *, int *);
typedef void (*CuteQQuickApplicationWindowCall16)(const void *, QMouseEvent *, int *);
typedef void (*CuteQQuickApplicationWindowCall17)(const void *, QMouseEvent *, int *);
#if QT_CONFIG(wheelevent)
typedef void (*CuteQQuickApplicationWindowCall18)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(wheelevent)
#if QT_CONFIG(tabletevent)
typedef void (*CuteQQuickApplicationWindowCall19)(const void *, QTabletEvent *, int *);
#endif  // QT_CONFIG(tabletevent)
typedef int (*CuteQQuickApplicationWindowCall20)(const void *, int *);
typedef const QSurfaceFormat * (*CuteQQuickApplicationWindowCall21)(const void *, int *);
typedef const QSize * (*CuteQQuickApplicationWindowCall22)(const void *, int *);
typedef void (*CuteQQuickApplicationWindowCall23)(const void *, QPaintEvent *, int *);
typedef void (*CuteQQuickApplicationWindowCall24)(const void *, QMoveEvent *, int *);
typedef void (*CuteQQuickApplicationWindowCall25)(const void *, QTouchEvent *, int *);
typedef bool (*CuteQQuickApplicationWindowCall26)(const void *, const QByteArray *, void *, qintptr *, int *);
typedef void * (*CuteQQuickApplicationWindowCall27)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickApplicationWindowCall28)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickApplicationWindowCall29)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickApplicationWindowCall30)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickApplicationWindowCall31)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickApplicationWindowCall32)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickApplicationWindowCall33)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQuickApplicationWindow : public QQuickApplicationWindow {
public:
  using QQuickApplicationWindow::QQuickApplicationWindow;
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
    if (!std::strcmp(key, "_ZN7QWindow11resizeEventEP12QResizeEvent")) {
      taken[2] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZNK7QWindow11focusObjectEv")) {
      taken[4] = call;
      return true;
    }
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK7QWindow14accessibleRootEv")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN7QWindow11exposeEventEP12QExposeEvent")) {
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

  //  void QQuickApplicationWindow::classBegin()
  void classBegin() override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQQuickApplicationWindowCall0 cuteCall = reinterpret_cast<CuteQQuickApplicationWindowCall0>(taken[0]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickApplicationWindow::classBegin();
  }

  //  void QQuickApplicationWindow::componentComplete()
  void componentComplete() override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQQuickApplicationWindowCall1 cuteCall = reinterpret_cast<CuteQQuickApplicationWindowCall1>(taken[1]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickApplicationWindow::componentComplete();
  }

  //  void QQuickApplicationWindow::resizeEvent(QResizeEvent *event)
  void resizeEvent(QResizeEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQQuickApplicationWindowCall2 cuteCall = reinterpret_cast<CuteQQuickApplicationWindowCall2>(taken[2]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickApplicationWindow::resizeEvent(event);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QQuickWindowQmlImpl::event(QEvent *a0)
  bool event(QEvent *a0) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQQuickApplicationWindowCall3 cuteCall = reinterpret_cast<CuteQQuickApplicationWindowCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickWindowQmlImpl::event(a0);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  QObject *QQuickWindow::focusObject() const
  QObject *focusObject() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQQuickApplicationWindowCall4 cuteCall = reinterpret_cast<CuteQQuickApplicationWindowCall4>(taken[4]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QObject *>(cuteGiven);
    }
    return QQuickWindow::focusObject();
  }

#if QT_CONFIG(accessibility)
  //  QAccessibleInterface *QQuickWindow::accessibleRoot() const
  QAccessibleInterface *accessibleRoot() const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQQuickApplicationWindowCall5 cuteCall = reinterpret_cast<CuteQQuickApplicationWindowCall5>(taken[5]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QQuickWindow::accessibleRoot();
  }
#endif  // QT_CONFIG(accessibility)

  //  void QQuickWindow::exposeEvent(QExposeEvent *a0)
  void exposeEvent(QExposeEvent *a0) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQQuickApplicationWindowCall6 cuteCall = reinterpret_cast<CuteQQuickApplicationWindowCall6>(taken[6]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickWindow::exposeEvent(a0);
  }

  //  void QQuickWindow::showEvent(QShowEvent *a0)
  void showEvent(QShowEvent *a0) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQQuickApplicationWindowCall7 cuteCall = reinterpret_cast<CuteQQuickApplicationWindowCall7>(taken[7]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickWindow::showEvent(a0);
  }

  //  void QQuickWindow::hideEvent(QHideEvent *a0)
  void hideEvent(QHideEvent *a0) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQQuickApplicationWindowCall8 cuteCall = reinterpret_cast<CuteQQuickApplicationWindowCall8>(taken[8]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickWindow::hideEvent(a0);
  }

  //  void QQuickWindow::closeEvent(QCloseEvent *a0)
  void closeEvent(QCloseEvent *a0) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQQuickApplicationWindowCall9 cuteCall = reinterpret_cast<CuteQQuickApplicationWindowCall9>(taken[9]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickWindow::closeEvent(a0);
  }

  //  void QQuickWindow::focusInEvent(QFocusEvent *a0)
  void focusInEvent(QFocusEvent *a0) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQQuickApplicationWindowCall10 cuteCall = reinterpret_cast<CuteQQuickApplicationWindowCall10>(taken[10]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickWindow::focusInEvent(a0);
  }

  //  void QQuickWindow::focusOutEvent(QFocusEvent *a0)
  void focusOutEvent(QFocusEvent *a0) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQQuickApplicationWindowCall11 cuteCall = reinterpret_cast<CuteQQuickApplicationWindowCall11>(taken[11]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickWindow::focusOutEvent(a0);
  }

  //  void QQuickWindow::keyPressEvent(QKeyEvent *a0)
  void keyPressEvent(QKeyEvent *a0) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQQuickApplicationWindowCall12 cuteCall = reinterpret_cast<CuteQQuickApplicationWindowCall12>(taken[12]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickWindow::keyPressEvent(a0);
  }

  //  void QQuickWindow::keyReleaseEvent(QKeyEvent *a0)
  void keyReleaseEvent(QKeyEvent *a0) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQQuickApplicationWindowCall13 cuteCall = reinterpret_cast<CuteQQuickApplicationWindowCall13>(taken[13]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickWindow::keyReleaseEvent(a0);
  }

  //  void QQuickWindow::mousePressEvent(QMouseEvent *a0)
  void mousePressEvent(QMouseEvent *a0) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQQuickApplicationWindowCall14 cuteCall = reinterpret_cast<CuteQQuickApplicationWindowCall14>(taken[14]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickWindow::mousePressEvent(a0);
  }

  //  void QQuickWindow::mouseReleaseEvent(QMouseEvent *a0)
  void mouseReleaseEvent(QMouseEvent *a0) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQQuickApplicationWindowCall15 cuteCall = reinterpret_cast<CuteQQuickApplicationWindowCall15>(taken[15]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickWindow::mouseReleaseEvent(a0);
  }

  //  void QQuickWindow::mouseDoubleClickEvent(QMouseEvent *a0)
  void mouseDoubleClickEvent(QMouseEvent *a0) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQQuickApplicationWindowCall16 cuteCall = reinterpret_cast<CuteQQuickApplicationWindowCall16>(taken[16]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickWindow::mouseDoubleClickEvent(a0);
  }

  //  void QQuickWindow::mouseMoveEvent(QMouseEvent *a0)
  void mouseMoveEvent(QMouseEvent *a0) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQQuickApplicationWindowCall17 cuteCall = reinterpret_cast<CuteQQuickApplicationWindowCall17>(taken[17]);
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
      CuteQQuickApplicationWindowCall18 cuteCall = reinterpret_cast<CuteQQuickApplicationWindowCall18>(taken[18]);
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
      CuteQQuickApplicationWindowCall19 cuteCall = reinterpret_cast<CuteQQuickApplicationWindowCall19>(taken[19]);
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
      CuteQQuickApplicationWindowCall20 cuteCall = reinterpret_cast<CuteQQuickApplicationWindowCall20>(taken[20]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QSurface::SurfaceType>(cuteGiven);
    }
    return QWindow::surfaceType();
  }

  //  QSurfaceFormat QWindow::format() const
  QSurfaceFormat format() const override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQQuickApplicationWindowCall21 cuteCall = reinterpret_cast<CuteQQuickApplicationWindowCall21>(taken[21]);
      const QSurfaceFormat * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWindow::format();
  }

  //  QSize QWindow::size() const
  QSize size() const override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQQuickApplicationWindowCall22 cuteCall = reinterpret_cast<CuteQQuickApplicationWindowCall22>(taken[22]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWindow::size();
  }

  //  void QWindow::paintEvent(QPaintEvent *a0)
  void paintEvent(QPaintEvent *a0) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQQuickApplicationWindowCall23 cuteCall = reinterpret_cast<CuteQQuickApplicationWindowCall23>(taken[23]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::paintEvent(a0);
  }

  //  void QWindow::moveEvent(QMoveEvent *a0)
  void moveEvent(QMoveEvent *a0) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQQuickApplicationWindowCall24 cuteCall = reinterpret_cast<CuteQQuickApplicationWindowCall24>(taken[24]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::moveEvent(a0);
  }

  //  void QWindow::touchEvent(QTouchEvent *a0)
  void touchEvent(QTouchEvent *a0) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQQuickApplicationWindowCall25 cuteCall = reinterpret_cast<CuteQQuickApplicationWindowCall25>(taken[25]);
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
      CuteQQuickApplicationWindowCall26 cuteCall = reinterpret_cast<CuteQQuickApplicationWindowCall26>(taken[26]);
      bool cuteGiven = cuteCall(this, &eventType, message, result, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWindow::nativeEvent(eventType, message, result);
  }

  //  QPlatformSurface *QWindow::surfaceHandle() const
  QPlatformSurface *surfaceHandle() const override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQQuickApplicationWindowCall27 cuteCall = reinterpret_cast<CuteQQuickApplicationWindowCall27>(taken[27]);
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
      CuteQQuickApplicationWindowCall28 cuteCall = reinterpret_cast<CuteQQuickApplicationWindowCall28>(taken[28]);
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
      CuteQQuickApplicationWindowCall29 cuteCall = reinterpret_cast<CuteQQuickApplicationWindowCall29>(taken[29]);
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
      CuteQQuickApplicationWindowCall30 cuteCall = reinterpret_cast<CuteQQuickApplicationWindowCall30>(taken[30]);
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
      CuteQQuickApplicationWindowCall31 cuteCall = reinterpret_cast<CuteQQuickApplicationWindowCall31>(taken[31]);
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
      CuteQQuickApplicationWindowCall32 cuteCall = reinterpret_cast<CuteQQuickApplicationWindowCall32>(taken[32]);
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
      CuteQQuickApplicationWindowCall33 cuteCall = reinterpret_cast<CuteQQuickApplicationWindowCall33>(taken[33]);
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
    return cuteClassMeta ? cuteClassMeta : QQuickApplicationWindow::metaObject();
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
    return QQuickApplicationWindow::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQuickApplicationWindow::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK23QQuickApplicationWindow10metaObjectEv(
    const QQuickApplicationWindow *self) {
  return self->metaObject();
}

//  void *QQuickApplicationWindow::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN23QQuickApplicationWindow11qt_metacastEPKc(
    QQuickApplicationWindow *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickApplicationWindow::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN23QQuickApplicationWindow11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickApplicationWindow *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickApplicationWindow::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN23QQuickApplicationWindow2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickApplicationWindow::tr(s, c, n));
}

//  void QQuickApplicationWindow::qt_qmlMarker_attached()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickApplicationWindow21qt_qmlMarker_attachedEv(
    QQuickApplicationWindow *self) {
  self->qt_qmlMarker_attached();
}

//  QQuickApplicationWindow::QQuickApplicationWindow(QWindow *parent)
extern "C" Q_DECL_EXPORT
QQuickApplicationWindow *ritual_ZN23QQuickApplicationWindowC1EP7QWindow(
    QWindow *parent) {
  return new CuteQQuickApplicationWindow(parent);
}

//  QQuickApplicationWindow::~QQuickApplicationWindow()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickApplicationWindowD1Ev(QQuickApplicationWindow *self) {
  delete self;
}

//  QQuickApplicationWindowAttached
//      *QQuickApplicationWindow::qmlAttachedProperties(QObject *object)
extern "C" Q_DECL_EXPORT
QQuickApplicationWindowAttached *ritual_ZN23QQuickApplicationWindow21qmlAttachedPropertiesEP7QObject(
    QObject *object) {
  return QQuickApplicationWindow::qmlAttachedProperties(object);
}

//  QQuickItem *QQuickApplicationWindow::background() const
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_ZNK23QQuickApplicationWindow10backgroundEv(
    const QQuickApplicationWindow *self) {
  return self->background();
}

//  void QQuickApplicationWindow::setBackground(QQuickItem *background)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickApplicationWindow13setBackgroundEP10QQuickItem(
    QQuickApplicationWindow *self,
    QQuickItem *background) {
  self->setBackground(background);
}

//  QQuickItem *QQuickApplicationWindow::contentItem() const
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_ZNK23QQuickApplicationWindow11contentItemEv(
    const QQuickApplicationWindow *self) {
  return self->contentItem();
}

//  QQuickItem *QQuickApplicationWindow::activeFocusControl() const
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_ZNK23QQuickApplicationWindow18activeFocusControlEv(
    const QQuickApplicationWindow *self) {
  return self->activeFocusControl();
}

//  QQuickItem *QQuickApplicationWindow::header() const
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_ZNK23QQuickApplicationWindow6headerEv(
    const QQuickApplicationWindow *self) {
  return self->header();
}

//  void QQuickApplicationWindow::setHeader(QQuickItem *header)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickApplicationWindow9setHeaderEP10QQuickItem(
    QQuickApplicationWindow *self,
    QQuickItem *header) {
  self->setHeader(header);
}

//  QQuickItem *QQuickApplicationWindow::footer() const
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_ZNK23QQuickApplicationWindow6footerEv(
    const QQuickApplicationWindow *self) {
  return self->footer();
}

//  void QQuickApplicationWindow::setFooter(QQuickItem *footer)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickApplicationWindow9setFooterEP10QQuickItem(
    QQuickApplicationWindow *self,
    QQuickItem *footer) {
  self->setFooter(footer);
}

//  QFont QQuickApplicationWindow::font() const
extern "C" Q_DECL_EXPORT
QFont *ritual_ZNK23QQuickApplicationWindow4fontEv(
    const QQuickApplicationWindow *self) {
  return new QFont(self->font());
}

//  void QQuickApplicationWindow::setFont(const QFont &font)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickApplicationWindow7setFontERK5QFont(
    QQuickApplicationWindow *self,
    const QFont *font) {
  self->setFont(*font);
}

//  void QQuickApplicationWindow::resetFont()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickApplicationWindow9resetFontEv(
    QQuickApplicationWindow *self) {
  self->resetFont();
}

//  QLocale QQuickApplicationWindow::locale() const
extern "C" Q_DECL_EXPORT
QLocale *ritual_ZNK23QQuickApplicationWindow6localeEv(
    const QQuickApplicationWindow *self) {
  return new QLocale(self->locale());
}

//  void QQuickApplicationWindow::setLocale(const QLocale &locale)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickApplicationWindow9setLocaleERK7QLocale(
    QQuickApplicationWindow *self,
    const QLocale *locale) {
  self->setLocale(*locale);
}

//  void QQuickApplicationWindow::resetLocale()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickApplicationWindow11resetLocaleEv(
    QQuickApplicationWindow *self) {
  self->resetLocale();
}

//  QQuickItem *QQuickApplicationWindow::menuBar() const
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_ZNK23QQuickApplicationWindow7menuBarEv(
    const QQuickApplicationWindow *self) {
  return self->menuBar();
}

//  void QQuickApplicationWindow::setMenuBar(QQuickItem *menuBar)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickApplicationWindow10setMenuBarEP10QQuickItem(
    QQuickApplicationWindow *self,
    QQuickItem *menuBar) {
  self->setMenuBar(menuBar);
}

//  void QQuickApplicationWindow::backgroundChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickApplicationWindow17backgroundChangedEv(
    QQuickApplicationWindow *self) {
  self->backgroundChanged();
}

//  void QQuickApplicationWindow::activeFocusControlChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickApplicationWindow25activeFocusControlChangedEv(
    QQuickApplicationWindow *self) {
  self->activeFocusControlChanged();
}

//  void QQuickApplicationWindow::headerChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickApplicationWindow13headerChangedEv(
    QQuickApplicationWindow *self) {
  self->headerChanged();
}

//  void QQuickApplicationWindow::footerChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickApplicationWindow13footerChangedEv(
    QQuickApplicationWindow *self) {
  self->footerChanged();
}

//  void QQuickApplicationWindow::fontChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickApplicationWindow11fontChangedEv(
    QQuickApplicationWindow *self) {
  self->fontChanged();
}

//  void QQuickApplicationWindow::localeChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickApplicationWindow13localeChangedEv(
    QQuickApplicationWindow *self) {
  self->localeChanged();
}

//  void QQuickApplicationWindow::menuBarChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickApplicationWindow14menuBarChangedEv(
    QQuickApplicationWindow *self) {
  self->menuBarChanged();
}

//  void QQuickApplicationWindow::topPaddingChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickApplicationWindow17topPaddingChangedEv(
    QQuickApplicationWindow *self) {
  self->topPaddingChanged();
}

//  void QQuickApplicationWindow::leftPaddingChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickApplicationWindow18leftPaddingChangedEv(
    QQuickApplicationWindow *self) {
  self->leftPaddingChanged();
}

//  void QQuickApplicationWindow::rightPaddingChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickApplicationWindow19rightPaddingChangedEv(
    QQuickApplicationWindow *self) {
  self->rightPaddingChanged();
}

//  void QQuickApplicationWindow::bottomPaddingChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickApplicationWindow20bottomPaddingChangedEv(
    QQuickApplicationWindow *self) {
  self->bottomPaddingChanged();
}

//  bool QQuickApplicationWindow::isComponentComplete() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK23QQuickApplicationWindow19isComponentCompleteEv(
    const QQuickApplicationWindow *self) {
  return self->isComponentComplete();
}

//  void QQuickApplicationWindow::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickApplicationWindow10classBeginEv(
    QQuickApplicationWindow *self) {
  self->classBegin();
}

//  void QQuickApplicationWindow::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickApplicationWindow17componentCompleteEv(
    QQuickApplicationWindow *self) {
  self->componentComplete();
}

//  void QQuickApplicationWindow::resizeEvent(QResizeEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickApplicationWindow11resizeEventEP12QResizeEvent(
    QQuickApplicationWindow *self,
    QResizeEvent *event) {
  self->resizeEvent(event);
}

//  QQuickApplicationWindowPrivate *QQuickApplicationWindow::d_func()
extern "C" Q_DECL_EXPORT
QQuickApplicationWindowPrivate *ritual_ZN23QQuickApplicationWindow6d_funcEv(
    QQuickApplicationWindow *self) {
  return self->d_func();
}

//  const QQuickApplicationWindowPrivate *QQuickApplicationWindow::d_func()
//      const
extern "C" Q_DECL_EXPORT
const QQuickApplicationWindowPrivate *ritual_ZNK23QQuickApplicationWindow6d_funcEv(
    const QQuickApplicationWindow *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQQuickApplicationWindow, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickApplicationWindow(
    QQuickApplicationWindow *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickApplicationWindow *>(self)->take(key, call);
}

//  the method list moc wrote for QQuickApplicationWindow, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQuickApplicationWindow() {
  return &QQuickApplicationWindow::staticMetaObject;
}

//  void QQuickApplicationWindow::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN23QQuickApplicationWindow10classBeginEv(
    QQuickApplicationWindow *self) {
  static_cast<OwnQQuickApplicationWindow *>(self)->OwnQQuickApplicationWindow::classBegin();
}

//  void QQuickApplicationWindow::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN23QQuickApplicationWindow17componentCompleteEv(
    QQuickApplicationWindow *self) {
  static_cast<OwnQQuickApplicationWindow *>(self)->OwnQQuickApplicationWindow::componentComplete();
}

//  void QQuickApplicationWindow::resizeEvent(QResizeEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN23QQuickApplicationWindow11resizeEventEP12QResizeEvent(
    QQuickApplicationWindow *self,
    QResizeEvent *event) {
  static_cast<OwnQQuickApplicationWindow *>(self)->OwnQQuickApplicationWindow::resizeEvent(
      event);
}
