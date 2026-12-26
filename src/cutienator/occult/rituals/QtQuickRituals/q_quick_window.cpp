//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/qquickwindow.h, Qt 6.12.0. Edited by hand on 2026-12-14:
//  ritual_cute_quick_window_rhi and
//  ritual_cute_quick_window_create_texture_from_rhi_texture added, for
//  QQuickWindow.rhi and QQuickWindow.createTextureFromRhiTexture, which give
//  a QRhi and take a QRhiTexture, eldritch classes. Kept as it is when
//  RitualGenerator writes the file again. Edited by hand on 2026-12-15:
//  ritual_cute_quick_window_swap_chain added, for QQuickWindow.swapChain,
//  which gives a QRhiSwapChain, and ritual_cute_quick_window_closing, for
//  the signal QQuickWindow.closing, which hands over a QQuickCloseEvent,
//  both eldritch classes. Edited by hand on 2026-12-08 (Qt's public API
//  alone): the Cute++ class no longer overrides surfaceHandle, which the
//  class overrides privately and which gives a type of Qt's platform plugins
//  (QPlatformSurface); its key and typedef went with it, and its slot stays,
//  unused. Edited by hand on 2026-12-16 (the ledger's P128): the Cute++
//  class answers for the properties of a class of Python and for what QML
//  adds to one object, and 'ritual_cute_placed_size_QQuickWindow' and
//  'ritual_cute_place_QQuickWindow' added, for a class of Python that is a
//  type of QML. Kept as it is when RitualGenerator writes the file again.
//  Edited by hand on 2026-12-24 (the ledger's P261): the Cute++ class has a
//  destructor, which lets no window be made while one goes.
//  Edited by hand on 2026-12-26 (the ledger's P343): the types a QDebug asks.
#include <QtCore/qobject.h>
#include <QtCore/qset.h>
#include <new>
#include <iterator>
#include <QtGui/qtguiglobal.h>
#include <QtQuick/QtQuick>
#include <QtQuick/qquickwindow.h>
#include <QtCore/qstring.h>
#include <QtGui/qimage.h>
#include <QtQuick/qquickrendertarget.h>
#include <QtGui/qcolor.h>
#include <QtQuick/qquickgraphicsdevice.h>
#include <QtQuick/qquickgraphicsconfiguration.h>
#include <QtQml/QtQml>
#include <QtQml/qqmlinfo.h>
#include <QtGui/qsurfaceformat.h>
#include <QtCore/qsize.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtCore/qdebug.h>
#include <QtCore/qmetatype.h>

//  Only a class built on QQuickWindow may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQQuickWindow : QQuickWindow {
  using QQuickWindow::exposeEvent;
  using QQuickWindow::resizeEvent;
  using QQuickWindow::showEvent;
  using QQuickWindow::hideEvent;
  using QQuickWindow::closeEvent;
  using QQuickWindow::focusInEvent;
  using QQuickWindow::focusOutEvent;
  using QQuickWindow::event;
  using QQuickWindow::keyPressEvent;
  using QQuickWindow::keyReleaseEvent;
  using QQuickWindow::mousePressEvent;
  using QQuickWindow::mouseReleaseEvent;
  using QQuickWindow::mouseDoubleClickEvent;
  using QQuickWindow::mouseMoveEvent;
  using QQuickWindow::wheelEvent;
  using QQuickWindow::tabletEvent;
};

//  A QQuickWindow that Python can take functions over in. Every QQuickWindow
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQQuickWindowCall0)(const void *, int *);
#if QT_CONFIG(accessibility)
typedef void * (*CuteQQuickWindowCall1)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
typedef void (*CuteQQuickWindowCall2)(const void *, QExposeEvent *, int *);
typedef void (*CuteQQuickWindowCall3)(const void *, QResizeEvent *, int *);
typedef void (*CuteQQuickWindowCall4)(const void *, QShowEvent *, int *);
typedef void (*CuteQQuickWindowCall5)(const void *, QHideEvent *, int *);
typedef void (*CuteQQuickWindowCall6)(const void *, QCloseEvent *, int *);
typedef void (*CuteQQuickWindowCall7)(const void *, QFocusEvent *, int *);
typedef void (*CuteQQuickWindowCall8)(const void *, QFocusEvent *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickWindowCall9)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickWindowCall10)(const void *, QKeyEvent *, int *);
typedef void (*CuteQQuickWindowCall11)(const void *, QKeyEvent *, int *);
typedef void (*CuteQQuickWindowCall12)(const void *, QMouseEvent *, int *);
typedef void (*CuteQQuickWindowCall13)(const void *, QMouseEvent *, int *);
typedef void (*CuteQQuickWindowCall14)(const void *, QMouseEvent *, int *);
typedef void (*CuteQQuickWindowCall15)(const void *, QMouseEvent *, int *);
#if QT_CONFIG(wheelevent)
typedef void (*CuteQQuickWindowCall16)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(wheelevent)
#if QT_CONFIG(tabletevent)
typedef void (*CuteQQuickWindowCall17)(const void *, QTabletEvent *, int *);
#endif  // QT_CONFIG(tabletevent)
typedef int (*CuteQQuickWindowCall18)(const void *, int *);
typedef const QSurfaceFormat * (*CuteQQuickWindowCall19)(const void *, int *);
typedef const QSize * (*CuteQQuickWindowCall20)(const void *, int *);
typedef void (*CuteQQuickWindowCall21)(const void *, QPaintEvent *, int *);
typedef void (*CuteQQuickWindowCall22)(const void *, QMoveEvent *, int *);
typedef void (*CuteQQuickWindowCall23)(const void *, QTouchEvent *, int *);
typedef bool (*CuteQQuickWindowCall24)(const void *, const QByteArray *, void *, qintptr *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickWindowCall26)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickWindowCall27)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickWindowCall28)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickWindowCall29)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickWindowCall30)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickWindowCall31)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQuickWindow : public QQuickWindow {
public:
  using QQuickWindow::QQuickWindow;

  //  By hand on 2026-12-24 (the ledger's P261): a window shown inside of one
  //  that is not there yet is made as that one is. Qt's destructor takes it
  //  out of that one, and made it then, for an object half gone.
  ~CuteQQuickWindow() override {
    if (handle() || !isVisible()) return;
    const QSignalBlocker quiet(this);
    setVisible(false);
  }

  void *taken[32] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK7QWindow11focusObjectEv")) {
      taken[0] = call;
      return true;
    }
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK7QWindow14accessibleRootEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN7QWindow11exposeEventEP12QExposeEvent")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow11resizeEventEP12QResizeEvent")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow9showEventEP10QShowEvent")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow9hideEventEP10QHideEvent")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow10closeEventEP11QCloseEvent")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow12focusInEventEP11QFocusEvent")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow13focusOutEventEP11QFocusEvent")) {
      taken[8] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QWindow13keyPressEventEP9QKeyEvent")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow15keyReleaseEventEP9QKeyEvent")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow15mousePressEventEP11QMouseEvent")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow17mouseReleaseEventEP11QMouseEvent")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow21mouseDoubleClickEventEP11QMouseEvent")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow14mouseMoveEventEP11QMouseEvent")) {
      taken[15] = call;
      return true;
    }
