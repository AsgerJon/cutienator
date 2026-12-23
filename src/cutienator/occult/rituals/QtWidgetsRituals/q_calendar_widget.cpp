//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qcalendarwidget.h, Qt 6.12.0. Changes made here are lost, save
//  the look at some properties ('cuteChecked'), written by hand on
//  2026-12-23, and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtGui/qtguiglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(calendarwidget)
#if QT_CONFIG(calendarwidget)
#include <QtWidgets/qcalendarwidget.h>
#include <QtCore/qstring.h>
#include <QtCore/qsize.h>
#include <QtCore/qdatetime.h>
#include <QtCore/qcalendar.h>
#include <QtGui/qtextformat.h>
#include <QtCore/qrect.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtCore/QMap>
#include <QtCore/QDate>
#include <QtGui/QTextCharFormat>

//  Only a class built on QCalendarWidget may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQCalendarWidget : QCalendarWidget {
  using QCalendarWidget::event;
  using QCalendarWidget::eventFilter;
  using QCalendarWidget::mousePressEvent;
  using QCalendarWidget::resizeEvent;
  using QCalendarWidget::keyPressEvent;
  using QCalendarWidget::paintCell;
};

//  A QCalendarWidget that Python can take functions over in. Every QCalendarWidget
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(calendarwidget)
typedef const QSize * (*CuteQCalendarWidgetCall0)(const void *, int *);
#endif  // QT_CONFIG(calendarwidget)
#if QT_CONFIG(calendarwidget)
typedef const QSize * (*CuteQCalendarWidgetCall1)(const void *, int *);
#endif  // QT_CONFIG(calendarwidget)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(calendarwidget)
typedef bool (*CuteQCalendarWidgetCall2)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(calendarwidget)
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(calendarwidget)
typedef bool (*CuteQCalendarWidgetCall3)(const void *, QObject *, QEvent *, int *);
#endif  // QT_CONFIG(calendarwidget)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(calendarwidget)
typedef void (*CuteQCalendarWidgetCall4)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(calendarwidget)
#if QT_CONFIG(calendarwidget)
typedef void (*CuteQCalendarWidgetCall5)(const void *, QResizeEvent *, int *);
#endif  // QT_CONFIG(calendarwidget)
#if QT_CONFIG(calendarwidget)
typedef void (*CuteQCalendarWidgetCall6)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(calendarwidget)
#if QT_CONFIG(calendarwidget)
typedef void (*CuteQCalendarWidgetCall7)(const void *, QPainter *, const QRect *, const QDate *, int *);
#endif  // QT_CONFIG(calendarwidget)
typedef int (*CuteQCalendarWidgetCall8)(const void *, int *);
typedef void (*CuteQCalendarWidgetCall9)(const void *, bool, int *);
typedef int (*CuteQCalendarWidgetCall10)(const void *, int, int *);
typedef bool (*CuteQCalendarWidgetCall11)(const void *, int *);
typedef void * (*CuteQCalendarWidgetCall12)(const void *, int *);
typedef void (*CuteQCalendarWidgetCall13)(const void *, QMouseEvent *, int *);
typedef void (*CuteQCalendarWidgetCall14)(const void *, QMouseEvent *, int *);
typedef void (*CuteQCalendarWidgetCall15)(const void *, QMouseEvent *, int *);
#if QT_CONFIG(wheelevent)
typedef void (*CuteQCalendarWidgetCall16)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(wheelevent)
typedef void (*CuteQCalendarWidgetCall17)(const void *, QKeyEvent *, int *);
typedef void (*CuteQCalendarWidgetCall18)(const void *, QFocusEvent *, int *);
typedef void (*CuteQCalendarWidgetCall19)(const void *, QFocusEvent *, int *);
typedef void (*CuteQCalendarWidgetCall20)(const void *, QEnterEvent *, int *);
typedef void (*CuteQCalendarWidgetCall21)(const void *, QEvent *, int *);
typedef void (*CuteQCalendarWidgetCall22)(const void *, QPaintEvent *, int *);
typedef void (*CuteQCalendarWidgetCall23)(const void *, QMoveEvent *, int *);
typedef void (*CuteQCalendarWidgetCall24)(const void *, QCloseEvent *, int *);
#if !defined(QT_NO_CONTEXTMENU)
typedef void (*CuteQCalendarWidgetCall25)(const void *, QContextMenuEvent *, int *);
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(tabletevent)
typedef void (*CuteQCalendarWidgetCall26)(const void *, QTabletEvent *, int *);
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
typedef void (*CuteQCalendarWidgetCall27)(const void *, QActionEvent *, int *);
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQCalendarWidgetCall28)(const void *, QDragEnterEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQCalendarWidgetCall29)(const void *, QDragMoveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQCalendarWidgetCall30)(const void *, QDragLeaveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQCalendarWidgetCall31)(const void *, QDropEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
typedef void (*CuteQCalendarWidgetCall32)(const void *, QShowEvent *, int *);
typedef void (*CuteQCalendarWidgetCall33)(const void *, QHideEvent *, int *);
typedef bool (*CuteQCalendarWidgetCall34)(const void *, const QByteArray *, void *, qintptr *, int *);
typedef void (*CuteQCalendarWidgetCall35)(const void *, QEvent *, int *);
typedef int (*CuteQCalendarWidgetCall36)(const void *, int, int *);
typedef void (*CuteQCalendarWidgetCall37)(const void *, QPainter *, int *);
typedef void * (*CuteQCalendarWidgetCall38)(const void *, QPoint *, int *);
typedef void * (*CuteQCalendarWidgetCall39)(const void *, int *);
typedef void (*CuteQCalendarWidgetCall40)(const void *, QInputMethodEvent *, int *);
typedef const QVariant * (*CuteQCalendarWidgetCall41)(const void *, int, int *);
typedef bool (*CuteQCalendarWidgetCall42)(const void *, bool, int *);
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCalendarWidgetCall43)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCalendarWidgetCall44)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCalendarWidgetCall45)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCalendarWidgetCall46)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCalendarWidgetCall47)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQCalendarWidget : public QCalendarWidget {
public:
  using QCalendarWidget::QCalendarWidget;
  void *taken[48] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(calendarwidget)
    if (!std::strcmp(key, "_ZNK7QWidget8sizeHintEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(calendarwidget)
#if QT_CONFIG(calendarwidget)
    if (!std::strcmp(key, "_ZNK7QWidget15minimumSizeHintEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(calendarwidget)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(calendarwidget)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(calendarwidget)
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(calendarwidget)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(calendarwidget)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(calendarwidget)
    if (!std::strcmp(key, "_ZN7QWidget15mousePressEventEP11QMouseEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(calendarwidget)
#if QT_CONFIG(calendarwidget)
    if (!std::strcmp(key, "_ZN7QWidget11resizeEventEP12QResizeEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(calendarwidget)
#if QT_CONFIG(calendarwidget)
    if (!std::strcmp(key, "_ZN7QWidget13keyPressEventEP9QKeyEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(calendarwidget)
#if QT_CONFIG(calendarwidget)
    if (!std::strcmp(key, "_ZNK15QCalendarWidget9paintCellEP8QPainterRK5QRect5QDate")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(calendarwidget)
    if (!std::strcmp(key, "_ZNK12QPaintDevice7devTypeEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10setVisibleEb")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget14heightForWidthEi")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget17hasHeightForWidthEv")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11paintEngineEv")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget17mouseReleaseEventEP11QMouseEvent")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget21mouseDoubleClickEventEP11QMouseEvent")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget14mouseMoveEventEP11QMouseEvent")) {
      taken[15] = call;
      return true;
    }
#if QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWidget10wheelEventEP11QWheelEvent")) {
      taken[16] = call;
      return true;
    }
#endif  // QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWidget15keyReleaseEventEP9QKeyEvent")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget12focusInEventEP11QFocusEvent")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget13focusOutEventEP11QFocusEvent")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10enterEventEP11QEnterEvent")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10leaveEventEP6QEvent")) {
      taken[21] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10paintEventEP11QPaintEvent")) {
      taken[22] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget9moveEventEP10QMoveEvent")) {
      taken[23] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10closeEventEP11QCloseEvent")) {
      taken[24] = call;
      return true;
    }
#if !defined(QT_NO_CONTEXTMENU)
    if (!std::strcmp(key, "_ZN7QWidget16contextMenuEventEP17QContextMenuEvent")) {
      taken[25] = call;
      return true;
    }
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(tabletevent)
    if (!std::strcmp(key, "_ZN7QWidget11tabletEventEP12QTabletEvent")) {
      taken[26] = call;
      return true;
    }
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
    if (!std::strcmp(key, "_ZN7QWidget11actionEventEP12QActionEvent")) {
      taken[27] = call;
      return true;
    }
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget14dragEnterEventEP15QDragEnterEvent")) {
      taken[28] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget13dragMoveEventEP14QDragMoveEvent")) {
      taken[29] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget14dragLeaveEventEP15QDragLeaveEvent")) {
      taken[30] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget9dropEventEP10QDropEvent")) {
      taken[31] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget9showEventEP10QShowEvent")) {
      taken[32] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget9hideEventEP10QHideEvent")) {
      taken[33] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget11nativeEventERK10QByteArrayPvPx")) {
      taken[34] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget11changeEventEP6QEvent")) {
      taken[35] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice6metricENS_17PaintDeviceMetricE")) {
      taken[36] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11initPainterEP8QPainter")) {
      taken[37] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice10redirectedEP6QPoint")) {
      taken[38] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice13sharedPainterEv")) {
      taken[39] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget16inputMethodEventEP17QInputMethodEvent")) {
      taken[40] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget16inputMethodQueryEN2Qt16InputMethodQueryE")) {
      taken[41] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget18focusNextPrevChildEb")) {
      taken[42] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[43] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[44] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[45] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[46] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[47] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if QT_CONFIG(calendarwidget)
  //  QSize QCalendarWidget::sizeHint() const
  QSize sizeHint() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQCalendarWidgetCall0 cuteCall = reinterpret_cast<CuteQCalendarWidgetCall0>(taken[0]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QCalendarWidget::sizeHint();
  }
#endif  // QT_CONFIG(calendarwidget)

#if QT_CONFIG(calendarwidget)
  //  QSize QCalendarWidget::minimumSizeHint() const
  QSize minimumSizeHint() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQCalendarWidgetCall1 cuteCall = reinterpret_cast<CuteQCalendarWidgetCall1>(taken[1]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QCalendarWidget::minimumSizeHint();
  }
#endif  // QT_CONFIG(calendarwidget)

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(calendarwidget)
  //  bool QCalendarWidget::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQCalendarWidgetCall2 cuteCall = reinterpret_cast<CuteQCalendarWidgetCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QCalendarWidget::event(event);
  }
#endif  // QT_CONFIG(calendarwidget)
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(calendarwidget)
  //  bool QCalendarWidget::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQCalendarWidgetCall3 cuteCall = reinterpret_cast<CuteQCalendarWidgetCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QCalendarWidget::eventFilter(watched, event);
  }
#endif  // QT_CONFIG(calendarwidget)
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(calendarwidget)
  //  void QCalendarWidget::mousePressEvent(QMouseEvent *event)
  void mousePressEvent(QMouseEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQCalendarWidgetCall4 cuteCall = reinterpret_cast<CuteQCalendarWidgetCall4>(taken[4]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QCalendarWidget::mousePressEvent(event);
  }
#endif  // QT_CONFIG(calendarwidget)

#if QT_CONFIG(calendarwidget)
  //  void QCalendarWidget::resizeEvent(QResizeEvent *event)
  void resizeEvent(QResizeEvent *event) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQCalendarWidgetCall5 cuteCall = reinterpret_cast<CuteQCalendarWidgetCall5>(taken[5]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QCalendarWidget::resizeEvent(event);
  }
#endif  // QT_CONFIG(calendarwidget)

#if QT_CONFIG(calendarwidget)
  //  void QCalendarWidget::keyPressEvent(QKeyEvent *event)
  void keyPressEvent(QKeyEvent *event) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQCalendarWidgetCall6 cuteCall = reinterpret_cast<CuteQCalendarWidgetCall6>(taken[6]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QCalendarWidget::keyPressEvent(event);
  }
#endif  // QT_CONFIG(calendarwidget)

#if QT_CONFIG(calendarwidget)
  //  void QCalendarWidget::paintCell(QPainter *painter, const QRect &rect,
  //      QDate date) const
  void paintCell(
      QPainter *painter,
      const QRect &rect,
      QDate date) const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQCalendarWidgetCall7 cuteCall = reinterpret_cast<CuteQCalendarWidgetCall7>(taken[7]);
      cuteCall(this, painter, &rect, &date, &cuteHandled);
      if (cuteHandled) return;
    }
    QCalendarWidget::paintCell(painter, rect, date);
  }
#endif  // QT_CONFIG(calendarwidget)

  //  int QWidget::devType() const
  int devType() const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQCalendarWidgetCall8 cuteCall = reinterpret_cast<CuteQCalendarWidgetCall8>(taken[8]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::devType();
  }

  //  void QWidget::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQCalendarWidgetCall9 cuteCall = reinterpret_cast<CuteQCalendarWidgetCall9>(taken[9]);
      cuteCall(this, visible, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::setVisible(visible);
  }

  //  int QWidget::heightForWidth(int a0) const
  int heightForWidth(int a0) const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQCalendarWidgetCall10 cuteCall = reinterpret_cast<CuteQCalendarWidgetCall10>(taken[10]);
      int cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::heightForWidth(a0);
  }

  //  bool QWidget::hasHeightForWidth() const
  bool hasHeightForWidth() const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQCalendarWidgetCall11 cuteCall = reinterpret_cast<CuteQCalendarWidgetCall11>(taken[11]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::hasHeightForWidth();
  }

  //  QPaintEngine *QWidget::paintEngine() const
  QPaintEngine *paintEngine() const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQCalendarWidgetCall12 cuteCall = reinterpret_cast<CuteQCalendarWidgetCall12>(taken[12]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintEngine *>(cuteGiven);
    }
    return QWidget::paintEngine();
  }

  //  void QWidget::mouseReleaseEvent(QMouseEvent *event)
  void mouseReleaseEvent(QMouseEvent *event) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQCalendarWidgetCall13 cuteCall = reinterpret_cast<CuteQCalendarWidgetCall13>(taken[13]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseReleaseEvent(event);
  }

  //  void QWidget::mouseDoubleClickEvent(QMouseEvent *event)
  void mouseDoubleClickEvent(QMouseEvent *event) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQCalendarWidgetCall14 cuteCall = reinterpret_cast<CuteQCalendarWidgetCall14>(taken[14]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseDoubleClickEvent(event);
  }

  //  void QWidget::mouseMoveEvent(QMouseEvent *event)
  void mouseMoveEvent(QMouseEvent *event) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQCalendarWidgetCall15 cuteCall = reinterpret_cast<CuteQCalendarWidgetCall15>(taken[15]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseMoveEvent(event);
  }

#if QT_CONFIG(wheelevent)
  //  void QWidget::wheelEvent(QWheelEvent *event)
  void wheelEvent(QWheelEvent *event) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQCalendarWidgetCall16 cuteCall = reinterpret_cast<CuteQCalendarWidgetCall16>(taken[16]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::wheelEvent(event);
  }
#endif  // QT_CONFIG(wheelevent)

  //  void QWidget::keyReleaseEvent(QKeyEvent *event)
  void keyReleaseEvent(QKeyEvent *event) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQCalendarWidgetCall17 cuteCall = reinterpret_cast<CuteQCalendarWidgetCall17>(taken[17]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::keyReleaseEvent(event);
  }

  //  void QWidget::focusInEvent(QFocusEvent *event)
  void focusInEvent(QFocusEvent *event) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQCalendarWidgetCall18 cuteCall = reinterpret_cast<CuteQCalendarWidgetCall18>(taken[18]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusInEvent(event);
  }

  //  void QWidget::focusOutEvent(QFocusEvent *event)
  void focusOutEvent(QFocusEvent *event) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQCalendarWidgetCall19 cuteCall = reinterpret_cast<CuteQCalendarWidgetCall19>(taken[19]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusOutEvent(event);
  }

  //  void QWidget::enterEvent(QEnterEvent *event)
  void enterEvent(QEnterEvent *event) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQCalendarWidgetCall20 cuteCall = reinterpret_cast<CuteQCalendarWidgetCall20>(taken[20]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::enterEvent(event);
  }

  //  void QWidget::leaveEvent(QEvent *event)
  void leaveEvent(QEvent *event) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQCalendarWidgetCall21 cuteCall = reinterpret_cast<CuteQCalendarWidgetCall21>(taken[21]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::leaveEvent(event);
  }

  //  void QWidget::paintEvent(QPaintEvent *event)
  void paintEvent(QPaintEvent *event) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQCalendarWidgetCall22 cuteCall = reinterpret_cast<CuteQCalendarWidgetCall22>(taken[22]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::paintEvent(event);
  }

  //  void QWidget::moveEvent(QMoveEvent *event)
  void moveEvent(QMoveEvent *event) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQCalendarWidgetCall23 cuteCall = reinterpret_cast<CuteQCalendarWidgetCall23>(taken[23]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::moveEvent(event);
  }

  //  void QWidget::closeEvent(QCloseEvent *event)
  void closeEvent(QCloseEvent *event) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQCalendarWidgetCall24 cuteCall = reinterpret_cast<CuteQCalendarWidgetCall24>(taken[24]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::closeEvent(event);
  }

#if !defined(QT_NO_CONTEXTMENU)
  //  void QWidget::contextMenuEvent(QContextMenuEvent *event)
  void contextMenuEvent(QContextMenuEvent *event) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQCalendarWidgetCall25 cuteCall = reinterpret_cast<CuteQCalendarWidgetCall25>(taken[25]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::contextMenuEvent(event);
  }
#endif  // !defined(QT_NO_CONTEXTMENU)

#if QT_CONFIG(tabletevent)
  //  void QWidget::tabletEvent(QTabletEvent *event)
  void tabletEvent(QTabletEvent *event) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQCalendarWidgetCall26 cuteCall = reinterpret_cast<CuteQCalendarWidgetCall26>(taken[26]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::tabletEvent(event);
  }
#endif  // QT_CONFIG(tabletevent)

#if !defined(QT_NO_ACTION)
  //  void QWidget::actionEvent(QActionEvent *event)
  void actionEvent(QActionEvent *event) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQCalendarWidgetCall27 cuteCall = reinterpret_cast<CuteQCalendarWidgetCall27>(taken[27]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::actionEvent(event);
  }
#endif  // !defined(QT_NO_ACTION)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragEnterEvent(QDragEnterEvent *event)
  void dragEnterEvent(QDragEnterEvent *event) override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQCalendarWidgetCall28 cuteCall = reinterpret_cast<CuteQCalendarWidgetCall28>(taken[28]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragEnterEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragMoveEvent(QDragMoveEvent *event)
  void dragMoveEvent(QDragMoveEvent *event) override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQCalendarWidgetCall29 cuteCall = reinterpret_cast<CuteQCalendarWidgetCall29>(taken[29]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragMoveEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragLeaveEvent(QDragLeaveEvent *event)
  void dragLeaveEvent(QDragLeaveEvent *event) override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQCalendarWidgetCall30 cuteCall = reinterpret_cast<CuteQCalendarWidgetCall30>(taken[30]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragLeaveEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dropEvent(QDropEvent *event)
  void dropEvent(QDropEvent *event) override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQCalendarWidgetCall31 cuteCall = reinterpret_cast<CuteQCalendarWidgetCall31>(taken[31]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dropEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

  //  void QWidget::showEvent(QShowEvent *event)
  void showEvent(QShowEvent *event) override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQCalendarWidgetCall32 cuteCall = reinterpret_cast<CuteQCalendarWidgetCall32>(taken[32]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::showEvent(event);
  }

  //  void QWidget::hideEvent(QHideEvent *event)
  void hideEvent(QHideEvent *event) override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQCalendarWidgetCall33 cuteCall = reinterpret_cast<CuteQCalendarWidgetCall33>(taken[33]);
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
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQCalendarWidgetCall34 cuteCall = reinterpret_cast<CuteQCalendarWidgetCall34>(taken[34]);
      bool cuteGiven = cuteCall(this, &eventType, message, result, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::nativeEvent(eventType, message, result);
  }

  //  void QWidget::changeEvent(QEvent *a0)
  void changeEvent(QEvent *a0) override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQCalendarWidgetCall35 cuteCall = reinterpret_cast<CuteQCalendarWidgetCall35>(taken[35]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::changeEvent(a0);
  }

  //  int QWidget::metric(PaintDeviceMetric a0) const
  int metric(QPaintDevice::PaintDeviceMetric a0) const override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQCalendarWidgetCall36 cuteCall = reinterpret_cast<CuteQCalendarWidgetCall36>(taken[36]);
      int cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::metric(a0);
  }

  //  void QWidget::initPainter(QPainter *painter) const
  void initPainter(QPainter *painter) const override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQCalendarWidgetCall37 cuteCall = reinterpret_cast<CuteQCalendarWidgetCall37>(taken[37]);
      cuteCall(this, painter, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::initPainter(painter);
  }

  //  QPaintDevice *QWidget::redirected(QPoint *offset) const
  QPaintDevice *redirected(QPoint *offset) const override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQCalendarWidgetCall38 cuteCall = reinterpret_cast<CuteQCalendarWidgetCall38>(taken[38]);
      void * cuteGiven = cuteCall(this, offset, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintDevice *>(cuteGiven);
    }
    return QWidget::redirected(offset);
  }

  //  QPainter *QWidget::sharedPainter() const
  QPainter *sharedPainter() const override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQCalendarWidgetCall39 cuteCall = reinterpret_cast<CuteQCalendarWidgetCall39>(taken[39]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPainter *>(cuteGiven);
    }
    return QWidget::sharedPainter();
  }

  //  void QWidget::inputMethodEvent(QInputMethodEvent *a0)
  void inputMethodEvent(QInputMethodEvent *a0) override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQCalendarWidgetCall40 cuteCall = reinterpret_cast<CuteQCalendarWidgetCall40>(taken[40]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::inputMethodEvent(a0);
  }

  //  QVariant QWidget::inputMethodQuery(Qt::InputMethodQuery a0) const
  QVariant inputMethodQuery(Qt::InputMethodQuery a0) const override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQCalendarWidgetCall41 cuteCall = reinterpret_cast<CuteQCalendarWidgetCall41>(taken[41]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::inputMethodQuery(a0);
  }

  //  bool QWidget::focusNextPrevChild(bool next)
  bool focusNextPrevChild(bool next) override {
    if (taken[42]) {
      int cuteHandled = 0;
      CuteQCalendarWidgetCall42 cuteCall = reinterpret_cast<CuteQCalendarWidgetCall42>(taken[42]);
      bool cuteGiven = cuteCall(this, next, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::focusNextPrevChild(next);
  }

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[43]) {
      int cuteHandled = 0;
      CuteQCalendarWidgetCall43 cuteCall = reinterpret_cast<CuteQCalendarWidgetCall43>(taken[43]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[44]) {
      int cuteHandled = 0;
      CuteQCalendarWidgetCall44 cuteCall = reinterpret_cast<CuteQCalendarWidgetCall44>(taken[44]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[45]) {
      int cuteHandled = 0;
      CuteQCalendarWidgetCall45 cuteCall = reinterpret_cast<CuteQCalendarWidgetCall45>(taken[45]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[46]) {
      int cuteHandled = 0;
      CuteQCalendarWidgetCall46 cuteCall = reinterpret_cast<CuteQCalendarWidgetCall46>(taken[46]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[47]) {
      int cuteHandled = 0;
      CuteQCalendarWidgetCall47 cuteCall = reinterpret_cast<CuteQCalendarWidgetCall47>(taken[47]);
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
  //  By hand on 2026-12-23 (the ledger's P250): what asks the cute class
  //  before Qt reads or writes some properties, and the list of these; see
  //  'cuteCheckedProperty' of cute_slot_object.
  bool (*cuteChecked)(QObject *, const void *, QMetaObject::Call, int,
                      void **) = nullptr;
  const void *cuteCheckedList = nullptr;

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : QCalendarWidget::metaObject();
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
    //  By hand on 2026-12-23: that function and its list, and each read
    //  and write of a property handed to it.
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757467) {
      cuteChecked = reinterpret_cast<bool (*)(
          QObject *, const void *, QMetaObject::Call, int, void **)>(
          cuteArguments[0]);
      cuteCheckedList = cuteArguments[1];
      return 1;
    }
    if (cuteChecked
        && cuteChecked(this, cuteCheckedList, cuteKind, cuteIndex,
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
    return QCalendarWidget::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QCalendarWidget::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK15QCalendarWidget10metaObjectEv(
    const QCalendarWidget *self) {
  return self->metaObject();
}

//  void *QCalendarWidget::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN15QCalendarWidget11qt_metacastEPKc(
    QCalendarWidget *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QCalendarWidget::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN15QCalendarWidget11qt_metacallEN11QMetaObject4CallEiPPv(
    QCalendarWidget *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QCalendarWidget::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN15QCalendarWidget2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QCalendarWidget::tr(s, c, n));
}

//  QCalendarWidget::QCalendarWidget(QWidget *parent)
extern "C" Q_DECL_EXPORT
QCalendarWidget *ritual_ZN15QCalendarWidgetC1EP7QWidget(QWidget *parent) {
  return new CuteQCalendarWidget(parent);
}

//  QCalendarWidget::~QCalendarWidget()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QCalendarWidgetD1Ev(QCalendarWidget *self) {
  delete self;
}

//  QSize QCalendarWidget::sizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK15QCalendarWidget8sizeHintEv(const QCalendarWidget *self) {
  return new QSize(self->sizeHint());
}

//  QSize QCalendarWidget::minimumSizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK15QCalendarWidget15minimumSizeHintEv(
    const QCalendarWidget *self) {
  return new QSize(self->minimumSizeHint());
}

//  QDate QCalendarWidget::selectedDate() const
extern "C" Q_DECL_EXPORT
QDate *ritual_ZNK15QCalendarWidget12selectedDateEv(
    const QCalendarWidget *self) {
  return new QDate(self->selectedDate());
}

//  int QCalendarWidget::yearShown() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QCalendarWidget9yearShownEv(const QCalendarWidget *self) {
  return self->yearShown();
}

//  int QCalendarWidget::monthShown() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QCalendarWidget10monthShownEv(const QCalendarWidget *self) {
  return self->monthShown();
}

//  QDate QCalendarWidget::minimumDate() const
extern "C" Q_DECL_EXPORT
QDate *ritual_ZNK15QCalendarWidget11minimumDateEv(
    const QCalendarWidget *self) {
  return new QDate(self->minimumDate());
}

//  void QCalendarWidget::setMinimumDate(QDate date)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QCalendarWidget14setMinimumDateE5QDate(
    QCalendarWidget *self,
    const QDate *date) {
  self->setMinimumDate(*date);
}

//  void QCalendarWidget::clearMinimumDate()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QCalendarWidget16clearMinimumDateEv(QCalendarWidget *self) {
  self->clearMinimumDate();
}

//  QDate QCalendarWidget::maximumDate() const
extern "C" Q_DECL_EXPORT
QDate *ritual_ZNK15QCalendarWidget11maximumDateEv(
    const QCalendarWidget *self) {
  return new QDate(self->maximumDate());
}

//  void QCalendarWidget::setMaximumDate(QDate date)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QCalendarWidget14setMaximumDateE5QDate(
    QCalendarWidget *self,
    const QDate *date) {
  self->setMaximumDate(*date);
}

//  void QCalendarWidget::clearMaximumDate()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QCalendarWidget16clearMaximumDateEv(QCalendarWidget *self) {
  self->clearMaximumDate();
}

