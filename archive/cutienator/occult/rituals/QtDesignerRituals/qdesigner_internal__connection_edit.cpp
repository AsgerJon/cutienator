//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/connectionedit_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/connectionedit_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qpoint.h>
#include <QtCore/qrect.h>
#include <QtCore/qsize.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on qdesigner_internal::ConnectionEdit may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct Ownqdesigner_internal_ConnectionEdit : qdesigner_internal::ConnectionEdit {
  using qdesigner_internal::ConnectionEdit::paintEvent;
  using qdesigner_internal::ConnectionEdit::mouseMoveEvent;
  using qdesigner_internal::ConnectionEdit::mousePressEvent;
  using qdesigner_internal::ConnectionEdit::mouseReleaseEvent;
  using qdesigner_internal::ConnectionEdit::keyPressEvent;
  using qdesigner_internal::ConnectionEdit::mouseDoubleClickEvent;
  using qdesigner_internal::ConnectionEdit::resizeEvent;
  using qdesigner_internal::ConnectionEdit::contextMenuEvent;
  using qdesigner_internal::ConnectionEdit::createConnection;
  using qdesigner_internal::ConnectionEdit::modifyConnection;
  using qdesigner_internal::ConnectionEdit::widgetAt;
  using qdesigner_internal::ConnectionEdit::createContextMenu;
  using qdesigner_internal::ConnectionEdit::endConnection;
};

//  A qdesigner_internal::ConnectionEdit that Python can take functions over in. Every qdesigner_internal::ConnectionEdit
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*Cuteqdesigner_internal_ConnectionEditCall0)(const void *, qdesigner_internal::Connection *, const QString *, int *);
typedef void (*Cuteqdesigner_internal_ConnectionEditCall1)(const void *, qdesigner_internal::Connection *, const QString *, int *);
typedef void (*Cuteqdesigner_internal_ConnectionEditCall2)(const void *, QShowEvent *, int *);
typedef void (*Cuteqdesigner_internal_ConnectionEditCall3)(const void *, int *);
typedef void (*Cuteqdesigner_internal_ConnectionEditCall4)(const void *, QWidget *, int *);
typedef void (*Cuteqdesigner_internal_ConnectionEditCall5)(const void *, int *);
typedef void (*Cuteqdesigner_internal_ConnectionEditCall6)(const void *, QWidget *, int *);
typedef void (*Cuteqdesigner_internal_ConnectionEditCall7)(const void *, QObject *, int *);
typedef void (*Cuteqdesigner_internal_ConnectionEditCall8)(const void *, QPaintEvent *, int *);
typedef void (*Cuteqdesigner_internal_ConnectionEditCall9)(const void *, QMouseEvent *, int *);
typedef void (*Cuteqdesigner_internal_ConnectionEditCall10)(const void *, QMouseEvent *, int *);
typedef void (*Cuteqdesigner_internal_ConnectionEditCall11)(const void *, QMouseEvent *, int *);
typedef void (*Cuteqdesigner_internal_ConnectionEditCall12)(const void *, QKeyEvent *, int *);
typedef void (*Cuteqdesigner_internal_ConnectionEditCall13)(const void *, QMouseEvent *, int *);
typedef void (*Cuteqdesigner_internal_ConnectionEditCall14)(const void *, QResizeEvent *, int *);
#if !defined(QT_NO_CONTEXTMENU)
typedef void (*Cuteqdesigner_internal_ConnectionEditCall15)(const void *, QContextMenuEvent *, int *);
#endif  // !defined(QT_NO_CONTEXTMENU)
typedef void * (*Cuteqdesigner_internal_ConnectionEditCall16)(const void *, QWidget *, QWidget *, int *);
typedef void (*Cuteqdesigner_internal_ConnectionEditCall17)(const void *, qdesigner_internal::Connection *, int *);
typedef void * (*Cuteqdesigner_internal_ConnectionEditCall18)(const void *, const QPoint *, int *);
typedef void (*Cuteqdesigner_internal_ConnectionEditCall19)(const void *, QMenu *, int *);
typedef void (*Cuteqdesigner_internal_ConnectionEditCall20)(const void *, QWidget *, const QPoint *, int *);
typedef int (*Cuteqdesigner_internal_ConnectionEditCall21)(const void *, int *);
typedef void (*Cuteqdesigner_internal_ConnectionEditCall22)(const void *, bool, int *);
typedef const QSize * (*Cuteqdesigner_internal_ConnectionEditCall23)(const void *, int *);
typedef const QSize * (*Cuteqdesigner_internal_ConnectionEditCall24)(const void *, int *);
typedef int (*Cuteqdesigner_internal_ConnectionEditCall25)(const void *, int, int *);
typedef bool (*Cuteqdesigner_internal_ConnectionEditCall26)(const void *, int *);
typedef void * (*Cuteqdesigner_internal_ConnectionEditCall27)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*Cuteqdesigner_internal_ConnectionEditCall28)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(wheelevent)
typedef void (*Cuteqdesigner_internal_ConnectionEditCall29)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(wheelevent)
typedef void (*Cuteqdesigner_internal_ConnectionEditCall30)(const void *, QKeyEvent *, int *);
typedef void (*Cuteqdesigner_internal_ConnectionEditCall31)(const void *, QFocusEvent *, int *);
typedef void (*Cuteqdesigner_internal_ConnectionEditCall32)(const void *, QFocusEvent *, int *);
typedef void (*Cuteqdesigner_internal_ConnectionEditCall33)(const void *, QEnterEvent *, int *);
typedef void (*Cuteqdesigner_internal_ConnectionEditCall34)(const void *, QEvent *, int *);
typedef void (*Cuteqdesigner_internal_ConnectionEditCall35)(const void *, QMoveEvent *, int *);
typedef void (*Cuteqdesigner_internal_ConnectionEditCall36)(const void *, QCloseEvent *, int *);
#if QT_CONFIG(tabletevent)
typedef void (*Cuteqdesigner_internal_ConnectionEditCall37)(const void *, QTabletEvent *, int *);
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
typedef void (*Cuteqdesigner_internal_ConnectionEditCall38)(const void *, QActionEvent *, int *);
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
typedef void (*Cuteqdesigner_internal_ConnectionEditCall39)(const void *, QDragEnterEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*Cuteqdesigner_internal_ConnectionEditCall40)(const void *, QDragMoveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*Cuteqdesigner_internal_ConnectionEditCall41)(const void *, QDragLeaveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*Cuteqdesigner_internal_ConnectionEditCall42)(const void *, QDropEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
typedef void (*Cuteqdesigner_internal_ConnectionEditCall43)(const void *, QHideEvent *, int *);
typedef bool (*Cuteqdesigner_internal_ConnectionEditCall44)(const void *, const QByteArray *, void *, qintptr *, int *);
typedef void (*Cuteqdesigner_internal_ConnectionEditCall45)(const void *, QEvent *, int *);
typedef int (*Cuteqdesigner_internal_ConnectionEditCall46)(const void *, int, int *);
typedef void (*Cuteqdesigner_internal_ConnectionEditCall47)(const void *, QPainter *, int *);
typedef void * (*Cuteqdesigner_internal_ConnectionEditCall48)(const void *, QPoint *, int *);
typedef void * (*Cuteqdesigner_internal_ConnectionEditCall49)(const void *, int *);
typedef void (*Cuteqdesigner_internal_ConnectionEditCall50)(const void *, QInputMethodEvent *, int *);
typedef const QVariant * (*Cuteqdesigner_internal_ConnectionEditCall51)(const void *, int, int *);
typedef bool (*Cuteqdesigner_internal_ConnectionEditCall52)(const void *, bool, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*Cuteqdesigner_internal_ConnectionEditCall53)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_ConnectionEditCall54)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_ConnectionEditCall55)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_ConnectionEditCall56)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_ConnectionEditCall57)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_ConnectionEditCall58)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class Cuteqdesigner_internal_ConnectionEdit : public qdesigner_internal::ConnectionEdit {
public:
  using qdesigner_internal::ConnectionEdit::ConnectionEdit;
  void *taken[59] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN18qdesigner_internal14ConnectionEdit9setSourceEPNS_10ConnectionERK7QString")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18qdesigner_internal14ConnectionEdit9setTargetEPNS_10ConnectionERK7QString")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget9showEventEP10QShowEvent")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18qdesigner_internal14ConnectionEdit14deleteSelectedEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18qdesigner_internal14ConnectionEdit13setBackgroundEP7QWidget")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18qdesigner_internal14ConnectionEdit16updateBackgroundEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18qdesigner_internal14ConnectionEdit13widgetRemovedEP7QWidget")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18qdesigner_internal14ConnectionEdit13objectRemovedEP7QObject")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10paintEventEP11QPaintEvent")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget14mouseMoveEventEP11QMouseEvent")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget15mousePressEventEP11QMouseEvent")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget17mouseReleaseEventEP11QMouseEvent")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget13keyPressEventEP9QKeyEvent")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget21mouseDoubleClickEventEP11QMouseEvent")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget11resizeEventEP12QResizeEvent")) {
      taken[14] = call;
      return true;
    }
