//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DExtras/qt3dwindow.h, Qt 6.12.0. Changes made here are lost, save
//  'cuteMayDraw', written by hand on 2026-12-24 (the ledger's P260), and
//  'setRootEntity', written by hand on 2026-12-24, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. Edited by hand on 2026-12-24 (the ledger's
//  P261): the Cute++ class has a destructor, which lets no window be made
//  while one goes.
#include <QtCore/qhash.h>
#include <QtCore/qobject.h>
#include <QtGui/qtguiglobal.h>
#include <Qt3DExtras/qt3dwindow.h>
#include <QtCore/qstring.h>
#include <QtGui/qsurfaceformat.h>
#include <QtCore/qsize.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Qt starts Qt 3D as the window is shown first, whoever shows it, without a
//  look whether there is anything to draw by, and ended the program where
//  there is not. Python is asked before, and raises what is missing.
static bool (*cuteMayDraw)() = nullptr;
//  And 'cuteBringIntoScene' of cute_drawing.cpp, called as it has started.
static void (*cuteBring)(void *) = nullptr;

extern "C" Q_DECL_EXPORT
void ritual_cute_3d_window_ask(void *ask, void *bring) {
  cuteMayDraw = reinterpret_cast<bool (*)()>(ask);
  cuteBring = reinterpret_cast<void (*)(void *)>(bring);
}

//  Only a class built on Qt3DExtras::Qt3DWindow may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQt3DExtras_Qt3DWindow : Qt3DExtras::Qt3DWindow {
  using Qt3DExtras::Qt3DWindow::showEvent;
  using Qt3DExtras::Qt3DWindow::resizeEvent;
  using Qt3DExtras::Qt3DWindow::event;
};