//  Qt::DayOfWeek QCalendarWidget::firstDayOfWeek() const
extern "C" Q_DECL_EXPORT
Qt::DayOfWeek ritual_ZNK15QCalendarWidget14firstDayOfWeekEv(
    const QCalendarWidget *self) {
  return self->firstDayOfWeek();
}

//  void QCalendarWidget::setFirstDayOfWeek(Qt::DayOfWeek dayOfWeek)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QCalendarWidget17setFirstDayOfWeekEN2Qt9DayOfWeekE(
    QCalendarWidget *self,
    Qt::DayOfWeek dayOfWeek) {
  self->setFirstDayOfWeek(dayOfWeek);
}

//  bool QCalendarWidget::isNavigationBarVisible() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QCalendarWidget22isNavigationBarVisibleEv(
    const QCalendarWidget *self) {
  return self->isNavigationBarVisible();
}

//  bool QCalendarWidget::isGridVisible() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QCalendarWidget13isGridVisibleEv(
    const QCalendarWidget *self) {
  return self->isGridVisible();
}

//  QCalendar QCalendarWidget::calendar() const
extern "C" Q_DECL_EXPORT
QCalendar *ritual_ZNK15QCalendarWidget8calendarEv(
    const QCalendarWidget *self) {
  return new QCalendar(self->calendar());
}