#if QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWindow10wheelEventEP11QWheelEvent")) {
      taken[16] = call;
      return true;
    }
#endif  // QT_CONFIG(wheelevent)
#if QT_CONFIG(tabletevent)
    if (!std::strcmp(key, "_ZN7QWindow11tabletEventEP12QTabletEvent")) {
      taken[17] = call;
      return true;
    }
#endif  // QT_CONFIG(tabletevent)
    if (!std::strcmp(key, "_ZNK8QSurface11surfaceTypeEv")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSurface6formatEv")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSurface4sizeEv")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow10paintEventEP11QPaintEvent")) {
      taken[21] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow9moveEventEP10QMoveEvent")) {
      taken[22] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow10touchEventEP11QTouchEvent")) {
      taken[23] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow11nativeEventERK10QByteArrayPvPx")) {
      taken[24] = call;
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

  //  QObject *QQuickWindow::focusObject() const
  QObject *focusObject() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQQuickWindowCall0 cuteCall = reinterpret_cast<CuteQQuickWindowCall0>(taken[0]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QObject *>(cuteGiven);
    }
    return QQuickWindow::focusObject();
  }

#if QT_CONFIG(accessibility)
  //  QAccessibleInterface *QQuickWindow::accessibleRoot() const
  QAccessibleInterface *accessibleRoot() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQQuickWindowCall1 cuteCall = reinterpret_cast<CuteQQuickWindowCall1>(taken[1]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QQuickWindow::accessibleRoot();
  }