#if !defined(QT_NO_CONTEXTMENU)
    if (!std::strcmp(key, "_ZN7QWidget16contextMenuEventEP17QContextMenuEvent")) {
      taken[15] = call;
      return true;
    }
#endif  // !defined(QT_NO_CONTEXTMENU)
    if (!std::strcmp(key, "_ZN18qdesigner_internal14ConnectionEdit16createConnectionEP7QWidgetS2_")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18qdesigner_internal14ConnectionEdit16modifyConnectionEPNS_10ConnectionE")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK18qdesigner_internal14ConnectionEdit8widgetAtERK6QPoint")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18qdesigner_internal14ConnectionEdit17createContextMenuER5QMenu")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18qdesigner_internal14ConnectionEdit13endConnectionEP7QWidgetRK6QPoint")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice7devTypeEv")) {
      taken[21] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10setVisibleEb")) {
      taken[22] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget8sizeHintEv")) {
      taken[23] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget15minimumSizeHintEv")) {
      taken[24] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget14heightForWidthEi")) {
      taken[25] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget17hasHeightForWidthEv")) {
      taken[26] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11paintEngineEv")) {
      taken[27] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[28] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWidget10wheelEventEP11QWheelEvent")) {
      taken[29] = call;
      return true;
    }
#endif  // QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWidget15keyReleaseEventEP9QKeyEvent")) {
      taken[30] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget12focusInEventEP11QFocusEvent")) {
      taken[31] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget13focusOutEventEP11QFocusEvent")) {
      taken[32] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10enterEventEP11QEnterEvent")) {
      taken[33] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10leaveEventEP6QEvent")) {
      taken[34] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget9moveEventEP10QMoveEvent")) {
      taken[35] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10closeEventEP11QCloseEvent")) {
      taken[36] = call;
      return true;
    }