//  void QCalendarWidget::setCalendar(QCalendar calendar)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QCalendarWidget11setCalendarE9QCalendar(
    QCalendarWidget *self,
    const QCalendar *calendar) {
  self->setCalendar(*calendar);
}

//  SelectionMode QCalendarWidget::selectionMode() const
extern "C" Q_DECL_EXPORT
QCalendarWidget::SelectionMode ritual_ZNK15QCalendarWidget13selectionModeEv(
    const QCalendarWidget *self) {
  return self->selectionMode();
}

//  void QCalendarWidget::setSelectionMode(SelectionMode mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QCalendarWidget16setSelectionModeENS_13SelectionModeE(
    QCalendarWidget *self,
    QCalendarWidget::SelectionMode mode) {
  self->setSelectionMode(mode);
}

//  HorizontalHeaderFormat QCalendarWidget::horizontalHeaderFormat() const
extern "C" Q_DECL_EXPORT
QCalendarWidget::HorizontalHeaderFormat ritual_ZNK15QCalendarWidget22horizontalHeaderFormatEv(
    const QCalendarWidget *self) {
  return self->horizontalHeaderFormat();
}

//  void QCalendarWidget::setHorizontalHeaderFormat(HorizontalHeaderFormat
//      format)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QCalendarWidget25setHorizontalHeaderFormatENS_22HorizontalHeaderFormatE(
    QCalendarWidget *self,
    QCalendarWidget::HorizontalHeaderFormat format) {
  self->setHorizontalHeaderFormat(format);
}