#endif  // QT_CONFIG(accessibility)

  //  void QQuickWindow::exposeEvent(QExposeEvent *a0)
  void exposeEvent(QExposeEvent *a0) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQQuickWindowCall2 cuteCall = reinterpret_cast<CuteQQuickWindowCall2>(taken[2]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickWindow::exposeEvent(a0);
  }

  //  void QQuickWindow::resizeEvent(QResizeEvent *a0)
  void resizeEvent(QResizeEvent *a0) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQQuickWindowCall3 cuteCall = reinterpret_cast<CuteQQuickWindowCall3>(taken[3]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickWindow::resizeEvent(a0);
  }

  //  void QQuickWindow::showEvent(QShowEvent *a0)
  void showEvent(QShowEvent *a0) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQQuickWindowCall4 cuteCall = reinterpret_cast<CuteQQuickWindowCall4>(taken[4]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickWindow::showEvent(a0);
  }

  //  void QQuickWindow::hideEvent(QHideEvent *a0)
  void hideEvent(QHideEvent *a0) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQQuickWindowCall5 cuteCall = reinterpret_cast<CuteQQuickWindowCall5>(taken[5]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickWindow::hideEvent(a0);
  }

  //  void QQuickWindow::closeEvent(QCloseEvent *a0)
  void closeEvent(QCloseEvent *a0) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQQuickWindowCall6 cuteCall = reinterpret_cast<CuteQQuickWindowCall6>(taken[6]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickWindow::closeEvent(a0);
  }

  //  void QQuickWindow::focusInEvent(QFocusEvent *a0)
  void focusInEvent(QFocusEvent *a0) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQQuickWindowCall7 cuteCall = reinterpret_cast<CuteQQuickWindowCall7>(taken[7]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickWindow::focusInEvent(a0);
  }

  //  void QQuickWindow::focusOutEvent(QFocusEvent *a0)
  void focusOutEvent(QFocusEvent *a0) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQQuickWindowCall8 cuteCall = reinterpret_cast<CuteQQuickWindowCall8>(taken[8]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickWindow::focusOutEvent(a0);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QQuickWindow::event(QEvent *a0)
  bool event(QEvent *a0) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQQuickWindowCall9 cuteCall = reinterpret_cast<CuteQQuickWindowCall9>(taken[9]);
      bool cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickWindow::event(a0);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  void QQuickWindow::keyPressEvent(QKeyEvent *a0)
  void keyPressEvent(QKeyEvent *a0) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQQuickWindowCall10 cuteCall = reinterpret_cast<CuteQQuickWindowCall10>(taken[10]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickWindow::keyPressEvent(a0);
  }

  //  void QQuickWindow::keyReleaseEvent(QKeyEvent *a0)
  void keyReleaseEvent(QKeyEvent *a0) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQQuickWindowCall11 cuteCall = reinterpret_cast<CuteQQuickWindowCall11>(taken[11]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickWindow::keyReleaseEvent(a0);
  }

  //  void QQuickWindow::mousePressEvent(QMouseEvent *a0)
  void mousePressEvent(QMouseEvent *a0) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQQuickWindowCall12 cuteCall = reinterpret_cast<CuteQQuickWindowCall12>(taken[12]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickWindow::mousePressEvent(a0);
  }

  //  void QQuickWindow::mouseReleaseEvent(QMouseEvent *a0)
  void mouseReleaseEvent(QMouseEvent *a0) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQQuickWindowCall13 cuteCall = reinterpret_cast<CuteQQuickWindowCall13>(taken[13]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickWindow::mouseReleaseEvent(a0);
  }

  //  void QQuickWindow::mouseDoubleClickEvent(QMouseEvent *a0)
  void mouseDoubleClickEvent(QMouseEvent *a0) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQQuickWindowCall14 cuteCall = reinterpret_cast<CuteQQuickWindowCall14>(taken[14]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickWindow::mouseDoubleClickEvent(a0);
  }

  //  void QQuickWindow::mouseMoveEvent(QMouseEvent *a0)
  void mouseMoveEvent(QMouseEvent *a0) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQQuickWindowCall15 cuteCall = reinterpret_cast<CuteQQuickWindowCall15>(taken[15]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickWindow::mouseMoveEvent(a0);
  }

#if QT_CONFIG(wheelevent)
  //  void QQuickWindow::wheelEvent(QWheelEvent *a0)
  void wheelEvent(QWheelEvent *a0) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQQuickWindowCall16 cuteCall = reinterpret_cast<CuteQQuickWindowCall16>(taken[16]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickWindow::wheelEvent(a0);
  }
#endif  // QT_CONFIG(wheelevent)

#if QT_CONFIG(tabletevent)
  //  void QQuickWindow::tabletEvent(QTabletEvent *a0)
  void tabletEvent(QTabletEvent *a0) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQQuickWindowCall17 cuteCall = reinterpret_cast<CuteQQuickWindowCall17>(taken[17]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickWindow::tabletEvent(a0);
  }
#endif  // QT_CONFIG(tabletevent)

  //  SurfaceType QWindow::surfaceType() const
  QSurface::SurfaceType surfaceType() const override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQQuickWindowCall18 cuteCall = reinterpret_cast<CuteQQuickWindowCall18>(taken[18]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QSurface::SurfaceType>(cuteGiven);
    }
    return QWindow::surfaceType();
  }

  //  QSurfaceFormat QWindow::format() const
  QSurfaceFormat format() const override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQQuickWindowCall19 cuteCall = reinterpret_cast<CuteQQuickWindowCall19>(taken[19]);
      const QSurfaceFormat * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWindow::format();
  }

  //  QSize QWindow::size() const
  QSize size() const override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQQuickWindowCall20 cuteCall = reinterpret_cast<CuteQQuickWindowCall20>(taken[20]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWindow::size();
  }

  //  void QWindow::paintEvent(QPaintEvent *a0)
  void paintEvent(QPaintEvent *a0) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQQuickWindowCall21 cuteCall = reinterpret_cast<CuteQQuickWindowCall21>(taken[21]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::paintEvent(a0);
  }

  //  void QWindow::moveEvent(QMoveEvent *a0)
  void moveEvent(QMoveEvent *a0) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQQuickWindowCall22 cuteCall = reinterpret_cast<CuteQQuickWindowCall22>(taken[22]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::moveEvent(a0);
  }

  //  void QWindow::touchEvent(QTouchEvent *a0)
  void touchEvent(QTouchEvent *a0) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQQuickWindowCall23 cuteCall = reinterpret_cast<CuteQQuickWindowCall23>(taken[23]);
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
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQQuickWindowCall24 cuteCall = reinterpret_cast<CuteQQuickWindowCall24>(taken[24]);
      bool cuteGiven = cuteCall(this, &eventType, message, result, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWindow::nativeEvent(eventType, message, result);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQQuickWindowCall26 cuteCall = reinterpret_cast<CuteQQuickWindowCall26>(taken[26]);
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
      CuteQQuickWindowCall27 cuteCall = reinterpret_cast<CuteQQuickWindowCall27>(taken[27]);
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
      CuteQQuickWindowCall28 cuteCall = reinterpret_cast<CuteQQuickWindowCall28>(taken[28]);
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
      CuteQQuickWindowCall29 cuteCall = reinterpret_cast<CuteQQuickWindowCall29>(taken[29]);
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
      CuteQQuickWindowCall30 cuteCall = reinterpret_cast<CuteQQuickWindowCall30>(taken[30]);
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
      CuteQQuickWindowCall31 cuteCall = reinterpret_cast<CuteQQuickWindowCall31>(taken[31]);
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

  //  By hand on 2026-12-16: what QML adds to one object, as the
  //  property of 'Page { property int extra }', stands in front of
  //  the list of its class, as for every class moc wrote.
  const QMetaObject *metaObject() const override {
    if (cuteClassMeta && !QObject::d_ptr->metaObject)
      return cuteClassMeta;
    return QQuickWindow::metaObject();
  }
  //  The function reading and writing the properties of the list
  //  (cuteMetaProperty of cute_slot_object), handed over by
  //  ritual_cute_set_class_properties.
  bool (*cuteMetaProperty)(QObject *, const QMetaObject *,
                           QMetaObject::Call, int, void **) = nullptr;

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
    //  By hand on 2026-12-16: the function of the properties, and each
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
    return QQuickWindow::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQuickWindow::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK12QQuickWindow10metaObjectEv(
    const QQuickWindow *self) {
  return self->metaObject();
}

//  void *QQuickWindow::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN12QQuickWindow11qt_metacastEPKc(
    QQuickWindow *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickWindow::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN12QQuickWindow11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickWindow *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickWindow::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN12QQuickWindow2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickWindow::tr(s, c, n));
}



//  QQuickWindow::QQuickWindow(QWindow *parent)
extern "C" Q_DECL_EXPORT
QQuickWindow *ritual_ZN12QQuickWindowC1EP7QWindow(QWindow *parent) {
  return new CuteQQuickWindow(parent);
}

//  By hand on 2026-12-16 (the ledger's P128): an object of a class of
//  Python made in memory QML reserved for it, for a class of Python that
//  is a type of QML. It is to QML what Qt's own 'QQmlPrivate::
//  QQmlElement' is: as it goes, QML lets go of it first, by the function
//  'end' a ritual of QtQml hands over, and its memory is given back
//  without its size, as QML keeps more behind it.
class CutePlacedQQuickWindow final : public CuteQQuickWindow {
public:
  typedef void (*CuteEnd)(QObject *);
  explicit CutePlacedQQuickWindow(CuteEnd end)
      : CuteQQuickWindow(static_cast<QWindow *>(nullptr)), cuteEnd(end) {}
  ~CutePlacedQQuickWindow() override { cuteEnd(this); }
  static void operator delete(void *memory) { ::operator delete(memory); }
  static void operator delete(void *, void *) {}

private:
  CuteEnd cuteEnd;
};

//  How many bytes such an object takes. Where its QQmlParserStatus
//  begins is written to 'status': -1, as it has none.
extern "C" Q_DECL_EXPORT
int ritual_cute_placed_size_QQuickWindow(int *status) {
  *status = -1;
  return static_cast<int>(sizeof(CutePlacedQQuickWindow));
}

//  Makes one at 'memory' and gives its address.
extern "C" Q_DECL_EXPORT
QQuickWindow *ritual_cute_place_QQuickWindow(
    void *memory,
    void *end) {
  return new (memory) CutePlacedQQuickWindow(
      reinterpret_cast<CutePlacedQQuickWindow::CuteEnd>(end));
}