//  A Qt3DExtras::Qt3DWindow that Python can take functions over in. Every Qt3DExtras::Qt3DWindow
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DExtras_Qt3DWindowCall0)(const void *, QShowEvent *, int *);
typedef void (*CuteQt3DExtras_Qt3DWindowCall1)(const void *, QResizeEvent *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DExtras_Qt3DWindowCall2)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
typedef int (*CuteQt3DExtras_Qt3DWindowCall3)(const void *, int *);
typedef const QSurfaceFormat * (*CuteQt3DExtras_Qt3DWindowCall4)(const void *, int *);
typedef const QSize * (*CuteQt3DExtras_Qt3DWindowCall5)(const void *, int *);
typedef void * (*CuteQt3DExtras_Qt3DWindowCall6)(const void *, int *);
typedef void * (*CuteQt3DExtras_Qt3DWindowCall7)(const void *, int *);
typedef void (*CuteQt3DExtras_Qt3DWindowCall8)(const void *, QExposeEvent *, int *);
typedef void (*CuteQt3DExtras_Qt3DWindowCall9)(const void *, QPaintEvent *, int *);
typedef void (*CuteQt3DExtras_Qt3DWindowCall10)(const void *, QMoveEvent *, int *);
typedef void (*CuteQt3DExtras_Qt3DWindowCall11)(const void *, QFocusEvent *, int *);
typedef void (*CuteQt3DExtras_Qt3DWindowCall12)(const void *, QFocusEvent *, int *);
typedef void (*CuteQt3DExtras_Qt3DWindowCall13)(const void *, QHideEvent *, int *);
typedef void (*CuteQt3DExtras_Qt3DWindowCall14)(const void *, QCloseEvent *, int *);
typedef void (*CuteQt3DExtras_Qt3DWindowCall15)(const void *, QKeyEvent *, int *);
typedef void (*CuteQt3DExtras_Qt3DWindowCall16)(const void *, QKeyEvent *, int *);
typedef void (*CuteQt3DExtras_Qt3DWindowCall17)(const void *, QMouseEvent *, int *);
typedef void (*CuteQt3DExtras_Qt3DWindowCall18)(const void *, QMouseEvent *, int *);
typedef void (*CuteQt3DExtras_Qt3DWindowCall19)(const void *, QMouseEvent *, int *);
typedef void (*CuteQt3DExtras_Qt3DWindowCall20)(const void *, QMouseEvent *, int *);
#if QT_CONFIG(wheelevent)
typedef void (*CuteQt3DExtras_Qt3DWindowCall21)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(wheelevent)
typedef void (*CuteQt3DExtras_Qt3DWindowCall22)(const void *, QTouchEvent *, int *);
#if QT_CONFIG(tabletevent)
typedef void (*CuteQt3DExtras_Qt3DWindowCall23)(const void *, QTabletEvent *, int *);
#endif  // QT_CONFIG(tabletevent)
typedef bool (*CuteQt3DExtras_Qt3DWindowCall24)(const void *, const QByteArray *, void *, qintptr *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DExtras_Qt3DWindowCall25)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DExtras_Qt3DWindowCall26)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DExtras_Qt3DWindowCall27)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DExtras_Qt3DWindowCall28)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DExtras_Qt3DWindowCall29)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DExtras_Qt3DWindowCall30)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQt3DExtras_Qt3DWindow : public Qt3DExtras::Qt3DWindow {
public:
  using Qt3DExtras::Qt3DWindow::Qt3DWindow;

  //  By hand on 2026-12-24 (the ledger's P261): a window shown inside of one
  //  that is not there yet is made as that one is. Qt's destructor takes it
  //  out of that one, and made it then, for an object half gone.
  ~CuteQt3DExtras_Qt3DWindow() override {
    if (handle() || !isVisible()) return;
    const QSignalBlocker quiet(this);
    setVisible(false);
  }

  void *taken[31] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN7QWindow9showEventEP10QShowEvent")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow11resizeEventEP12QResizeEvent")) {
      taken[1] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZNK8QSurface11surfaceTypeEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSurface6formatEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSurface4sizeEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWindow14accessibleRootEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWindow11focusObjectEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow11exposeEventEP12QExposeEvent")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWindow10paintEventEP11QPaintEvent")) {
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
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[25] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[26] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[27] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[28] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[29] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[30] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  void Qt3DExtras::Qt3DWindow::showEvent(QShowEvent *e)
  void showEvent(QShowEvent *e) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQt3DExtras_Qt3DWindowCall0 cuteCall = reinterpret_cast<CuteQt3DExtras_Qt3DWindowCall0>(taken[0]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    if (cuteMayDraw && !cuteMayDraw()) return;
    Qt3DExtras::Qt3DWindow::showEvent(e);
    if (cuteBring) cuteBring(renderSettings());
  }

  //  void Qt3DExtras::Qt3DWindow::resizeEvent(QResizeEvent *a0)
  void resizeEvent(QResizeEvent *a0) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQt3DExtras_Qt3DWindowCall1 cuteCall = reinterpret_cast<CuteQt3DExtras_Qt3DWindowCall1>(taken[1]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    Qt3DExtras::Qt3DWindow::resizeEvent(a0);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool Qt3DExtras::Qt3DWindow::event(QEvent *e)
  bool event(QEvent *e) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQt3DExtras_Qt3DWindowCall2 cuteCall = reinterpret_cast<CuteQt3DExtras_Qt3DWindowCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return Qt3DExtras::Qt3DWindow::event(e);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  SurfaceType QWindow::surfaceType() const
  QSurface::SurfaceType surfaceType() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQt3DExtras_Qt3DWindowCall3 cuteCall = reinterpret_cast<CuteQt3DExtras_Qt3DWindowCall3>(taken[3]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QSurface::SurfaceType>(cuteGiven);
    }
    return QWindow::surfaceType();
  }

  //  QSurfaceFormat QWindow::format() const
  QSurfaceFormat format() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQt3DExtras_Qt3DWindowCall4 cuteCall = reinterpret_cast<CuteQt3DExtras_Qt3DWindowCall4>(taken[4]);
      const QSurfaceFormat * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWindow::format();
  }

  //  QSize QWindow::size() const
  QSize size() const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQt3DExtras_Qt3DWindowCall5 cuteCall = reinterpret_cast<CuteQt3DExtras_Qt3DWindowCall5>(taken[5]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWindow::size();
  }

  //  QAccessibleInterface *QWindow::accessibleRoot() const
  QAccessibleInterface *accessibleRoot() const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQt3DExtras_Qt3DWindowCall6 cuteCall = reinterpret_cast<CuteQt3DExtras_Qt3DWindowCall6>(taken[6]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QWindow::accessibleRoot();
  }

  //  QObject *QWindow::focusObject() const
  QObject *focusObject() const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQt3DExtras_Qt3DWindowCall7 cuteCall = reinterpret_cast<CuteQt3DExtras_Qt3DWindowCall7>(taken[7]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QObject *>(cuteGiven);
    }
    return QWindow::focusObject();
  }

  //  void QWindow::exposeEvent(QExposeEvent *a0)
  void exposeEvent(QExposeEvent *a0) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQt3DExtras_Qt3DWindowCall8 cuteCall = reinterpret_cast<CuteQt3DExtras_Qt3DWindowCall8>(taken[8]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::exposeEvent(a0);
  }

  //  void QWindow::paintEvent(QPaintEvent *a0)
  void paintEvent(QPaintEvent *a0) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQt3DExtras_Qt3DWindowCall9 cuteCall = reinterpret_cast<CuteQt3DExtras_Qt3DWindowCall9>(taken[9]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::paintEvent(a0);
  }

  //  void QWindow::moveEvent(QMoveEvent *a0)
  void moveEvent(QMoveEvent *a0) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQt3DExtras_Qt3DWindowCall10 cuteCall = reinterpret_cast<CuteQt3DExtras_Qt3DWindowCall10>(taken[10]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::moveEvent(a0);
  }

  //  void QWindow::focusInEvent(QFocusEvent *a0)
  void focusInEvent(QFocusEvent *a0) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQt3DExtras_Qt3DWindowCall11 cuteCall = reinterpret_cast<CuteQt3DExtras_Qt3DWindowCall11>(taken[11]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::focusInEvent(a0);
  }

  //  void QWindow::focusOutEvent(QFocusEvent *a0)
  void focusOutEvent(QFocusEvent *a0) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQt3DExtras_Qt3DWindowCall12 cuteCall = reinterpret_cast<CuteQt3DExtras_Qt3DWindowCall12>(taken[12]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::focusOutEvent(a0);
  }

  //  void QWindow::hideEvent(QHideEvent *a0)
  void hideEvent(QHideEvent *a0) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQt3DExtras_Qt3DWindowCall13 cuteCall = reinterpret_cast<CuteQt3DExtras_Qt3DWindowCall13>(taken[13]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::hideEvent(a0);
  }

  //  void QWindow::closeEvent(QCloseEvent *a0)
  void closeEvent(QCloseEvent *a0) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQt3DExtras_Qt3DWindowCall14 cuteCall = reinterpret_cast<CuteQt3DExtras_Qt3DWindowCall14>(taken[14]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::closeEvent(a0);
  }

  //  void QWindow::keyPressEvent(QKeyEvent *a0)
  void keyPressEvent(QKeyEvent *a0) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQt3DExtras_Qt3DWindowCall15 cuteCall = reinterpret_cast<CuteQt3DExtras_Qt3DWindowCall15>(taken[15]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::keyPressEvent(a0);
  }

  //  void QWindow::keyReleaseEvent(QKeyEvent *a0)
  void keyReleaseEvent(QKeyEvent *a0) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQt3DExtras_Qt3DWindowCall16 cuteCall = reinterpret_cast<CuteQt3DExtras_Qt3DWindowCall16>(taken[16]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::keyReleaseEvent(a0);
  }

  //  void QWindow::mousePressEvent(QMouseEvent *a0)
  void mousePressEvent(QMouseEvent *a0) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQt3DExtras_Qt3DWindowCall17 cuteCall = reinterpret_cast<CuteQt3DExtras_Qt3DWindowCall17>(taken[17]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::mousePressEvent(a0);
  }

  //  void QWindow::mouseReleaseEvent(QMouseEvent *a0)
  void mouseReleaseEvent(QMouseEvent *a0) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQt3DExtras_Qt3DWindowCall18 cuteCall = reinterpret_cast<CuteQt3DExtras_Qt3DWindowCall18>(taken[18]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::mouseReleaseEvent(a0);
  }

  //  void QWindow::mouseDoubleClickEvent(QMouseEvent *a0)
  void mouseDoubleClickEvent(QMouseEvent *a0) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQt3DExtras_Qt3DWindowCall19 cuteCall = reinterpret_cast<CuteQt3DExtras_Qt3DWindowCall19>(taken[19]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWindow::mouseDoubleClickEvent(a0);
  }

  //  void QWindow::mouseMoveEvent(QMouseEvent *a0)
  void mouseMoveEvent(QMouseEvent *a0) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQt3DExtras_Qt3DWindowCall20 cuteCall = reinterpret_cast<CuteQt3DExtras_Qt3DWindowCall20>(taken[20]);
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
      CuteQt3DExtras_Qt3DWindowCall21 cuteCall = reinterpret_cast<CuteQt3DExtras_Qt3DWindowCall21>(taken[21]);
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
      CuteQt3DExtras_Qt3DWindowCall22 cuteCall = reinterpret_cast<CuteQt3DExtras_Qt3DWindowCall22>(taken[22]);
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
      CuteQt3DExtras_Qt3DWindowCall23 cuteCall = reinterpret_cast<CuteQt3DExtras_Qt3DWindowCall23>(taken[23]);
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
      CuteQt3DExtras_Qt3DWindowCall24 cuteCall = reinterpret_cast<CuteQt3DExtras_Qt3DWindowCall24>(taken[24]);
      bool cuteGiven = cuteCall(this, &eventType, message, result, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWindow::nativeEvent(eventType, message, result);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQt3DExtras_Qt3DWindowCall25 cuteCall = reinterpret_cast<CuteQt3DExtras_Qt3DWindowCall25>(taken[25]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQt3DExtras_Qt3DWindowCall26 cuteCall = reinterpret_cast<CuteQt3DExtras_Qt3DWindowCall26>(taken[26]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQt3DExtras_Qt3DWindowCall27 cuteCall = reinterpret_cast<CuteQt3DExtras_Qt3DWindowCall27>(taken[27]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQt3DExtras_Qt3DWindowCall28 cuteCall = reinterpret_cast<CuteQt3DExtras_Qt3DWindowCall28>(taken[28]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQt3DExtras_Qt3DWindowCall29 cuteCall = reinterpret_cast<CuteQt3DExtras_Qt3DWindowCall29>(taken[29]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQt3DExtras_Qt3DWindowCall30 cuteCall = reinterpret_cast<CuteQt3DExtras_Qt3DWindowCall30>(taken[30]);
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
    return cuteClassMeta ? cuteClassMeta : Qt3DExtras::Qt3DWindow::metaObject();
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
    return Qt3DExtras::Qt3DWindow::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *Qt3DExtras::Qt3DWindow::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK10Qt3DExtras10Qt3DWindow10metaObjectEv(
    const Qt3DExtras::Qt3DWindow *self) {
  return self->metaObject();
}

//  void *Qt3DExtras::Qt3DWindow::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN10Qt3DExtras10Qt3DWindow11qt_metacastEPKc(
    Qt3DExtras::Qt3DWindow *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int Qt3DExtras::Qt3DWindow::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN10Qt3DExtras10Qt3DWindow11qt_metacallEN11QMetaObject4CallEiPPv(
    Qt3DExtras::Qt3DWindow *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString Qt3DExtras::Qt3DWindow::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN10Qt3DExtras10Qt3DWindow2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(Qt3DExtras::Qt3DWindow::tr(s, c, n));
}

//  Qt3DExtras::Qt3DWindow::Qt3DWindow(QScreen *screen, Qt3DRender::API a1)
extern "C" Q_DECL_EXPORT
Qt3DExtras::Qt3DWindow *ritual_ZN10Qt3DExtras10Qt3DWindowC1EP7QScreenN10Qt3DRender3APIE(
    QScreen *screen,
    Qt3DRender::API a1) {
  return new CuteQt3DExtras_Qt3DWindow(screen, a1);
}

//  Qt3DExtras::Qt3DWindow::~Qt3DWindow()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras10Qt3DWindowD1Ev(Qt3DExtras::Qt3DWindow *self) {
  delete self;
}

//  void Qt3DExtras::Qt3DWindow::registerAspect(Qt3DCore::QAbstractAspect
//      *aspect)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras10Qt3DWindow14registerAspectEPN8Qt3DCore15QAbstractAspectE(
    Qt3DExtras::Qt3DWindow *self,
    Qt3DCore::QAbstractAspect *aspect) {
  self->registerAspect(aspect);
}

//  void Qt3DExtras::Qt3DWindow::registerAspect(const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras10Qt3DWindow14registerAspectERK7QString(
    Qt3DExtras::Qt3DWindow *self,
    const QString *name) {
  self->registerAspect(*name);
}

//  void Qt3DExtras::Qt3DWindow::setRootEntity(Qt3DCore::QEntity *root)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras10Qt3DWindow13setRootEntityEPN8Qt3DCore7QEntityE(
    Qt3DExtras::Qt3DWindow *self,
    Qt3DCore::QEntity *root) {
  self->setRootEntity(root);
  //  By hand on 2026-12-24 (the ledger's P272): Qt keeps the bare address of
  //  the root, and asks it as another one comes.
  static QHash<const QObject *, const QObject *> roots;
  if (!roots.contains(self))
    QObject::connect(self, &QObject::destroyed, [](const QObject *gone) {
      roots.remove(gone);
    });
  roots.insert(self, root);
  if (root)
    QObject::connect(
        root, &Qt3DCore::QNode::nodeDestroyed, self, [self, root] {
          if (roots.value(self) != root) return;
          roots.insert(self, nullptr);
          self->setRootEntity(nullptr);
        });
}

//  void
//      Qt3DExtras::Qt3DWindow::setActiveFrameGraph(Qt3DRender::QFrameGraphNo
//      de *activeFrameGraph)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras10Qt3DWindow19setActiveFrameGraphEPN10Qt3DRender15QFrameGraphNodeE(
    Qt3DExtras::Qt3DWindow *self,
    Qt3DRender::QFrameGraphNode *activeFrameGraph) {
  self->setActiveFrameGraph(activeFrameGraph);
}

//  Qt3DRender::QFrameGraphNode *Qt3DExtras::Qt3DWindow::activeFrameGraph()
//      const
extern "C" Q_DECL_EXPORT
Qt3DRender::QFrameGraphNode *ritual_ZNK10Qt3DExtras10Qt3DWindow16activeFrameGraphEv(
    const Qt3DExtras::Qt3DWindow *self) {
  return self->activeFrameGraph();
}

//  Qt3DExtras::QForwardRenderer *Qt3DExtras::Qt3DWindow::defaultFrameGraph()
//      const
extern "C" Q_DECL_EXPORT
Qt3DExtras::QForwardRenderer *ritual_ZNK10Qt3DExtras10Qt3DWindow17defaultFrameGraphEv(
    const Qt3DExtras::Qt3DWindow *self) {
  return self->defaultFrameGraph();
}

//  Qt3DRender::QCamera *Qt3DExtras::Qt3DWindow::camera() const
extern "C" Q_DECL_EXPORT
Qt3DRender::QCamera *ritual_ZNK10Qt3DExtras10Qt3DWindow6cameraEv(
    const Qt3DExtras::Qt3DWindow *self) {
  return self->camera();
}

//  Qt3DRender::QRenderSettings *Qt3DExtras::Qt3DWindow::renderSettings()
//      const
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderSettings *ritual_ZNK10Qt3DExtras10Qt3DWindow14renderSettingsEv(
    const Qt3DExtras::Qt3DWindow *self) {
  return self->renderSettings();
}

//  void Qt3DExtras::Qt3DWindow::showEvent(QShowEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras10Qt3DWindow9showEventEP10QShowEvent(
    Qt3DExtras::Qt3DWindow *self,
    QShowEvent *e) {
  self->showEvent(e);
}