//  VerticalHeaderFormat QCalendarWidget::verticalHeaderFormat() const
extern "C" Q_DECL_EXPORT
QCalendarWidget::VerticalHeaderFormat ritual_ZNK15QCalendarWidget20verticalHeaderFormatEv(
    const QCalendarWidget *self) {
  return self->verticalHeaderFormat();
}

//  void QCalendarWidget::setVerticalHeaderFormat(VerticalHeaderFormat
//      format)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QCalendarWidget23setVerticalHeaderFormatENS_20VerticalHeaderFormatE(
    QCalendarWidget *self,
    QCalendarWidget::VerticalHeaderFormat format) {
  self->setVerticalHeaderFormat(format);
}

//  QTextCharFormat QCalendarWidget::headerTextFormat() const
extern "C" Q_DECL_EXPORT
QTextCharFormat *ritual_ZNK15QCalendarWidget16headerTextFormatEv(
    const QCalendarWidget *self) {
  return new QTextCharFormat(self->headerTextFormat());
}

//  void QCalendarWidget::setHeaderTextFormat(const QTextCharFormat &format)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QCalendarWidget19setHeaderTextFormatERK15QTextCharFormat(
    QCalendarWidget *self,
    const QTextCharFormat *format) {
  self->setHeaderTextFormat(*format);
}