//  QQuickWindow::QQuickWindow(QQuickRenderControl *renderControl)
extern "C" Q_DECL_EXPORT
QQuickWindow *ritual_ZN12QQuickWindowC1EP19QQuickRenderControl(
    QQuickRenderControl *renderControl) {
  return new CuteQQuickWindow(renderControl);
}

//  QQuickWindow::~QQuickWindow()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQuickWindowD1Ev(QQuickWindow *self) {
  delete self;
}

//  QQuickItem *QQuickWindow::contentItem() const
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_ZNK12QQuickWindow11contentItemEv(
    const QQuickWindow *self) {
  return self->contentItem();
}

//  QQuickItem *QQuickWindow::activeFocusItem() const
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_ZNK12QQuickWindow15activeFocusItemEv(
    const QQuickWindow *self) {
  return self->activeFocusItem();
}

//  QObject *QQuickWindow::focusObject() const
extern "C" Q_DECL_EXPORT
QObject *ritual_ZNK12QQuickWindow11focusObjectEv(const QQuickWindow *self) {
  return self->focusObject();
}

//  QQuickItem *QQuickWindow::mouseGrabberItem() const
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_ZNK12QQuickWindow16mouseGrabberItemEv(
    const QQuickWindow *self) {
  return self->mouseGrabberItem();
}

//  QImage QQuickWindow::grabWindow()
extern "C" Q_DECL_EXPORT
QImage *ritual_ZN12QQuickWindow10grabWindowEv(QQuickWindow *self) {
  return new QImage(self->grabWindow());
}

//  void QQuickWindow::setRenderTarget(const QQuickRenderTarget &target)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQuickWindow15setRenderTargetERK18QQuickRenderTarget(
    QQuickWindow *self,
    const QQuickRenderTarget *target) {
  self->setRenderTarget(*target);
}

//  QQuickRenderTarget QQuickWindow::renderTarget() const
extern "C" Q_DECL_EXPORT
QQuickRenderTarget *ritual_ZNK12QQuickWindow12renderTargetEv(
    const QQuickWindow *self) {
  return new QQuickRenderTarget(self->renderTarget());
}

//  const GraphicsStateInfo &QQuickWindow::graphicsStateInfo()
extern "C" Q_DECL_EXPORT
QQuickWindow::GraphicsStateInfo *ritual_ZN12QQuickWindow17graphicsStateInfoEv(
    QQuickWindow *self) {
  return new QQuickWindow::GraphicsStateInfo(self->graphicsStateInfo());
}

//  void QQuickWindow::beginExternalCommands()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQuickWindow21beginExternalCommandsEv(QQuickWindow *self) {
  self->beginExternalCommands();
}

//  void QQuickWindow::endExternalCommands()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQuickWindow19endExternalCommandsEv(QQuickWindow *self) {
  self->endExternalCommands();
}

//  QQmlIncubationController *QQuickWindow::incubationController() const
extern "C" Q_DECL_EXPORT
QQmlIncubationController *ritual_ZNK12QQuickWindow20incubationControllerEv(
    const QQuickWindow *self) {
  return self->incubationController();
}

#if QT_CONFIG(accessibility)
//  QAccessibleInterface *QQuickWindow::accessibleRoot() const
extern "C" Q_DECL_EXPORT
QAccessibleInterface *ritual_ZNK12QQuickWindow14accessibleRootEv(
    const QQuickWindow *self) {
  return self->accessibleRoot();
}
#endif  // QT_CONFIG(accessibility)

//  QSGTexture *QQuickWindow::createTextureFromImage(const QImage &image)
//      const
extern "C" Q_DECL_EXPORT
QSGTexture *ritual_ZNK12QQuickWindow22createTextureFromImageERK6QImage(
    const QQuickWindow *self,
    const QImage *image) {
  return self->createTextureFromImage(*image);
}

//  QSGTexture *QQuickWindow::createTextureFromImage(const QImage &image,
//      CreateTextureOptions options) const
extern "C" Q_DECL_EXPORT
QSGTexture *ritual_ZNK12QQuickWindow22createTextureFromImageERK6QImage6QFlagsINS_19CreateTextureOptionEE(
    const QQuickWindow *self,
    const QImage *image,
    int options) {
  return self->createTextureFromImage(
      *image,
      QFlags<QQuickWindow::CreateTextureOption>::fromInt(options));
}


//  void QQuickWindow::setColor(const QColor &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQuickWindow8setColorERK6QColor(
    QQuickWindow *self,
    const QColor *color) {
  self->setColor(*color);
}

//  QColor QQuickWindow::color() const
extern "C" Q_DECL_EXPORT
QColor *ritual_ZNK12QQuickWindow5colorEv(const QQuickWindow *self) {
  return new QColor(self->color());
}

//  bool QQuickWindow::hasDefaultAlphaBuffer()
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QQuickWindow21hasDefaultAlphaBufferEv() {
  return QQuickWindow::hasDefaultAlphaBuffer();
}

//  void QQuickWindow::setDefaultAlphaBuffer(bool useAlpha)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQuickWindow21setDefaultAlphaBufferEb(bool useAlpha) {
  QQuickWindow::setDefaultAlphaBuffer(useAlpha);
}

//  void QQuickWindow::setPersistentGraphics(bool persistent)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQuickWindow21setPersistentGraphicsEb(
    QQuickWindow *self,
    bool persistent) {
  self->setPersistentGraphics(persistent);
}

//  bool QQuickWindow::isPersistentGraphics() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QQuickWindow20isPersistentGraphicsEv(
    const QQuickWindow *self) {
  return self->isPersistentGraphics();
}

//  void QQuickWindow::setPersistentSceneGraph(bool persistent)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQuickWindow23setPersistentSceneGraphEb(
    QQuickWindow *self,
    bool persistent) {
  self->setPersistentSceneGraph(persistent);
}

//  bool QQuickWindow::isPersistentSceneGraph() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QQuickWindow22isPersistentSceneGraphEv(
    const QQuickWindow *self) {
  return self->isPersistentSceneGraph();
}

//  bool QQuickWindow::isSceneGraphInitialized() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QQuickWindow23isSceneGraphInitializedEv(
    const QQuickWindow *self) {
  return self->isSceneGraphInitialized();
}