//  void Qt3DExtras::Qt3DWindow::resizeEvent(QResizeEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras10Qt3DWindow11resizeEventEP12QResizeEvent(
    Qt3DExtras::Qt3DWindow *self,
    QResizeEvent *a0) {
  self->resizeEvent(a0);
}

//  bool Qt3DExtras::Qt3DWindow::event(QEvent *e)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10Qt3DExtras10Qt3DWindow5eventEP6QEvent(
    Qt3DExtras::Qt3DWindow *self,
    QEvent *e) {
  return self->event(e);
}

//  a Python function taken by a CuteQt3DExtras_Qt3DWindow, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DExtras_Qt3DWindow(
    Qt3DExtras::Qt3DWindow *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DExtras_Qt3DWindow *>(self)->take(key, call);
}

//  the method list moc wrote for Qt3DExtras::Qt3DWindow, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Qt3DExtras_Qt3DWindow() {
  return &Qt3DExtras::Qt3DWindow::staticMetaObject;
}

//  void Qt3DExtras::Qt3DWindow::showEvent(QShowEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10Qt3DExtras10Qt3DWindow9showEventEP10QShowEvent(
    Qt3DExtras::Qt3DWindow *self,
    QShowEvent *e) {
  if (cuteMayDraw && !cuteMayDraw()) return;
  static_cast<OwnQt3DExtras_Qt3DWindow *>(self)->OwnQt3DExtras_Qt3DWindow::showEvent(
      e);
  if (cuteBring) cuteBring(self->renderSettings());
}

//  void Qt3DExtras::Qt3DWindow::resizeEvent(QResizeEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10Qt3DExtras10Qt3DWindow11resizeEventEP12QResizeEvent(
    Qt3DExtras::Qt3DWindow *self,
    QResizeEvent *a0) {
  static_cast<OwnQt3DExtras_Qt3DWindow *>(self)->OwnQt3DExtras_Qt3DWindow::resizeEvent(
      a0);
}

//  bool Qt3DExtras::Qt3DWindow::event(QEvent *e)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN10Qt3DExtras10Qt3DWindow5eventEP6QEvent(
    Qt3DExtras::Qt3DWindow *self,
    QEvent *e) {
  return static_cast<OwnQt3DExtras_Qt3DWindow *>(self)->OwnQt3DExtras_Qt3DWindow::event(
      e);
}