//  QTextCharFormat QCalendarWidget::weekdayTextFormat(Qt::DayOfWeek
//      dayOfWeek) const
extern "C" Q_DECL_EXPORT
QTextCharFormat *ritual_ZNK15QCalendarWidget17weekdayTextFormatEN2Qt9DayOfWeekE(
    const QCalendarWidget *self,
    Qt::DayOfWeek dayOfWeek) {
  return new QTextCharFormat(self->weekdayTextFormat(dayOfWeek));
}

//  void QCalendarWidget::setWeekdayTextFormat(Qt::DayOfWeek dayOfWeek, const
//      QTextCharFormat &format)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QCalendarWidget20setWeekdayTextFormatEN2Qt9DayOfWeekERK15QTextCharFormat(
    QCalendarWidget *self,
    Qt::DayOfWeek dayOfWeek,
    const QTextCharFormat *format) {
  self->setWeekdayTextFormat(dayOfWeek, *format);
}

//  QMap<QDate, QTextCharFormat> QCalendarWidget::dateTextFormat() const
extern "C" Q_DECL_EXPORT
QMap<QDate, QTextCharFormat> *ritual_ZNK15QCalendarWidget14dateTextFormatEv(
    const QCalendarWidget *self) {
  return new QMap<QDate, QTextCharFormat>(self->dateTextFormat());
}