//  void QQuickWindow::scheduleRenderJob(QRunnable *job, RenderStage
//      schedule)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQuickWindow17scheduleRenderJobEP9QRunnableNS_11RenderStageE(
    QQuickWindow *self,
    QRunnable *job,
    QQuickWindow::RenderStage schedule) {
  self->scheduleRenderJob(job, schedule);
}

//  qreal QQuickWindow::effectiveDevicePixelRatio() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK12QQuickWindow25effectiveDevicePixelRatioEv(
    const QQuickWindow *self) {
  return self->effectiveDevicePixelRatio();
}

//  QSGRendererInterface *QQuickWindow::rendererInterface() const
extern "C" Q_DECL_EXPORT
QSGRendererInterface *ritual_ZNK12QQuickWindow17rendererInterfaceEv(
    const QQuickWindow *self) {
  return self->rendererInterface();
}

//  void QQuickWindow::setGraphicsApi(QSGRendererInterface::GraphicsApi api)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQuickWindow14setGraphicsApiEN20QSGRendererInterface11GraphicsApiE(
    QSGRendererInterface::GraphicsApi api) {
  QQuickWindow::setGraphicsApi(api);
}

//  QSGRendererInterface::GraphicsApi QQuickWindow::graphicsApi()
extern "C" Q_DECL_EXPORT
QSGRendererInterface::GraphicsApi ritual_ZN12QQuickWindow11graphicsApiEv() {
  return QQuickWindow::graphicsApi();
}

//  void QQuickWindow::setSceneGraphBackend(const QString &backend)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQuickWindow20setSceneGraphBackendERK7QString(
    const QString *backend) {
  QQuickWindow::setSceneGraphBackend(*backend);
}

//  QString QQuickWindow::sceneGraphBackend()
extern "C" Q_DECL_EXPORT
QString *ritual_ZN12QQuickWindow17sceneGraphBackendEv() {
  return new QString(QQuickWindow::sceneGraphBackend());
}

//  void QQuickWindow::setGraphicsDevice(const QQuickGraphicsDevice &device)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQuickWindow17setGraphicsDeviceERK20QQuickGraphicsDevice(
    QQuickWindow *self,
    const QQuickGraphicsDevice *device) {
  self->setGraphicsDevice(*device);
}

//  QQuickGraphicsDevice QQuickWindow::graphicsDevice() const
extern "C" Q_DECL_EXPORT
QQuickGraphicsDevice *ritual_ZNK12QQuickWindow14graphicsDeviceEv(
    const QQuickWindow *self) {
  return new QQuickGraphicsDevice(self->graphicsDevice());
}

//  void QQuickWindow::setGraphicsConfiguration(const
//      QQuickGraphicsConfiguration &config)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQuickWindow24setGraphicsConfigurationERK27QQuickGraphicsConfiguration(
    QQuickWindow *self,
    const QQuickGraphicsConfiguration *config) {
  self->setGraphicsConfiguration(*config);
}

//  QQuickGraphicsConfiguration QQuickWindow::graphicsConfiguration() const
extern "C" Q_DECL_EXPORT
QQuickGraphicsConfiguration *ritual_ZNK12QQuickWindow21graphicsConfigurationEv(
    const QQuickWindow *self) {
  return new QQuickGraphicsConfiguration(self->graphicsConfiguration());
}

//  QSGRectangleNode *QQuickWindow::createRectangleNode() const
extern "C" Q_DECL_EXPORT
QSGRectangleNode *ritual_ZNK12QQuickWindow19createRectangleNodeEv(
    const QQuickWindow *self) {
  return self->createRectangleNode();
}

//  QSGImageNode *QQuickWindow::createImageNode() const
extern "C" Q_DECL_EXPORT
QSGImageNode *ritual_ZNK12QQuickWindow15createImageNodeEv(
    const QQuickWindow *self) {
  return self->createImageNode();
}

//  QSGNinePatchNode *QQuickWindow::createNinePatchNode() const
extern "C" Q_DECL_EXPORT
QSGNinePatchNode *ritual_ZNK12QQuickWindow19createNinePatchNodeEv(
    const QQuickWindow *self) {
  return self->createNinePatchNode();
}

//  QSGTextNode *QQuickWindow::createTextNode() const
extern "C" Q_DECL_EXPORT
QSGTextNode *ritual_ZNK12QQuickWindow14createTextNodeEv(
    const QQuickWindow *self) {
  return self->createTextNode();
}

//  TextRenderType QQuickWindow::textRenderType()
extern "C" Q_DECL_EXPORT
QQuickWindow::TextRenderType ritual_ZN12QQuickWindow14textRenderTypeEv() {
  return QQuickWindow::textRenderType();
}

//  void QQuickWindow::setTextRenderType(TextRenderType renderType)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQuickWindow17setTextRenderTypeENS_14TextRenderTypeE(
    QQuickWindow::TextRenderType renderType) {
  QQuickWindow::setTextRenderType(renderType);
}



//  void QQuickWindow::frameSwapped()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQuickWindow12frameSwappedEv(QQuickWindow *self) {
  self->frameSwapped();
}

//  void QQuickWindow::sceneGraphInitialized()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQuickWindow21sceneGraphInitializedEv(QQuickWindow *self) {
  self->sceneGraphInitialized();
}

//  void QQuickWindow::sceneGraphInvalidated()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQuickWindow21sceneGraphInvalidatedEv(QQuickWindow *self) {
  self->sceneGraphInvalidated();
}

//  void QQuickWindow::beforeSynchronizing()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQuickWindow19beforeSynchronizingEv(QQuickWindow *self) {
  self->beforeSynchronizing();
}

//  void QQuickWindow::afterSynchronizing()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQuickWindow18afterSynchronizingEv(QQuickWindow *self) {
  self->afterSynchronizing();
}

//  void QQuickWindow::beforeRendering()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQuickWindow15beforeRenderingEv(QQuickWindow *self) {
  self->beforeRendering();
}

//  void QQuickWindow::afterRendering()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQuickWindow14afterRenderingEv(QQuickWindow *self) {
  self->afterRendering();
}

//  void QQuickWindow::afterAnimating()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQuickWindow14afterAnimatingEv(QQuickWindow *self) {
  self->afterAnimating();
}

//  void QQuickWindow::sceneGraphAboutToStop()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQuickWindow21sceneGraphAboutToStopEv(QQuickWindow *self) {
  self->sceneGraphAboutToStop();
}