#if QT_CONFIG(tabletevent)
    if (!std::strcmp(key, "_ZN7QWidget11tabletEventEP12QTabletEvent")) {
      taken[37] = call;
      return true;
    }
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
    if (!std::strcmp(key, "_ZN7QWidget11actionEventEP12QActionEvent")) {
      taken[38] = call;
      return true;
    }
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget14dragEnterEventEP15QDragEnterEvent")) {
      taken[39] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget13dragMoveEventEP14QDragMoveEvent")) {
      taken[40] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget14dragLeaveEventEP15QDragLeaveEvent")) {
      taken[41] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget9dropEventEP10QDropEvent")) {
      taken[42] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget9hideEventEP10QHideEvent")) {
      taken[43] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget11nativeEventERK10QByteArrayPvPx")) {
      taken[44] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget11changeEventEP6QEvent")) {
      taken[45] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice6metricENS_17PaintDeviceMetricE")) {
      taken[46] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11initPainterEP8QPainter")) {
      taken[47] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice10redirectedEP6QPoint")) {
      taken[48] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice13sharedPainterEv")) {
      taken[49] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget16inputMethodEventEP17QInputMethodEvent")) {
      taken[50] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget16inputMethodQueryEN2Qt16InputMethodQueryE")) {
      taken[51] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget18focusNextPrevChildEb")) {
      taken[52] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[53] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[54] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[55] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[56] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[57] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[58] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  void qdesigner_internal::ConnectionEdit::setSource(Connection *con,
  //      const QString &obj_name)
  void setSource(
      qdesigner_internal::Connection *con,
      const QString &obj_name) override {
    if (taken[0]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall0 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall0>(taken[0]);
      cuteCall(this, con, &obj_name, &cuteHandled);
      if (cuteHandled) return;
    }
    qdesigner_internal::ConnectionEdit::setSource(con, obj_name);
  }

  //  void qdesigner_internal::ConnectionEdit::setTarget(Connection *con,
  //      const QString &obj_name)
  void setTarget(
      qdesigner_internal::Connection *con,
      const QString &obj_name) override {
    if (taken[1]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall1 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall1>(taken[1]);
      cuteCall(this, con, &obj_name, &cuteHandled);
      if (cuteHandled) return;
    }
    qdesigner_internal::ConnectionEdit::setTarget(con, obj_name);
  }

  //  void qdesigner_internal::ConnectionEdit::showEvent(QShowEvent *a0)
  void showEvent(QShowEvent *a0) override {
    if (taken[2]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall2 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall2>(taken[2]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    qdesigner_internal::ConnectionEdit::showEvent(a0);
  }

  //  void qdesigner_internal::ConnectionEdit::deleteSelected()
  void deleteSelected() override {
    if (taken[3]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall3 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall3>(taken[3]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    qdesigner_internal::ConnectionEdit::deleteSelected();
  }

  //  void qdesigner_internal::ConnectionEdit::setBackground(QWidget
  //      *background)
  void setBackground(QWidget *background) override {
    if (taken[4]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall4 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall4>(taken[4]);
      cuteCall(this, background, &cuteHandled);
      if (cuteHandled) return;
    }
    qdesigner_internal::ConnectionEdit::setBackground(background);
  }

  //  void qdesigner_internal::ConnectionEdit::updateBackground()
  void updateBackground() override {
    if (taken[5]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall5 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall5>(taken[5]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    qdesigner_internal::ConnectionEdit::updateBackground();
  }

  //  void qdesigner_internal::ConnectionEdit::widgetRemoved(QWidget *w)
  void widgetRemoved(QWidget *w) override {
    if (taken[6]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall6 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall6>(taken[6]);
      cuteCall(this, w, &cuteHandled);
      if (cuteHandled) return;
    }
    qdesigner_internal::ConnectionEdit::widgetRemoved(w);
  }

  //  void qdesigner_internal::ConnectionEdit::objectRemoved(QObject *o)
  void objectRemoved(QObject *o) override {
    if (taken[7]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall7 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall7>(taken[7]);
      cuteCall(this, o, &cuteHandled);
      if (cuteHandled) return;
    }
    qdesigner_internal::ConnectionEdit::objectRemoved(o);
  }

  //  void qdesigner_internal::ConnectionEdit::paintEvent(QPaintEvent *e)
  void paintEvent(QPaintEvent *e) override {
    if (taken[8]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall8 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall8>(taken[8]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    qdesigner_internal::ConnectionEdit::paintEvent(e);
  }

  //  void qdesigner_internal::ConnectionEdit::mouseMoveEvent(QMouseEvent
  //      *e)
  void mouseMoveEvent(QMouseEvent *e) override {
    if (taken[9]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall9 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall9>(taken[9]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    qdesigner_internal::ConnectionEdit::mouseMoveEvent(e);
  }

  //  void qdesigner_internal::ConnectionEdit::mousePressEvent(QMouseEvent
  //      *e)
  void mousePressEvent(QMouseEvent *e) override {
    if (taken[10]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall10 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall10>(taken[10]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    qdesigner_internal::ConnectionEdit::mousePressEvent(e);
  }

  //  void
  //      qdesigner_internal::ConnectionEdit::mouseReleaseEvent(QMouseEvent
  //      *e)
  void mouseReleaseEvent(QMouseEvent *e) override {
    if (taken[11]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall11 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall11>(taken[11]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    qdesigner_internal::ConnectionEdit::mouseReleaseEvent(e);
  }

  //  void qdesigner_internal::ConnectionEdit::keyPressEvent(QKeyEvent *e)
  void keyPressEvent(QKeyEvent *e) override {
    if (taken[12]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall12 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall12>(taken[12]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    qdesigner_internal::ConnectionEdit::keyPressEvent(e);
  }

  //  void
  //      qdesigner_internal::ConnectionEdit::mouseDoubleClickEvent(QMouseE
  //      vent *e)
  void mouseDoubleClickEvent(QMouseEvent *e) override {
    if (taken[13]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall13 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall13>(taken[13]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    qdesigner_internal::ConnectionEdit::mouseDoubleClickEvent(e);
  }

  //  void qdesigner_internal::ConnectionEdit::resizeEvent(QResizeEvent *e)
  void resizeEvent(QResizeEvent *e) override {
    if (taken[14]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall14 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall14>(taken[14]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    qdesigner_internal::ConnectionEdit::resizeEvent(e);
  }

#if !defined(QT_NO_CONTEXTMENU)
  //  void qdesigner_internal::ConnectionEdit::contextMenuEvent(QContextMen
  //      uEvent *event)
  void contextMenuEvent(QContextMenuEvent *event) override {
    if (taken[15]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall15 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall15>(taken[15]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    qdesigner_internal::ConnectionEdit::contextMenuEvent(event);
  }
#endif  // !defined(QT_NO_CONTEXTMENU)

  //  Connection
  //      *qdesigner_internal::ConnectionEdit::createConnection(QWidget
  //      *source, QWidget *target)
  qdesigner_internal::Connection *createConnection(
      QWidget *source,
      QWidget *target) override {
    if (taken[16]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall16 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall16>(taken[16]);
      void * cuteGiven = cuteCall(this, source, target, &cuteHandled);
      if (cuteHandled) return static_cast<qdesigner_internal::Connection *>(cuteGiven);
    }
    return qdesigner_internal::ConnectionEdit::createConnection(source, target);
  }

  //  void qdesigner_internal::ConnectionEdit::modifyConnection(Connection
  //      *con)
  void modifyConnection(qdesigner_internal::Connection *con) override {
    if (taken[17]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall17 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall17>(taken[17]);
      cuteCall(this, con, &cuteHandled);
      if (cuteHandled) return;
    }
    qdesigner_internal::ConnectionEdit::modifyConnection(con);
  }

  //  QWidget *qdesigner_internal::ConnectionEdit::widgetAt(const QPoint
  //      &pos) const
  QWidget *widgetAt(const QPoint &pos) const override {
    if (taken[18]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall18 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall18>(taken[18]);
      void * cuteGiven = cuteCall(this, &pos, &cuteHandled);
      if (cuteHandled) return static_cast<QWidget *>(cuteGiven);
    }
    return qdesigner_internal::ConnectionEdit::widgetAt(pos);
  }

  //  void qdesigner_internal::ConnectionEdit::createContextMenu(QMenu
  //      &menu)
  void createContextMenu(QMenu &menu) override {
    if (taken[19]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall19 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall19>(taken[19]);
      cuteCall(this, &menu, &cuteHandled);
      if (cuteHandled) return;
    }
    qdesigner_internal::ConnectionEdit::createContextMenu(menu);
  }

  //  void qdesigner_internal::ConnectionEdit::endConnection(QWidget
  //      *target, const QPoint &pos)
  void endConnection(QWidget *target, const QPoint &pos) override {
    if (taken[20]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall20 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall20>(taken[20]);
      cuteCall(this, target, &pos, &cuteHandled);
      if (cuteHandled) return;
    }
    qdesigner_internal::ConnectionEdit::endConnection(target, pos);
  }

  //  int QWidget::devType() const
  int devType() const override {
    if (taken[21]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall21 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall21>(taken[21]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::devType();
  }

  //  void QWidget::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[22]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall22 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall22>(taken[22]);
      cuteCall(this, visible, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::setVisible(visible);
  }

  //  QSize QWidget::sizeHint() const
  QSize sizeHint() const override {
    if (taken[23]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall23 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall23>(taken[23]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::sizeHint();
  }

  //  QSize QWidget::minimumSizeHint() const
  QSize minimumSizeHint() const override {
    if (taken[24]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall24 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall24>(taken[24]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::minimumSizeHint();
  }

  //  int QWidget::heightForWidth(int a0) const
  int heightForWidth(int a0) const override {
    if (taken[25]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall25 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall25>(taken[25]);
      int cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::heightForWidth(a0);
  }

  //  bool QWidget::hasHeightForWidth() const
  bool hasHeightForWidth() const override {
    if (taken[26]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall26 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall26>(taken[26]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::hasHeightForWidth();
  }

  //  QPaintEngine *QWidget::paintEngine() const
  QPaintEngine *paintEngine() const override {
    if (taken[27]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall27 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall27>(taken[27]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintEngine *>(cuteGiven);
    }
    return QWidget::paintEngine();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QWidget::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[28]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall28 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall28>(taken[28]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(wheelevent)
  //  void QWidget::wheelEvent(QWheelEvent *event)
  void wheelEvent(QWheelEvent *event) override {
    if (taken[29]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall29 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall29>(taken[29]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::wheelEvent(event);
  }
#endif  // QT_CONFIG(wheelevent)

  //  void QWidget::keyReleaseEvent(QKeyEvent *event)
  void keyReleaseEvent(QKeyEvent *event) override {
    if (taken[30]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall30 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall30>(taken[30]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::keyReleaseEvent(event);
  }

  //  void QWidget::focusInEvent(QFocusEvent *event)
  void focusInEvent(QFocusEvent *event) override {
    if (taken[31]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall31 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall31>(taken[31]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusInEvent(event);
  }

  //  void QWidget::focusOutEvent(QFocusEvent *event)
  void focusOutEvent(QFocusEvent *event) override {
    if (taken[32]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall32 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall32>(taken[32]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusOutEvent(event);
  }

  //  void QWidget::enterEvent(QEnterEvent *event)
  void enterEvent(QEnterEvent *event) override {
    if (taken[33]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall33 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall33>(taken[33]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::enterEvent(event);
  }

  //  void QWidget::leaveEvent(QEvent *event)
  void leaveEvent(QEvent *event) override {
    if (taken[34]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall34 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall34>(taken[34]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::leaveEvent(event);
  }

  //  void QWidget::moveEvent(QMoveEvent *event)
  void moveEvent(QMoveEvent *event) override {
    if (taken[35]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall35 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall35>(taken[35]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::moveEvent(event);
  }

  //  void QWidget::closeEvent(QCloseEvent *event)
  void closeEvent(QCloseEvent *event) override {
    if (taken[36]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall36 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall36>(taken[36]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::closeEvent(event);
  }

#if QT_CONFIG(tabletevent)
  //  void QWidget::tabletEvent(QTabletEvent *event)
  void tabletEvent(QTabletEvent *event) override {
    if (taken[37]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall37 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall37>(taken[37]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::tabletEvent(event);
  }
#endif  // QT_CONFIG(tabletevent)

#if !defined(QT_NO_ACTION)
  //  void QWidget::actionEvent(QActionEvent *event)
  void actionEvent(QActionEvent *event) override {
    if (taken[38]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall38 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall38>(taken[38]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::actionEvent(event);
  }
#endif  // !defined(QT_NO_ACTION)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragEnterEvent(QDragEnterEvent *event)
  void dragEnterEvent(QDragEnterEvent *event) override {
    if (taken[39]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall39 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall39>(taken[39]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragEnterEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragMoveEvent(QDragMoveEvent *event)
  void dragMoveEvent(QDragMoveEvent *event) override {
    if (taken[40]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall40 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall40>(taken[40]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragMoveEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragLeaveEvent(QDragLeaveEvent *event)
  void dragLeaveEvent(QDragLeaveEvent *event) override {
    if (taken[41]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall41 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall41>(taken[41]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragLeaveEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dropEvent(QDropEvent *event)
  void dropEvent(QDropEvent *event) override {
    if (taken[42]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall42 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall42>(taken[42]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dropEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

  //  void QWidget::hideEvent(QHideEvent *event)
  void hideEvent(QHideEvent *event) override {
    if (taken[43]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall43 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall43>(taken[43]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::hideEvent(event);
  }

  //  bool QWidget::nativeEvent(const QByteArray &eventType, void *message,
  //      qintptr *result)
  bool nativeEvent(
      const QByteArray &eventType,
      void *message,
      qintptr *result) override {
    if (taken[44]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall44 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall44>(taken[44]);
      bool cuteGiven = cuteCall(this, &eventType, message, result, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::nativeEvent(eventType, message, result);
  }

  //  void QWidget::changeEvent(QEvent *a0)
  void changeEvent(QEvent *a0) override {
    if (taken[45]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall45 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall45>(taken[45]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::changeEvent(a0);
  }

  //  int QWidget::metric(PaintDeviceMetric a0) const
  int metric(QPaintDevice::PaintDeviceMetric a0) const override {
    if (taken[46]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall46 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall46>(taken[46]);
      int cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::metric(a0);
  }

  //  void QWidget::initPainter(QPainter *painter) const
  void initPainter(QPainter *painter) const override {
    if (taken[47]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall47 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall47>(taken[47]);
      cuteCall(this, painter, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::initPainter(painter);
  }

  //  QPaintDevice *QWidget::redirected(QPoint *offset) const
  QPaintDevice *redirected(QPoint *offset) const override {
    if (taken[48]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall48 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall48>(taken[48]);
      void * cuteGiven = cuteCall(this, offset, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintDevice *>(cuteGiven);
    }
    return QWidget::redirected(offset);
  }

  //  QPainter *QWidget::sharedPainter() const
  QPainter *sharedPainter() const override {
    if (taken[49]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall49 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall49>(taken[49]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPainter *>(cuteGiven);
    }
    return QWidget::sharedPainter();
  }

  //  void QWidget::inputMethodEvent(QInputMethodEvent *a0)
  void inputMethodEvent(QInputMethodEvent *a0) override {
    if (taken[50]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall50 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall50>(taken[50]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::inputMethodEvent(a0);
  }

  //  QVariant QWidget::inputMethodQuery(Qt::InputMethodQuery a0) const
  QVariant inputMethodQuery(Qt::InputMethodQuery a0) const override {
    if (taken[51]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall51 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall51>(taken[51]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::inputMethodQuery(a0);
  }

  //  bool QWidget::focusNextPrevChild(bool next)
  bool focusNextPrevChild(bool next) override {
    if (taken[52]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall52 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall52>(taken[52]);
      bool cuteGiven = cuteCall(this, next, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::focusNextPrevChild(next);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[53]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall53 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall53>(taken[53]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[54]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall54 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall54>(taken[54]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[55]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall55 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall55>(taken[55]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[56]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall56 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall56>(taken[56]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[57]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall57 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall57>(taken[57]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[58]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ConnectionEditCall58 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ConnectionEditCall58>(taken[58]);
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
    return cuteClassMeta ? cuteClassMeta : qdesigner_internal::ConnectionEdit::metaObject();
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
    return qdesigner_internal::ConnectionEdit::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *qdesigner_internal::ConnectionEdit::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK18qdesigner_internal14ConnectionEdit10metaObjectEv(
    const qdesigner_internal::ConnectionEdit *self) {
  return self->metaObject();
}

//  void *qdesigner_internal::ConnectionEdit::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN18qdesigner_internal14ConnectionEdit11qt_metacastEPKc(
    qdesigner_internal::ConnectionEdit *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int qdesigner_internal::ConnectionEdit::qt_metacall(QMetaObject::Call a0,
//      int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN18qdesigner_internal14ConnectionEdit11qt_metacallEN11QMetaObject4CallEiPPv(
    qdesigner_internal::ConnectionEdit *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString qdesigner_internal::ConnectionEdit::tr(const char *s, const char
//      *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18qdesigner_internal14ConnectionEdit2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(qdesigner_internal::ConnectionEdit::tr(s, c, n));
}

//  qdesigner_internal::ConnectionEdit::ConnectionEdit(QWidget *parent,
//      QDesignerFormWindowInterface *form)
extern "C" Q_DECL_EXPORT
qdesigner_internal::ConnectionEdit *ritual_ZN18qdesigner_internal14ConnectionEditC1EP7QWidgetP28QDesignerFormWindowInterface(
    QWidget *parent,
    QDesignerFormWindowInterface *form) {
  return new Cuteqdesigner_internal_ConnectionEdit(parent, form);
}

//  qdesigner_internal::ConnectionEdit::~ConnectionEdit()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal14ConnectionEditD1Ev(
    qdesigner_internal::ConnectionEdit *self) {
  delete self;
}

//  const QPointer<QWidget> &qdesigner_internal::ConnectionEdit::background()
//      const
extern "C" Q_DECL_EXPORT
const QPointer<QWidget> *ritual_ZNK18qdesigner_internal14ConnectionEdit10backgroundEv(
    const qdesigner_internal::ConnectionEdit *self) {
  return &(self->background());
}

//  void qdesigner_internal::ConnectionEdit::setSelected(Connection *con,
//      bool sel)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal14ConnectionEdit11setSelectedEPNS_10ConnectionEb(
    qdesigner_internal::ConnectionEdit *self,
    qdesigner_internal::Connection *con,
    bool sel) {
  self->setSelected(con, sel);
}

//  bool qdesigner_internal::ConnectionEdit::selected(const Connection *con)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18qdesigner_internal14ConnectionEdit8selectedEPKNS_10ConnectionE(
    const qdesigner_internal::ConnectionEdit *self,
    const qdesigner_internal::Connection *con) {
  return self->selected(con);
}

//  int qdesigner_internal::ConnectionEdit::connectionCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18qdesigner_internal14ConnectionEdit15connectionCountEv(
    const qdesigner_internal::ConnectionEdit *self) {
  return self->connectionCount();
}

//  Connection *qdesigner_internal::ConnectionEdit::connection(int i) const
extern "C" Q_DECL_EXPORT
qdesigner_internal::Connection *ritual_ZNK18qdesigner_internal14ConnectionEdit10connectionEi(
    const qdesigner_internal::ConnectionEdit *self,
    int i) {
  return self->connection(i);
}

//  int qdesigner_internal::ConnectionEdit::indexOfConnection(Connection
//      *con) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18qdesigner_internal14ConnectionEdit17indexOfConnectionEPNS_10ConnectionE(
    const qdesigner_internal::ConnectionEdit *self,
    qdesigner_internal::Connection *con) {
  return self->indexOfConnection(con);
}

//  void qdesigner_internal::ConnectionEdit::setSource(Connection *con, const
//      QString &obj_name)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal14ConnectionEdit9setSourceEPNS_10ConnectionERK7QString(
    qdesigner_internal::ConnectionEdit *self,
    qdesigner_internal::Connection *con,
    const QString *obj_name) {
  self->setSource(con, *obj_name);
}

//  void qdesigner_internal::ConnectionEdit::setTarget(Connection *con, const
//      QString &obj_name)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal14ConnectionEdit9setTargetEPNS_10ConnectionERK7QString(
    qdesigner_internal::ConnectionEdit *self,
    qdesigner_internal::Connection *con,
    const QString *obj_name) {
  self->setTarget(con, *obj_name);
}

//  QUndoStack *qdesigner_internal::ConnectionEdit::undoStack() const
extern "C" Q_DECL_EXPORT
QUndoStack *ritual_ZNK18qdesigner_internal14ConnectionEdit9undoStackEv(
    const qdesigner_internal::ConnectionEdit *self) {
  return self->undoStack();
}

//  void qdesigner_internal::ConnectionEdit::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal14ConnectionEdit5clearEv(
    qdesigner_internal::ConnectionEdit *self) {
  self->clear();
}

//  void qdesigner_internal::ConnectionEdit::showEvent(QShowEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal14ConnectionEdit9showEventEP10QShowEvent(
    qdesigner_internal::ConnectionEdit *self,
    QShowEvent *a0) {
  self->showEvent(a0);
}

//  void qdesigner_internal::ConnectionEdit::aboutToAddConnection(int idx)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal14ConnectionEdit20aboutToAddConnectionEi(
    qdesigner_internal::ConnectionEdit *self,
    int idx) {
  self->aboutToAddConnection(idx);
}

//  void qdesigner_internal::ConnectionEdit::connectionAdded(qdesigner_intern
//      al::Connection *con)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal14ConnectionEdit15connectionAddedEPNS_10ConnectionE(
    qdesigner_internal::ConnectionEdit *self,
    qdesigner_internal::Connection *con) {
  self->connectionAdded(con);
}

//  void qdesigner_internal::ConnectionEdit::aboutToRemoveConnection(qdesigne
//      r_internal::Connection *con)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal14ConnectionEdit23aboutToRemoveConnectionEPNS_10ConnectionE(
    qdesigner_internal::ConnectionEdit *self,
    qdesigner_internal::Connection *con) {
  self->aboutToRemoveConnection(con);
}

//  void qdesigner_internal::ConnectionEdit::connectionRemoved(int idx)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal14ConnectionEdit17connectionRemovedEi(
    qdesigner_internal::ConnectionEdit *self,
    int idx) {
  self->connectionRemoved(idx);
}

//  void qdesigner_internal::ConnectionEdit::connectionSelected(qdesigner_int
//      ernal::Connection *con)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal14ConnectionEdit18connectionSelectedEPNS_10ConnectionE(
    qdesigner_internal::ConnectionEdit *self,
    qdesigner_internal::Connection *con) {
  self->connectionSelected(con);
}

//  void qdesigner_internal::ConnectionEdit::widgetActivated(QWidget *wgt)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal14ConnectionEdit15widgetActivatedEP7QWidget(
    qdesigner_internal::ConnectionEdit *self,
    QWidget *wgt) {
  self->widgetActivated(wgt);
}

//  void qdesigner_internal::ConnectionEdit::connectionChanged(qdesigner_inte
//      rnal::Connection *con)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal14ConnectionEdit17connectionChangedEPNS_10ConnectionE(
    qdesigner_internal::ConnectionEdit *self,
    qdesigner_internal::Connection *con) {
  self->connectionChanged(con);
}

//  void qdesigner_internal::ConnectionEdit::selectNone()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal14ConnectionEdit10selectNoneEv(
    qdesigner_internal::ConnectionEdit *self) {
  self->selectNone();
}

//  void qdesigner_internal::ConnectionEdit::selectAll()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal14ConnectionEdit9selectAllEv(
    qdesigner_internal::ConnectionEdit *self) {
  self->selectAll();
}

//  void qdesigner_internal::ConnectionEdit::deleteSelected()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal14ConnectionEdit14deleteSelectedEv(
    qdesigner_internal::ConnectionEdit *self) {
  self->deleteSelected();
}

//  void qdesigner_internal::ConnectionEdit::setBackground(QWidget
//      *background)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal14ConnectionEdit13setBackgroundEP7QWidget(
    qdesigner_internal::ConnectionEdit *self,
    QWidget *background) {
  self->setBackground(background);
}

//  void qdesigner_internal::ConnectionEdit::updateBackground()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal14ConnectionEdit16updateBackgroundEv(
    qdesigner_internal::ConnectionEdit *self) {
  self->updateBackground();
}

//  void qdesigner_internal::ConnectionEdit::widgetRemoved(QWidget *w)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal14ConnectionEdit13widgetRemovedEP7QWidget(
    qdesigner_internal::ConnectionEdit *self,
    QWidget *w) {
  self->widgetRemoved(w);
}

//  void qdesigner_internal::ConnectionEdit::objectRemoved(QObject *o)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal14ConnectionEdit13objectRemovedEP7QObject(
    qdesigner_internal::ConnectionEdit *self,
    QObject *o) {
  self->objectRemoved(o);
}

//  void qdesigner_internal::ConnectionEdit::updateLines()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal14ConnectionEdit11updateLinesEv(
    qdesigner_internal::ConnectionEdit *self) {
  self->updateLines();
}

//  void qdesigner_internal::ConnectionEdit::enableUpdateBackground(bool
//      enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal14ConnectionEdit22enableUpdateBackgroundEb(
    qdesigner_internal::ConnectionEdit *self,
    bool enable) {
  self->enableUpdateBackground(enable);
}

//  void qdesigner_internal::ConnectionEdit::paintEvent(QPaintEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal14ConnectionEdit10paintEventEP11QPaintEvent(
    qdesigner_internal::ConnectionEdit *self,
    QPaintEvent *e) {
  self->paintEvent(e);
}

//  void qdesigner_internal::ConnectionEdit::mouseMoveEvent(QMouseEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal14ConnectionEdit14mouseMoveEventEP11QMouseEvent(
    qdesigner_internal::ConnectionEdit *self,
    QMouseEvent *e) {
  self->mouseMoveEvent(e);
}

//  void qdesigner_internal::ConnectionEdit::mousePressEvent(QMouseEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal14ConnectionEdit15mousePressEventEP11QMouseEvent(
    qdesigner_internal::ConnectionEdit *self,
    QMouseEvent *e) {
  self->mousePressEvent(e);
}

//  void qdesigner_internal::ConnectionEdit::mouseReleaseEvent(QMouseEvent
//      *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal14ConnectionEdit17mouseReleaseEventEP11QMouseEvent(
    qdesigner_internal::ConnectionEdit *self,
    QMouseEvent *e) {
  self->mouseReleaseEvent(e);
}

//  void qdesigner_internal::ConnectionEdit::keyPressEvent(QKeyEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal14ConnectionEdit13keyPressEventEP9QKeyEvent(
    qdesigner_internal::ConnectionEdit *self,
    QKeyEvent *e) {
  self->keyPressEvent(e);
}

//  void
//      qdesigner_internal::ConnectionEdit::mouseDoubleClickEvent(QMouseEvent
//      *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal14ConnectionEdit21mouseDoubleClickEventEP11QMouseEvent(
    qdesigner_internal::ConnectionEdit *self,
    QMouseEvent *e) {
  self->mouseDoubleClickEvent(e);
}

//  void qdesigner_internal::ConnectionEdit::resizeEvent(QResizeEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal14ConnectionEdit11resizeEventEP12QResizeEvent(
    qdesigner_internal::ConnectionEdit *self,
    QResizeEvent *e) {
  self->resizeEvent(e);
}

//  void
//      qdesigner_internal::ConnectionEdit::contextMenuEvent(QContextMenuEven
//      t *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal14ConnectionEdit16contextMenuEventEP17QContextMenuEvent(
    qdesigner_internal::ConnectionEdit *self,
    QContextMenuEvent *event) {
  self->contextMenuEvent(event);
}

//  Connection *qdesigner_internal::ConnectionEdit::createConnection(QWidget
//      *source, QWidget *target)
extern "C" Q_DECL_EXPORT
qdesigner_internal::Connection *ritual_ZN18qdesigner_internal14ConnectionEdit16createConnectionEP7QWidgetS2_(
    qdesigner_internal::ConnectionEdit *self,
    QWidget *source,
    QWidget *target) {
  return self->createConnection(source, target);
}

//  void qdesigner_internal::ConnectionEdit::modifyConnection(Connection
//      *con)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal14ConnectionEdit16modifyConnectionEPNS_10ConnectionE(
    qdesigner_internal::ConnectionEdit *self,
    qdesigner_internal::Connection *con) {
  self->modifyConnection(con);
}

//  QWidget *qdesigner_internal::ConnectionEdit::widgetAt(const QPoint &pos)
//      const
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZNK18qdesigner_internal14ConnectionEdit8widgetAtERK6QPoint(
    const qdesigner_internal::ConnectionEdit *self,
    const QPoint *pos) {
  return self->widgetAt(*pos);
}

//  void qdesigner_internal::ConnectionEdit::createContextMenu(QMenu &menu)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal14ConnectionEdit17createContextMenuER5QMenu(
    qdesigner_internal::ConnectionEdit *self,
    QMenu *menu) {
  self->createContextMenu(*menu);
}

//  void qdesigner_internal::ConnectionEdit::addConnection(Connection *con)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal14ConnectionEdit13addConnectionEPNS_10ConnectionE(
    qdesigner_internal::ConnectionEdit *self,
    qdesigner_internal::Connection *con) {
  self->addConnection(con);
}

//  QRect qdesigner_internal::ConnectionEdit::widgetRect(QWidget *w) const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK18qdesigner_internal14ConnectionEdit10widgetRectEP7QWidget(
    const qdesigner_internal::ConnectionEdit *self,
    QWidget *w) {
  return new QRect(self->widgetRect(w));
}

//  State qdesigner_internal::ConnectionEdit::state() const
extern "C" Q_DECL_EXPORT
qdesigner_internal::ConnectionEdit::State ritual_ZNK18qdesigner_internal14ConnectionEdit5stateEv(
    const qdesigner_internal::ConnectionEdit *self) {
  return self->state();
}

//  void qdesigner_internal::ConnectionEdit::endConnection(QWidget *target,
//      const QPoint &pos)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal14ConnectionEdit13endConnectionEP7QWidgetRK6QPoint(
    qdesigner_internal::ConnectionEdit *self,
    QWidget *target,
    const QPoint *pos) {
  self->endConnection(target, *pos);
}

//  const ConnectionList
//      &qdesigner_internal::ConnectionEdit::connectionList() const
extern "C" Q_DECL_EXPORT
const qdesigner_internal::CETypes::ConnectionList *ritual_ZNK18qdesigner_internal14ConnectionEdit14connectionListEv(
    const qdesigner_internal::ConnectionEdit *self) {
  return &(self->connectionList());
}

//  const ConnectionSet &qdesigner_internal::ConnectionEdit::selection()
//      const
extern "C" Q_DECL_EXPORT
const qdesigner_internal::CETypes::ConnectionSet *ritual_ZNK18qdesigner_internal14ConnectionEdit9selectionEv(
    const qdesigner_internal::ConnectionEdit *self) {
  return &(self->selection());
}

//  Connection *qdesigner_internal::ConnectionEdit::takeConnection(Connection
//      *con)
extern "C" Q_DECL_EXPORT
qdesigner_internal::Connection *ritual_ZN18qdesigner_internal14ConnectionEdit14takeConnectionEPNS_10ConnectionE(
    qdesigner_internal::ConnectionEdit *self,
    qdesigner_internal::Connection *con) {
  return self->takeConnection(con);
}

//  Connection *qdesigner_internal::ConnectionEdit::newlyAddedConnection()
extern "C" Q_DECL_EXPORT
qdesigner_internal::Connection *ritual_ZN18qdesigner_internal14ConnectionEdit20newlyAddedConnectionEv(
    qdesigner_internal::ConnectionEdit *self) {
  return self->newlyAddedConnection();
}

//  void qdesigner_internal::ConnectionEdit::clearNewlyAddedConnection()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal14ConnectionEdit25clearNewlyAddedConnectionEv(
    qdesigner_internal::ConnectionEdit *self) {
  self->clearNewlyAddedConnection();
}

//  void qdesigner_internal::ConnectionEdit::findObjectsUnderMouse(const
//      QPoint &pos)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal14ConnectionEdit21findObjectsUnderMouseERK6QPoint(
    qdesigner_internal::ConnectionEdit *self,
    const QPoint *pos) {
  self->findObjectsUnderMouse(*pos);
}

//  void qdesigner_internal::ConnectionEdit::startConnection(QWidget *source,
//      const QPoint &pos)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal14ConnectionEdit15startConnectionEP7QWidgetRK6QPoint(
    qdesigner_internal::ConnectionEdit *self,
    QWidget *source,
    const QPoint *pos) {
  self->startConnection(source, *pos);
}

//  void qdesigner_internal::ConnectionEdit::continueConnection(QWidget
//      *target, const QPoint &pos)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal14ConnectionEdit18continueConnectionEP7QWidgetRK6QPoint(
    qdesigner_internal::ConnectionEdit *self,
    QWidget *target,
    const QPoint *pos) {
  self->continueConnection(target, *pos);
}

//  void qdesigner_internal::ConnectionEdit::abortConnection()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal14ConnectionEdit15abortConnectionEv(
    qdesigner_internal::ConnectionEdit *self) {
  self->abortConnection();
}

//  void qdesigner_internal::ConnectionEdit::startDrag(const EndPoint
//      &end_point, const QPoint &pos)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal14ConnectionEdit9startDragERKNS_7CETypes8EndPointERK6QPoint(
    qdesigner_internal::ConnectionEdit *self,
    const qdesigner_internal::CETypes::EndPoint *end_point,
    const QPoint *pos) {
  self->startDrag(*end_point, *pos);
}

//  void qdesigner_internal::ConnectionEdit::continueDrag(const QPoint &pos)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal14ConnectionEdit12continueDragERK6QPoint(
    qdesigner_internal::ConnectionEdit *self,
    const QPoint *pos) {
  self->continueDrag(*pos);
}

//  void qdesigner_internal::ConnectionEdit::endDrag(const QPoint &pos)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal14ConnectionEdit7endDragERK6QPoint(
    qdesigner_internal::ConnectionEdit *self,
    const QPoint *pos) {
  self->endDrag(*pos);
}

//  void qdesigner_internal::ConnectionEdit::adjustHotSopt(const EndPoint
//      &end_point, const QPoint &pos)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal14ConnectionEdit13adjustHotSoptERKNS_7CETypes8EndPointERK6QPoint(
    qdesigner_internal::ConnectionEdit *self,
    const qdesigner_internal::CETypes::EndPoint *end_point,
    const QPoint *pos) {
  self->adjustHotSopt(*end_point, *pos);
}

//  Connection *qdesigner_internal::ConnectionEdit::connectionAt(const QPoint
//      &pos) const
extern "C" Q_DECL_EXPORT
qdesigner_internal::Connection *ritual_ZNK18qdesigner_internal14ConnectionEdit12connectionAtERK6QPoint(
    const qdesigner_internal::ConnectionEdit *self,
    const QPoint *pos) {
  return self->connectionAt(*pos);
}

//  EndPoint qdesigner_internal::ConnectionEdit::endPointAt(const QPoint
//      &pos) const
extern "C" Q_DECL_EXPORT
qdesigner_internal::CETypes::EndPoint *ritual_ZNK18qdesigner_internal14ConnectionEdit10endPointAtERK6QPoint(
    const qdesigner_internal::ConnectionEdit *self,
    const QPoint *pos) {
  return new qdesigner_internal::CETypes::EndPoint(self->endPointAt(*pos));
}

//  void qdesigner_internal::ConnectionEdit::paintConnection(QPainter *p,
//      Connection *con, WidgetSet *heavy_highlight_set, WidgetSet
//      *light_highlight_set) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK18qdesigner_internal14ConnectionEdit15paintConnectionEP8QPainterPNS_10ConnectionEP5QHashIP7QWidgetS7_ES9_(
    const qdesigner_internal::ConnectionEdit *self,
    QPainter *p,
    qdesigner_internal::Connection *con,
    qdesigner_internal::CETypes::WidgetSet *heavy_highlight_set,
    qdesigner_internal::CETypes::WidgetSet *light_highlight_set) {
  self->paintConnection(p, con, heavy_highlight_set, light_highlight_set);
}

//  void qdesigner_internal::ConnectionEdit::paintLabel(QPainter *p,
//      EndPoint::Type type, Connection *con)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal14ConnectionEdit10paintLabelEP8QPainterNS_7CETypes8EndPoint4TypeEPNS_10ConnectionE(
    qdesigner_internal::ConnectionEdit *self,
    QPainter *p,
    qdesigner_internal::CETypes::EndPoint::Type type,
    qdesigner_internal::Connection *con) {
  self->paintLabel(p, type, con);
}

//  qdesigner_internal::ConnectionEdit as the qdesigner_internal::CETypes it
//      is built on
extern "C" Q_DECL_EXPORT
qdesigner_internal::CETypes *ritual_cast_qdesigner_internal_ConnectionEdit_qdesigner_internal_CETypes(
    qdesigner_internal::ConnectionEdit *self) {
  return static_cast<qdesigner_internal::CETypes *>(self);
}

//  a Python function taken by a Cuteqdesigner_internal_ConnectionEdit, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_qdesigner_internal_ConnectionEdit(
    qdesigner_internal::ConnectionEdit *self,
    const char *key,
    void *call) {
  return static_cast<Cuteqdesigner_internal_ConnectionEdit *>(self)->take(key, call);
}

//  the method list moc wrote for qdesigner_internal::ConnectionEdit, for the
//      extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_qdesigner_internal_ConnectionEdit() {
  return &qdesigner_internal::ConnectionEdit::staticMetaObject;
}

//  void qdesigner_internal::ConnectionEdit::setSource(Connection *con, const
//      QString &obj_name)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal14ConnectionEdit9setSourceEPNS_10ConnectionERK7QString(
    qdesigner_internal::ConnectionEdit *self,
    qdesigner_internal::Connection *con,
    const QString *obj_name) {
  self->qdesigner_internal::ConnectionEdit::setSource(con, *obj_name);
}

//  void qdesigner_internal::ConnectionEdit::setTarget(Connection *con, const
//      QString &obj_name)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal14ConnectionEdit9setTargetEPNS_10ConnectionERK7QString(
    qdesigner_internal::ConnectionEdit *self,
    qdesigner_internal::Connection *con,
    const QString *obj_name) {
  self->qdesigner_internal::ConnectionEdit::setTarget(con, *obj_name);
}

//  void qdesigner_internal::ConnectionEdit::showEvent(QShowEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal14ConnectionEdit9showEventEP10QShowEvent(
    qdesigner_internal::ConnectionEdit *self,
    QShowEvent *a0) {
  self->qdesigner_internal::ConnectionEdit::showEvent(a0);
}

//  void qdesigner_internal::ConnectionEdit::deleteSelected()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal14ConnectionEdit14deleteSelectedEv(
    qdesigner_internal::ConnectionEdit *self) {
  self->qdesigner_internal::ConnectionEdit::deleteSelected();
}

//  void qdesigner_internal::ConnectionEdit::setBackground(QWidget
//      *background)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal14ConnectionEdit13setBackgroundEP7QWidget(
    qdesigner_internal::ConnectionEdit *self,
    QWidget *background) {
  self->qdesigner_internal::ConnectionEdit::setBackground(background);
}

//  void qdesigner_internal::ConnectionEdit::updateBackground()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal14ConnectionEdit16updateBackgroundEv(
    qdesigner_internal::ConnectionEdit *self) {
  self->qdesigner_internal::ConnectionEdit::updateBackground();
}

//  void qdesigner_internal::ConnectionEdit::widgetRemoved(QWidget *w)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal14ConnectionEdit13widgetRemovedEP7QWidget(
    qdesigner_internal::ConnectionEdit *self,
    QWidget *w) {
  self->qdesigner_internal::ConnectionEdit::widgetRemoved(w);
}

//  void qdesigner_internal::ConnectionEdit::objectRemoved(QObject *o)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal14ConnectionEdit13objectRemovedEP7QObject(
    qdesigner_internal::ConnectionEdit *self,
    QObject *o) {
  self->qdesigner_internal::ConnectionEdit::objectRemoved(o);
}

//  void qdesigner_internal::ConnectionEdit::paintEvent(QPaintEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal14ConnectionEdit10paintEventEP11QPaintEvent(
    qdesigner_internal::ConnectionEdit *self,
    QPaintEvent *e) {
  static_cast<Ownqdesigner_internal_ConnectionEdit *>(self)->Ownqdesigner_internal_ConnectionEdit::paintEvent(
      e);
}

//  void qdesigner_internal::ConnectionEdit::mouseMoveEvent(QMouseEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal14ConnectionEdit14mouseMoveEventEP11QMouseEvent(
    qdesigner_internal::ConnectionEdit *self,
    QMouseEvent *e) {
  static_cast<Ownqdesigner_internal_ConnectionEdit *>(self)->Ownqdesigner_internal_ConnectionEdit::mouseMoveEvent(
      e);
}

//  void qdesigner_internal::ConnectionEdit::mousePressEvent(QMouseEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal14ConnectionEdit15mousePressEventEP11QMouseEvent(
    qdesigner_internal::ConnectionEdit *self,
    QMouseEvent *e) {
  static_cast<Ownqdesigner_internal_ConnectionEdit *>(self)->Ownqdesigner_internal_ConnectionEdit::mousePressEvent(
      e);
}

//  void qdesigner_internal::ConnectionEdit::mouseReleaseEvent(QMouseEvent
//      *e)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal14ConnectionEdit17mouseReleaseEventEP11QMouseEvent(
    qdesigner_internal::ConnectionEdit *self,
    QMouseEvent *e) {
  static_cast<Ownqdesigner_internal_ConnectionEdit *>(self)->Ownqdesigner_internal_ConnectionEdit::mouseReleaseEvent(
      e);
}

//  void qdesigner_internal::ConnectionEdit::keyPressEvent(QKeyEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal14ConnectionEdit13keyPressEventEP9QKeyEvent(
    qdesigner_internal::ConnectionEdit *self,
    QKeyEvent *e) {
  static_cast<Ownqdesigner_internal_ConnectionEdit *>(self)->Ownqdesigner_internal_ConnectionEdit::keyPressEvent(
      e);
}

//  void
//      qdesigner_internal::ConnectionEdit::mouseDoubleClickEvent(QMouseEvent
//      *e)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal14ConnectionEdit21mouseDoubleClickEventEP11QMouseEvent(
    qdesigner_internal::ConnectionEdit *self,
    QMouseEvent *e) {
  static_cast<Ownqdesigner_internal_ConnectionEdit *>(self)->Ownqdesigner_internal_ConnectionEdit::mouseDoubleClickEvent(
      e);
}

//  void qdesigner_internal::ConnectionEdit::resizeEvent(QResizeEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal14ConnectionEdit11resizeEventEP12QResizeEvent(
    qdesigner_internal::ConnectionEdit *self,
    QResizeEvent *e) {
  static_cast<Ownqdesigner_internal_ConnectionEdit *>(self)->Ownqdesigner_internal_ConnectionEdit::resizeEvent(
      e);
}

//  void
//      qdesigner_internal::ConnectionEdit::contextMenuEvent(QContextMenuEven
//      t *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal14ConnectionEdit16contextMenuEventEP17QContextMenuEvent(
    qdesigner_internal::ConnectionEdit *self,
    QContextMenuEvent *event) {
  static_cast<Ownqdesigner_internal_ConnectionEdit *>(self)->Ownqdesigner_internal_ConnectionEdit::contextMenuEvent(
      event);
}

//  Connection *qdesigner_internal::ConnectionEdit::createConnection(QWidget
//      *source, QWidget *target)
extern "C" Q_DECL_EXPORT
qdesigner_internal::Connection *ritual_own_ZN18qdesigner_internal14ConnectionEdit16createConnectionEP7QWidgetS2_(
    qdesigner_internal::ConnectionEdit *self,
    QWidget *source,
    QWidget *target) {
  return static_cast<Ownqdesigner_internal_ConnectionEdit *>(self)->Ownqdesigner_internal_ConnectionEdit::createConnection(
      source,
      target);
}

//  void qdesigner_internal::ConnectionEdit::modifyConnection(Connection
//      *con)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal14ConnectionEdit16modifyConnectionEPNS_10ConnectionE(
    qdesigner_internal::ConnectionEdit *self,
    qdesigner_internal::Connection *con) {
  static_cast<Ownqdesigner_internal_ConnectionEdit *>(self)->Ownqdesigner_internal_ConnectionEdit::modifyConnection(
      con);
}

//  QWidget *qdesigner_internal::ConnectionEdit::widgetAt(const QPoint &pos)
//      const
extern "C" Q_DECL_EXPORT
QWidget *ritual_own_ZNK18qdesigner_internal14ConnectionEdit8widgetAtERK6QPoint(
    const qdesigner_internal::ConnectionEdit *self,
    const QPoint *pos) {
  return static_cast<const Ownqdesigner_internal_ConnectionEdit *>(self)->Ownqdesigner_internal_ConnectionEdit::widgetAt(
      *pos);
}

//  void qdesigner_internal::ConnectionEdit::endConnection(QWidget *target,
//      const QPoint &pos)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal14ConnectionEdit13endConnectionEP7QWidgetRK6QPoint(
    qdesigner_internal::ConnectionEdit *self,
    QWidget *target,
    const QPoint *pos) {
  static_cast<Ownqdesigner_internal_ConnectionEdit *>(self)->Ownqdesigner_internal_ConnectionEdit::endConnection(
      target,
      *pos);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qcolor.h>
#include <QtCore/qlist.h>

//  reads the data member QUndoStack *
//      qdesigner_internal::ConnectionEdit::m_undo_stack
extern "C" Q_DECL_EXPORT
QUndoStack *ritual_get_18qdesigner_internal14ConnectionEdit12m_undo_stack(
    qdesigner_internal::ConnectionEdit *self) {
  return self->m_undo_stack;
}

//  writes the data member QUndoStack *
//      qdesigner_internal::ConnectionEdit::m_undo_stack
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal14ConnectionEdit12m_undo_stack(
    qdesigner_internal::ConnectionEdit *self,
    QUndoStack *value) {
  self->m_undo_stack = value;
}

//  reads the data member bool
//      qdesigner_internal::ConnectionEdit::m_enable_update_background
extern "C" Q_DECL_EXPORT
bool ritual_get_18qdesigner_internal14ConnectionEdit26m_enable_update_background(
    qdesigner_internal::ConnectionEdit *self) {
  return self->m_enable_update_background;
}

//  writes the data member bool
//      qdesigner_internal::ConnectionEdit::m_enable_update_background
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal14ConnectionEdit26m_enable_update_background(
    qdesigner_internal::ConnectionEdit *self,
    bool value) {
  self->m_enable_update_background = value;
}

//  reads the data member Connection *
//      qdesigner_internal::ConnectionEdit::m_tmp_con
extern "C" Q_DECL_EXPORT
qdesigner_internal::Connection *ritual_get_18qdesigner_internal14ConnectionEdit9m_tmp_con(
    qdesigner_internal::ConnectionEdit *self) {
  return self->m_tmp_con;
}

//  writes the data member Connection *
//      qdesigner_internal::ConnectionEdit::m_tmp_con
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal14ConnectionEdit9m_tmp_con(
    qdesigner_internal::ConnectionEdit *self,
    qdesigner_internal::Connection *value) {
  self->m_tmp_con = value;
}

//  reads the data member ConnectionList
//      qdesigner_internal::ConnectionEdit::m_con_list
extern "C" Q_DECL_EXPORT
QList<qdesigner_internal::Connection *> *ritual_get_18qdesigner_internal14ConnectionEdit10m_con_list(
    qdesigner_internal::ConnectionEdit *self) {
  return &self->m_con_list;
}

//  writes the data member ConnectionList
//      qdesigner_internal::ConnectionEdit::m_con_list
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal14ConnectionEdit10m_con_list(
    qdesigner_internal::ConnectionEdit *self,
    const QList<qdesigner_internal::Connection *> *value) {
  self->m_con_list = *value;
}

//  reads the data member bool
//      qdesigner_internal::ConnectionEdit::m_start_connection_on_drag
extern "C" Q_DECL_EXPORT
bool ritual_get_18qdesigner_internal14ConnectionEdit26m_start_connection_on_drag(
    qdesigner_internal::ConnectionEdit *self) {
  return self->m_start_connection_on_drag;
}

//  writes the data member bool
//      qdesigner_internal::ConnectionEdit::m_start_connection_on_drag
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal14ConnectionEdit26m_start_connection_on_drag(
    qdesigner_internal::ConnectionEdit *self,
    bool value) {
  self->m_start_connection_on_drag = value;
}

//  reads the data member EndPoint
//      qdesigner_internal::ConnectionEdit::m_end_point_under_mouse
extern "C" Q_DECL_EXPORT
qdesigner_internal::CETypes::EndPoint *ritual_get_18qdesigner_internal14ConnectionEdit23m_end_point_under_mouse(
    qdesigner_internal::ConnectionEdit *self) {
  return &self->m_end_point_under_mouse;
}

//  writes the data member EndPoint
//      qdesigner_internal::ConnectionEdit::m_end_point_under_mouse
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal14ConnectionEdit23m_end_point_under_mouse(
    qdesigner_internal::ConnectionEdit *self,
    const qdesigner_internal::CETypes::EndPoint *value) {
  self->m_end_point_under_mouse = *value;
}

//  reads the data member EndPoint
//      qdesigner_internal::ConnectionEdit::m_drag_end_point
extern "C" Q_DECL_EXPORT
qdesigner_internal::CETypes::EndPoint *ritual_get_18qdesigner_internal14ConnectionEdit16m_drag_end_point(
    qdesigner_internal::ConnectionEdit *self) {
  return &self->m_drag_end_point;
}

//  writes the data member EndPoint
//      qdesigner_internal::ConnectionEdit::m_drag_end_point
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal14ConnectionEdit16m_drag_end_point(
    qdesigner_internal::ConnectionEdit *self,
    const qdesigner_internal::CETypes::EndPoint *value) {
  self->m_drag_end_point = *value;
}

//  reads the data member QPoint
//      qdesigner_internal::ConnectionEdit::m_old_source_pos
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_18qdesigner_internal14ConnectionEdit16m_old_source_pos(
    qdesigner_internal::ConnectionEdit *self) {
  return &self->m_old_source_pos;
}

//  writes the data member QPoint
//      qdesigner_internal::ConnectionEdit::m_old_source_pos
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal14ConnectionEdit16m_old_source_pos(
    qdesigner_internal::ConnectionEdit *self,
    const QPoint *value) {
  self->m_old_source_pos = *value;
}

//  reads the data member QPoint
//      qdesigner_internal::ConnectionEdit::m_old_target_pos
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_18qdesigner_internal14ConnectionEdit16m_old_target_pos(
    qdesigner_internal::ConnectionEdit *self) {
  return &self->m_old_target_pos;
}

//  writes the data member QPoint
//      qdesigner_internal::ConnectionEdit::m_old_target_pos
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal14ConnectionEdit16m_old_target_pos(
    qdesigner_internal::ConnectionEdit *self,
    const QPoint *value) {
  self->m_old_target_pos = *value;
}

//  reads the data member const QColor
//      qdesigner_internal::ConnectionEdit::m_inactive_color
extern "C" Q_DECL_EXPORT
QColor *ritual_get_18qdesigner_internal14ConnectionEdit16m_inactive_color(
    qdesigner_internal::ConnectionEdit *self) {
  return new QColor(self->m_inactive_color);
}

//  reads the data member const QColor
//      qdesigner_internal::ConnectionEdit::m_active_color
extern "C" Q_DECL_EXPORT
QColor *ritual_get_18qdesigner_internal14ConnectionEdit14m_active_color(
    qdesigner_internal::ConnectionEdit *self) {
  return new QColor(self->m_active_color);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void qdesigner_internal::ConnectionEdit::createContextMenu(QMenu &menu)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal14ConnectionEdit17createContextMenuER5QMenu(
    qdesigner_internal::ConnectionEdit *self,
    QMenu *menu) {
  static_cast<Ownqdesigner_internal_ConnectionEdit *>(self)->Ownqdesigner_internal_ConnectionEdit::createContextMenu(
      *menu);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtWidgets/qwidget.h>

//  reads the data member QPointer<QWidget>
//      qdesigner_internal::ConnectionEdit::m_bg_widget
extern "C" Q_DECL_EXPORT
QWidget *ritual_get_18qdesigner_internal14ConnectionEdit11m_bg_widget(
    qdesigner_internal::ConnectionEdit *self) {
  return (self->m_bg_widget).data();
}

//  writes the data member QPointer<QWidget>
//      qdesigner_internal::ConnectionEdit::m_bg_widget
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal14ConnectionEdit11m_bg_widget(
    qdesigner_internal::ConnectionEdit *self,
    QWidget *value) {
  self->m_bg_widget = QPointer<QWidget>(value);
}

//  reads the data member QPointer<QWidget>
//      qdesigner_internal::ConnectionEdit::m_widget_under_mouse
extern "C" Q_DECL_EXPORT
QWidget *ritual_get_18qdesigner_internal14ConnectionEdit20m_widget_under_mouse(
    qdesigner_internal::ConnectionEdit *self) {
  return (self->m_widget_under_mouse).data();
}

//  writes the data member QPointer<QWidget>
//      qdesigner_internal::ConnectionEdit::m_widget_under_mouse
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal14ConnectionEdit20m_widget_under_mouse(
    qdesigner_internal::ConnectionEdit *self,
    QWidget *value) {
  self->m_widget_under_mouse = QPointer<QWidget>(value);
}