//  QTextCharFormat QCalendarWidget::dateTextFormat(QDate date) const
extern "C" Q_DECL_EXPORT
QTextCharFormat *ritual_ZNK15QCalendarWidget14dateTextFormatE5QDate(
    const QCalendarWidget *self,
    const QDate *date) {
  return new QTextCharFormat(self->dateTextFormat(*date));
}

//  void QCalendarWidget::setDateTextFormat(QDate date, const QTextCharFormat
//      &format)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QCalendarWidget17setDateTextFormatE5QDateRK15QTextCharFormat(
    QCalendarWidget *self,
    const QDate *date,
    const QTextCharFormat *format) {
  self->setDateTextFormat(*date, *format);
}

//  bool QCalendarWidget::isDateEditEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QCalendarWidget17isDateEditEnabledEv(
    const QCalendarWidget *self) {
  return self->isDateEditEnabled();
}

//  void QCalendarWidget::setDateEditEnabled(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QCalendarWidget18setDateEditEnabledEb(
    QCalendarWidget *self,
    bool enable) {
  self->setDateEditEnabled(enable);
}

//  int QCalendarWidget::dateEditAcceptDelay() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QCalendarWidget19dateEditAcceptDelayEv(
    const QCalendarWidget *self) {
  return self->dateEditAcceptDelay();
}