//  void QQuickWindow::colorChanged(const QColor &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQuickWindow12colorChangedERK6QColor(
    QQuickWindow *self,
    const QColor *a0) {
  self->colorChanged(*a0);
}

//  void QQuickWindow::activeFocusItemChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQuickWindow22activeFocusItemChangedEv(QQuickWindow *self) {
  self->activeFocusItemChanged();
}

//  void QQuickWindow::sceneGraphError(QQuickWindow::SceneGraphError error,
//      const QString &message)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQuickWindow15sceneGraphErrorENS_15SceneGraphErrorERK7QString(
    QQuickWindow *self,
    QQuickWindow::SceneGraphError error,
    const QString *message) {
  self->sceneGraphError(error, *message);
}

//  void QQuickWindow::beforeRenderPassRecording()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQuickWindow25beforeRenderPassRecordingEv(
    QQuickWindow *self) {
  self->beforeRenderPassRecording();
}

//  void QQuickWindow::afterRenderPassRecording()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQuickWindow24afterRenderPassRecordingEv(
    QQuickWindow *self) {
  self->afterRenderPassRecording();
}

//  void QQuickWindow::paletteChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQuickWindow14paletteChangedEv(QQuickWindow *self) {
  self->paletteChanged();
}

//  void QQuickWindow::paletteCreated()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQuickWindow14paletteCreatedEv(QQuickWindow *self) {
  self->paletteCreated();
}

//  void QQuickWindow::beforeFrameBegin()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQuickWindow16beforeFrameBeginEv(QQuickWindow *self) {
  self->beforeFrameBegin();
}

//  void QQuickWindow::afterFrameEnd()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQuickWindow13afterFrameEndEv(QQuickWindow *self) {
  self->afterFrameEnd();
}

//  void QQuickWindow::devicePixelRatioChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQuickWindow23devicePixelRatioChangedEv(QQuickWindow *self) {
  self->devicePixelRatioChanged();
}

//  void QQuickWindow::update()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQuickWindow6updateEv(QQuickWindow *self) {
  self->update();
}

//  void QQuickWindow::releaseResources()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQuickWindow16releaseResourcesEv(QQuickWindow *self) {
  self->releaseResources();
}



//  void QQuickWindow::exposeEvent(QExposeEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQuickWindow11exposeEventEP12QExposeEvent(
    QQuickWindow *self,
    QExposeEvent *a0) {
  self->exposeEvent(a0);
}

//  void QQuickWindow::resizeEvent(QResizeEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQuickWindow11resizeEventEP12QResizeEvent(
    QQuickWindow *self,
    QResizeEvent *a0) {
  self->resizeEvent(a0);
}

//  void QQuickWindow::showEvent(QShowEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQuickWindow9showEventEP10QShowEvent(
    QQuickWindow *self,
    QShowEvent *a0) {
  self->showEvent(a0);
}

//  void QQuickWindow::hideEvent(QHideEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQuickWindow9hideEventEP10QHideEvent(
    QQuickWindow *self,
    QHideEvent *a0) {
  self->hideEvent(a0);
}

//  void QQuickWindow::closeEvent(QCloseEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQuickWindow10closeEventEP11QCloseEvent(
    QQuickWindow *self,
    QCloseEvent *a0) {
  self->closeEvent(a0);
}

//  void QQuickWindow::focusInEvent(QFocusEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQuickWindow12focusInEventEP11QFocusEvent(
    QQuickWindow *self,
    QFocusEvent *a0) {
  self->focusInEvent(a0);
}

//  void QQuickWindow::focusOutEvent(QFocusEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQuickWindow13focusOutEventEP11QFocusEvent(
    QQuickWindow *self,
    QFocusEvent *a0) {
  self->focusOutEvent(a0);
}

//  bool QQuickWindow::event(QEvent *a0)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QQuickWindow5eventEP6QEvent(QQuickWindow *self, QEvent *a0) {
  return self->event(a0);
}

//  void QQuickWindow::keyPressEvent(QKeyEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQuickWindow13keyPressEventEP9QKeyEvent(
    QQuickWindow *self,
    QKeyEvent *a0) {
  self->keyPressEvent(a0);
}

//  void QQuickWindow::keyReleaseEvent(QKeyEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQuickWindow15keyReleaseEventEP9QKeyEvent(
    QQuickWindow *self,
    QKeyEvent *a0) {
  self->keyReleaseEvent(a0);
}

//  void QQuickWindow::mousePressEvent(QMouseEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQuickWindow15mousePressEventEP11QMouseEvent(
    QQuickWindow *self,
    QMouseEvent *a0) {
  self->mousePressEvent(a0);
}

//  void QQuickWindow::mouseReleaseEvent(QMouseEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQuickWindow17mouseReleaseEventEP11QMouseEvent(
    QQuickWindow *self,
    QMouseEvent *a0) {
  self->mouseReleaseEvent(a0);
}

//  void QQuickWindow::mouseDoubleClickEvent(QMouseEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQuickWindow21mouseDoubleClickEventEP11QMouseEvent(
    QQuickWindow *self,
    QMouseEvent *a0) {
  self->mouseDoubleClickEvent(a0);
}

//  void QQuickWindow::mouseMoveEvent(QMouseEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQuickWindow14mouseMoveEventEP11QMouseEvent(
    QQuickWindow *self,
    QMouseEvent *a0) {
  self->mouseMoveEvent(a0);
}

#if QT_CONFIG(wheelevent)
//  void QQuickWindow::wheelEvent(QWheelEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQuickWindow10wheelEventEP11QWheelEvent(
    QQuickWindow *self,
    QWheelEvent *a0) {
  self->wheelEvent(a0);
}
#endif  // QT_CONFIG(wheelevent)

#if QT_CONFIG(tabletevent)
//  void QQuickWindow::tabletEvent(QTabletEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQuickWindow11tabletEventEP12QTabletEvent(
    QQuickWindow *self,
    QTabletEvent *a0) {
  self->tabletEvent(a0);
}
#endif  // QT_CONFIG(tabletevent)








#if !defined(QT_NO_DEBUG_STREAM)
//  QQmlInfo operator<<(QQmlInfo info, const QQuickWindow *window)
extern "C" Q_DECL_EXPORT
QQmlInfo *ritual_Zls8QQmlInfoPK12QQuickWindow(
    const QQmlInfo *info,
    const QQuickWindow *window) {
  return new QQmlInfo(operator<<(*info, window));
}
#endif  // !defined(QT_NO_DEBUG_STREAM)