//  void QCalendarWidget::setDateEditAcceptDelay(int delay)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QCalendarWidget22setDateEditAcceptDelayEi(
    QCalendarWidget *self,
    int delay) {
  self->setDateEditAcceptDelay(delay);
}

//  bool QCalendarWidget::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QCalendarWidget5eventEP6QEvent(
    QCalendarWidget *self,
    QEvent *event) {
  return self->event(event);
}

//  bool QCalendarWidget::eventFilter(QObject *watched, QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QCalendarWidget11eventFilterEP7QObjectP6QEvent(
    QCalendarWidget *self,
    QObject *watched,
    QEvent *event) {
  return self->eventFilter(watched, event);
}

//  void QCalendarWidget::mousePressEvent(QMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QCalendarWidget15mousePressEventEP11QMouseEvent(
    QCalendarWidget *self,
    QMouseEvent *event) {
  self->mousePressEvent(event);
}

//  void QCalendarWidget::resizeEvent(QResizeEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QCalendarWidget11resizeEventEP12QResizeEvent(
    QCalendarWidget *self,
    QResizeEvent *event) {
  self->resizeEvent(event);
}

//  void QCalendarWidget::keyPressEvent(QKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QCalendarWidget13keyPressEventEP9QKeyEvent(
    QCalendarWidget *self,
    QKeyEvent *event) {
  self->keyPressEvent(event);
}

//  void QCalendarWidget::paintCell(QPainter *painter, const QRect &rect,
//      QDate date) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK15QCalendarWidget9paintCellEP8QPainterRK5QRect5QDate(
    const QCalendarWidget *self,
    QPainter *painter,
    const QRect *rect,
    const QDate *date) {
  self->paintCell(painter, *rect, *date);
}

//  void QCalendarWidget::updateCell(QDate date)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QCalendarWidget10updateCellE5QDate(
    QCalendarWidget *self,
    const QDate *date) {
  self->updateCell(*date);
}

//  void QCalendarWidget::updateCells()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QCalendarWidget11updateCellsEv(QCalendarWidget *self) {
  self->updateCells();
}

//  void QCalendarWidget::setSelectedDate(QDate date)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QCalendarWidget15setSelectedDateE5QDate(
    QCalendarWidget *self,
    const QDate *date) {
  self->setSelectedDate(*date);
}

//  void QCalendarWidget::setDateRange(QDate min, QDate max)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QCalendarWidget12setDateRangeE5QDateS0_(
    QCalendarWidget *self,
    const QDate *min,
    const QDate *max) {
  self->setDateRange(*min, *max);
}

//  void QCalendarWidget::setCurrentPage(int year, int month)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QCalendarWidget14setCurrentPageEii(
    QCalendarWidget *self,
    int year,
    int month) {
  self->setCurrentPage(year, month);
}