//  a Python function taken by a CuteQQuickWindow, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickWindow(
    QQuickWindow *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickWindow *>(self)->take(key, call);
}

//  the method list moc wrote for QQuickWindow, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQuickWindow() {
  return &QQuickWindow::staticMetaObject;
}

//  QObject *QQuickWindow::focusObject() const
extern "C" Q_DECL_EXPORT
QObject *ritual_own_ZNK12QQuickWindow11focusObjectEv(
    const QQuickWindow *self) {
  return self->QQuickWindow::focusObject();
}

#if QT_CONFIG(accessibility)
//  QAccessibleInterface *QQuickWindow::accessibleRoot() const
extern "C" Q_DECL_EXPORT
QAccessibleInterface *ritual_own_ZNK12QQuickWindow14accessibleRootEv(
    const QQuickWindow *self) {
  return self->QQuickWindow::accessibleRoot();
}
#endif  // QT_CONFIG(accessibility)

//  void QQuickWindow::exposeEvent(QExposeEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN12QQuickWindow11exposeEventEP12QExposeEvent(
    QQuickWindow *self,
    QExposeEvent *a0) {
  static_cast<OwnQQuickWindow *>(self)->OwnQQuickWindow::exposeEvent(a0);
}

//  void QQuickWindow::resizeEvent(QResizeEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN12QQuickWindow11resizeEventEP12QResizeEvent(
    QQuickWindow *self,
    QResizeEvent *a0) {
  static_cast<OwnQQuickWindow *>(self)->OwnQQuickWindow::resizeEvent(a0);
}

//  void QQuickWindow::showEvent(QShowEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN12QQuickWindow9showEventEP10QShowEvent(
    QQuickWindow *self,
    QShowEvent *a0) {
  static_cast<OwnQQuickWindow *>(self)->OwnQQuickWindow::showEvent(a0);
}

//  void QQuickWindow::hideEvent(QHideEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN12QQuickWindow9hideEventEP10QHideEvent(
    QQuickWindow *self,
    QHideEvent *a0) {
  static_cast<OwnQQuickWindow *>(self)->OwnQQuickWindow::hideEvent(a0);
}

//  void QQuickWindow::closeEvent(QCloseEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN12QQuickWindow10closeEventEP11QCloseEvent(
    QQuickWindow *self,
    QCloseEvent *a0) {
  static_cast<OwnQQuickWindow *>(self)->OwnQQuickWindow::closeEvent(a0);
}

//  void QQuickWindow::focusInEvent(QFocusEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN12QQuickWindow12focusInEventEP11QFocusEvent(
    QQuickWindow *self,
    QFocusEvent *a0) {
  static_cast<OwnQQuickWindow *>(self)->OwnQQuickWindow::focusInEvent(a0);
}

//  void QQuickWindow::focusOutEvent(QFocusEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN12QQuickWindow13focusOutEventEP11QFocusEvent(
    QQuickWindow *self,
    QFocusEvent *a0) {
  static_cast<OwnQQuickWindow *>(self)->OwnQQuickWindow::focusOutEvent(a0);
}

//  bool QQuickWindow::event(QEvent *a0)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN12QQuickWindow5eventEP6QEvent(
    QQuickWindow *self,
    QEvent *a0) {
  return static_cast<OwnQQuickWindow *>(self)->OwnQQuickWindow::event(a0);
}

//  void QQuickWindow::keyPressEvent(QKeyEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN12QQuickWindow13keyPressEventEP9QKeyEvent(
    QQuickWindow *self,
    QKeyEvent *a0) {
  static_cast<OwnQQuickWindow *>(self)->OwnQQuickWindow::keyPressEvent(a0);
}

//  void QQuickWindow::keyReleaseEvent(QKeyEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN12QQuickWindow15keyReleaseEventEP9QKeyEvent(
    QQuickWindow *self,
    QKeyEvent *a0) {
  static_cast<OwnQQuickWindow *>(self)->OwnQQuickWindow::keyReleaseEvent(a0);
}

//  void QQuickWindow::mousePressEvent(QMouseEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN12QQuickWindow15mousePressEventEP11QMouseEvent(
    QQuickWindow *self,
    QMouseEvent *a0) {
  static_cast<OwnQQuickWindow *>(self)->OwnQQuickWindow::mousePressEvent(a0);
}

//  void QQuickWindow::mouseReleaseEvent(QMouseEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN12QQuickWindow17mouseReleaseEventEP11QMouseEvent(
    QQuickWindow *self,
    QMouseEvent *a0) {
  static_cast<OwnQQuickWindow *>(self)->OwnQQuickWindow::mouseReleaseEvent(
      a0);
}

//  void QQuickWindow::mouseDoubleClickEvent(QMouseEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN12QQuickWindow21mouseDoubleClickEventEP11QMouseEvent(
    QQuickWindow *self,
    QMouseEvent *a0) {
  static_cast<OwnQQuickWindow *>(self)->OwnQQuickWindow::mouseDoubleClickEvent(
      a0);
}

//  void QQuickWindow::mouseMoveEvent(QMouseEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN12QQuickWindow14mouseMoveEventEP11QMouseEvent(
    QQuickWindow *self,
    QMouseEvent *a0) {
  static_cast<OwnQQuickWindow *>(self)->OwnQQuickWindow::mouseMoveEvent(a0);
}

#if QT_CONFIG(wheelevent)
//  void QQuickWindow::wheelEvent(QWheelEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN12QQuickWindow10wheelEventEP11QWheelEvent(
    QQuickWindow *self,
    QWheelEvent *a0) {
  static_cast<OwnQQuickWindow *>(self)->OwnQQuickWindow::wheelEvent(a0);
}
#endif  // QT_CONFIG(wheelevent)

#if QT_CONFIG(tabletevent)
//  void QQuickWindow::tabletEvent(QTabletEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN12QQuickWindow11tabletEventEP12QTabletEvent(
    QQuickWindow *self,
    QTabletEvent *a0) {
  static_cast<OwnQQuickWindow *>(self)->OwnQQuickWindow::tabletEvent(a0);
}
#endif  // QT_CONFIG(tabletevent)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSet<QQuickWindow *>::QSet()
extern "C" Q_DECL_EXPORT
QSet<QQuickWindow *> *ritual_qset_make_QQuickWindow_ptr() {
  return new QSet<QQuickWindow *>();
}