//  void QCalendarWidget::setGridVisible(bool show)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QCalendarWidget14setGridVisibleEb(
    QCalendarWidget *self,
    bool show) {
  self->setGridVisible(show);
}

//  void QCalendarWidget::setNavigationBarVisible(bool visible)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QCalendarWidget23setNavigationBarVisibleEb(
    QCalendarWidget *self,
    bool visible) {
  self->setNavigationBarVisible(visible);
}

//  void QCalendarWidget::showNextMonth()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QCalendarWidget13showNextMonthEv(QCalendarWidget *self) {
  self->showNextMonth();
}

//  void QCalendarWidget::showPreviousMonth()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QCalendarWidget17showPreviousMonthEv(QCalendarWidget *self) {
  self->showPreviousMonth();
}

//  void QCalendarWidget::showNextYear()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QCalendarWidget12showNextYearEv(QCalendarWidget *self) {
  self->showNextYear();
}

//  void QCalendarWidget::showPreviousYear()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QCalendarWidget16showPreviousYearEv(QCalendarWidget *self) {
  self->showPreviousYear();
}

//  void QCalendarWidget::showSelectedDate()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QCalendarWidget16showSelectedDateEv(QCalendarWidget *self) {
  self->showSelectedDate();
}

//  void QCalendarWidget::showToday()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QCalendarWidget9showTodayEv(QCalendarWidget *self) {
  self->showToday();
}

//  void QCalendarWidget::selectionChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QCalendarWidget16selectionChangedEv(QCalendarWidget *self) {
  self->selectionChanged();
}

//  void QCalendarWidget::clicked(QDate date)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QCalendarWidget7clickedE5QDate(
    QCalendarWidget *self,
    const QDate *date) {
  self->clicked(*date);
}

//  void QCalendarWidget::activated(QDate date)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QCalendarWidget9activatedE5QDate(
    QCalendarWidget *self,
    const QDate *date) {
  self->activated(*date);
}

//  void QCalendarWidget::currentPageChanged(int year, int month)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QCalendarWidget18currentPageChangedEii(
    QCalendarWidget *self,
    int year,
    int month) {
  self->currentPageChanged(year, month);
}



//  a Python function taken by a CuteQCalendarWidget, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QCalendarWidget(
    QCalendarWidget *self,
    const char *key,
    void *call) {
  return static_cast<CuteQCalendarWidget *>(self)->take(key, call);
}

//  the method list moc wrote for QCalendarWidget, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QCalendarWidget() {
  return &QCalendarWidget::staticMetaObject;
}

//  QSize QCalendarWidget::sizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_own_ZNK15QCalendarWidget8sizeHintEv(
    const QCalendarWidget *self) {
  return new QSize(self->QCalendarWidget::sizeHint());
}

//  QSize QCalendarWidget::minimumSizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_own_ZNK15QCalendarWidget15minimumSizeHintEv(
    const QCalendarWidget *self) {
  return new QSize(self->QCalendarWidget::minimumSizeHint());
}

//  bool QCalendarWidget::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN15QCalendarWidget5eventEP6QEvent(
    QCalendarWidget *self,
    QEvent *event) {
  return static_cast<OwnQCalendarWidget *>(self)->OwnQCalendarWidget::event(
      event);
}

//  bool QCalendarWidget::eventFilter(QObject *watched, QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN15QCalendarWidget11eventFilterEP7QObjectP6QEvent(
    QCalendarWidget *self,
    QObject *watched,
    QEvent *event) {
  return static_cast<OwnQCalendarWidget *>(self)->OwnQCalendarWidget::eventFilter(
      watched,
      event);
}

//  void QCalendarWidget::mousePressEvent(QMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QCalendarWidget15mousePressEventEP11QMouseEvent(
    QCalendarWidget *self,
    QMouseEvent *event) {
  static_cast<OwnQCalendarWidget *>(self)->OwnQCalendarWidget::mousePressEvent(
      event);
}

//  void QCalendarWidget::resizeEvent(QResizeEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QCalendarWidget11resizeEventEP12QResizeEvent(
    QCalendarWidget *self,
    QResizeEvent *event) {
  static_cast<OwnQCalendarWidget *>(self)->OwnQCalendarWidget::resizeEvent(
      event);
}

//  void QCalendarWidget::keyPressEvent(QKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QCalendarWidget13keyPressEventEP9QKeyEvent(
    QCalendarWidget *self,
    QKeyEvent *event) {
  static_cast<OwnQCalendarWidget *>(self)->OwnQCalendarWidget::keyPressEvent(
      event);
}

//  void QCalendarWidget::paintCell(QPainter *painter, const QRect &rect,
//      QDate date) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK15QCalendarWidget9paintCellEP8QPainterRK5QRect5QDate(
    const QCalendarWidget *self,
    QPainter *painter,
    const QRect *rect,
    const QDate *date) {
  static_cast<const OwnQCalendarWidget *>(self)->OwnQCalendarWidget::paintCell(
      painter,
      *rect,
      *date);
}

//  a QMap<QDate, QTextCharFormat> a ritual of QCalendarWidget gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QCalendarWidget__QMap_QDate_QTextCharFormat(
    QMap<QDate, QTextCharFormat> *self) {
  delete self;
}

#endif  // QT_CONFIG(calendarwidget)
#endif  // QT_CONFIG(calendarwidget)