//  void QSet<QQuickWindow *>::insert(const QQuickWindow * &value)
extern "C" Q_DECL_EXPORT
void ritual_qset_add_QQuickWindow_ptr(
    QSet<QQuickWindow *> *self,
    QQuickWindow *element) {
  self->insert(element);
}

//  qsizetype QSet<QQuickWindow *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_qset_size_QQuickWindow_ptr(
    const QSet<QQuickWindow *> *self) {
  return self->size();
}

//  const QQuickWindow * &QSet<QQuickWindow *>::const_iterator::operator*()
//      const
extern "C" Q_DECL_EXPORT
QQuickWindow *ritual_qset_at_QQuickWindow_ptr(
    const QSet<QQuickWindow *> *self,
    long long index) {
  return *std::next(self->cbegin(), index);
}

//  QSet<QQuickWindow *>::~QSet()
extern "C" Q_DECL_EXPORT
void ritual_qset_drop_QQuickWindow_ptr(QSet<QQuickWindow *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>

//  QHash<QQuickWindow *, QBackingStore *>: QHash<QQuickWindow *,
//      QBackingStore *>()
extern "C" Q_DECL_EXPORT
QHash<QQuickWindow *, QBackingStore *> *ritual_map_make_QHash_QQuickWindow_ptr_QBackingStore_ptr() {
  return new QHash<QQuickWindow *, QBackingStore *>();
}

//  QHash<QQuickWindow *, QBackingStore *>: insert(const Key &key, const T
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QQuickWindow_ptr_QBackingStore_ptr(
    QHash<QQuickWindow *, QBackingStore *> *self,
    QQuickWindow *key,
    QBackingStore *value) {
  self->insert(key, value);
}

//  QHash<QQuickWindow *, QBackingStore *>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QQuickWindow_ptr_QBackingStore_ptr(
    const QHash<QQuickWindow *, QBackingStore *> *self) {
  return self->size();
}

//  QHash<QQuickWindow *, QBackingStore *>: the key at a place
extern "C" Q_DECL_EXPORT
QQuickWindow *ritual_map_key_QHash_QQuickWindow_ptr_QBackingStore_ptr(
    const QHash<QQuickWindow *, QBackingStore *> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<QQuickWindow *, QBackingStore *>: the value at a place
extern "C" Q_DECL_EXPORT
QBackingStore *ritual_map_value_QHash_QQuickWindow_ptr_QBackingStore_ptr(
    const QHash<QQuickWindow *, QBackingStore *> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QHash<QQuickWindow *, QBackingStore *>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QQuickWindow_ptr_QBackingStore_ptr(
    const QHash<QQuickWindow *, QBackingStore *> *self,
    QQuickWindow *key) {
  return self->contains(key);
}

//  QHash<QQuickWindow *, QBackingStore *>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QBackingStore *ritual_map_get_QHash_QQuickWindow_ptr_QBackingStore_ptr(
    const QHash<QQuickWindow *, QBackingStore *> *self,
    QQuickWindow *key) {
  return self->value(key);
}

//  QHash<QQuickWindow *, QBackingStore *>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QQuickWindow_ptr_QBackingStore_ptr(
    QHash<QQuickWindow *, QBackingStore *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSet<QQuickWindow *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_qset_meta_type_QQuickWindow_ptr() {
  return new QMetaType(QMetaType::fromType<QSet<QQuickWindow *>>());
}

//  the QMetaSequence of QSet<QQuickWindow *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_qset_meta_sequence_QQuickWindow_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QSet<QQuickWindow *>>());
}

//  the QMetaAssociation of QSet<QQuickWindow *>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_qset_meta_association_QQuickWindow_ptr() {
  return new QMetaAssociation(
      QMetaAssociation::fromContainer<QSet<QQuickWindow *>>());
}

//  the QMetaType of QHash<QQuickWindow *, QBackingStore *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QQuickWindow_ptr_QBackingStore_ptr() {
  return new QMetaType(QMetaType::fromType<QHash<QQuickWindow *, QBackingStore *>>());
}

//  the QMetaAssociation of QHash<QQuickWindow *, QBackingStore *>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QQuickWindow_ptr_QBackingStore_ptr() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QQuickWindow *, QBackingStore *>>());
}

//  QRhi *QQuickWindow::rhi() const
//  Added by hand on 2026-12-14: QRhi is an eldritch class, which Qt hands
//  out here.
extern "C" Q_DECL_EXPORT
QRhi *ritual_cute_quick_window_rhi(const QQuickWindow *self) {
  return self->rhi();
}

//  QSGTexture *QQuickWindow::createTextureFromRhiTexture(QRhiTexture
//      *texture, CreateTextureOptions options) const
//  Added by hand on 2026-12-14: QRhiTexture is an eldritch class, which Qt
//  takes here.
extern "C" Q_DECL_EXPORT
QSGTexture *ritual_cute_quick_window_create_texture_from_rhi_texture(
    const QQuickWindow *self,
    QRhiTexture *texture,
    int options) {
  return self->createTextureFromRhiTexture(
      texture,
      QFlags<QQuickWindow::CreateTextureOption>::fromInt(options));
}

//  QRhiSwapChain *QQuickWindow::swapChain() const
//  Added by hand on 2026-12-15: QRhiSwapChain is an eldritch class, which
//  Qt hands out here.
extern "C" Q_DECL_EXPORT
QRhiSwapChain *ritual_cute_quick_window_swap_chain(
    const QQuickWindow *self) {
  return self->swapChain();
}

//  void QQuickWindow::closing(QQuickCloseEvent *close)
//  Added by hand on 2026-12-15: QQuickCloseEvent is an eldritch class,
//  which Qt hands out here.
extern "C" Q_DECL_EXPORT
void ritual_cute_quick_window_closing(
    QQuickWindow *self,
    QQuickCloseEvent *close) {
  self->closing(close);
}

//  An address of a QQuickWindow and its QMetaType, with the operator Qt
//      writes one into a QDebug by: QMetaType knows none for an address
//      itself. By hand on 2026-12-26 (the ledger's P343).
struct CuteSaidQQuickWindow {
  QQuickWindow *one;
};

QDebug operator<<(QDebug debug, const CuteSaidQQuickWindow &said) {
  return debug << said.one;
}

extern "C" Q_DECL_EXPORT
QMetaType *ritual_address_type_QQuickWindow() {
  return new QMetaType(QMetaType::fromType<CuteSaidQQuickWindow>());
}
