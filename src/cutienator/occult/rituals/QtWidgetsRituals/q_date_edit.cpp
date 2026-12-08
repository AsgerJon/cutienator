//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qdatetimeedit.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(datetimeedit)
#if QT_CONFIG(datetimeedit)
#include <QtWidgets/qdatetimeedit.h>
#include <QtCore/qstring.h>
#include <QtCore/qdatetime.h>
#include <QtCore/qsize.h>
#include <QtCore/qvariant.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QDateEdit that Python can take functions over in. Every QDateEdit
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(datetimeedit)
typedef const QSize * (*CuteQDateEditCall0)(const void *, int *);
#endif  // QT_CONFIG(datetimeedit)
#if QT_CONFIG(spinbox)
#if QT_CONFIG(datetimeedit)
typedef void (*CuteQDateEditCall1)(const void *, int *);
#endif  // QT_CONFIG(datetimeedit)
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
#if QT_CONFIG(datetimeedit)
typedef void (*CuteQDateEditCall2)(const void *, int, int *);
#endif  // QT_CONFIG(datetimeedit)
#endif  // QT_CONFIG(spinbox)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(datetimeedit)
typedef bool (*CuteQDateEditCall3)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(datetimeedit)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(datetimeedit)
typedef void (*CuteQDateEditCall4)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(datetimeedit)
#if QT_CONFIG(wheelevent)
#if QT_CONFIG(datetimeedit)
typedef void (*CuteQDateEditCall5)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(datetimeedit)
#endif  // QT_CONFIG(wheelevent)
#if QT_CONFIG(datetimeedit)
typedef void (*CuteQDateEditCall6)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(datetimeedit)
#if QT_CONFIG(datetimeedit)
typedef bool (*CuteQDateEditCall7)(const void *, bool, int *);
#endif  // QT_CONFIG(datetimeedit)
#if QT_CONFIG(spinbox)
#if QT_CONFIG(datetimeedit)
typedef int (*CuteQDateEditCall8)(const void *, QString *, int *, int *);
#endif  // QT_CONFIG(datetimeedit)
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
#if QT_CONFIG(datetimeedit)
typedef void (*CuteQDateEditCall9)(const void *, QString *, int *);
#endif  // QT_CONFIG(datetimeedit)
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(datetimeedit)
typedef const QDateTime * (*CuteQDateEditCall10)(const void *, const QString *, int *);
#endif  // QT_CONFIG(datetimeedit)
#if QT_CONFIG(datetimeedit)
typedef QString * (*CuteQDateEditCall11)(const void *, const QDateTime *, int *);
#endif  // QT_CONFIG(datetimeedit)
#if QT_CONFIG(spinbox)
#if QT_CONFIG(datetimeedit)
typedef int (*CuteQDateEditCall12)(const void *, int *);
#endif  // QT_CONFIG(datetimeedit)
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(datetimeedit)
typedef void (*CuteQDateEditCall13)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(datetimeedit)
#if QT_CONFIG(datetimeedit)
typedef void (*CuteQDateEditCall14)(const void *, QPaintEvent *, int *);
#endif  // QT_CONFIG(datetimeedit)
#if QT_CONFIG(spinbox)
#if QT_CONFIG(datetimeedit)
typedef void (*CuteQDateEditCall15)(const void *, QStyleOptionSpinBox *, int *);
#endif  // QT_CONFIG(datetimeedit)
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef const QSize * (*CuteQDateEditCall16)(const void *, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef const QVariant * (*CuteQDateEditCall17)(const void *, int, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef void (*CuteQDateEditCall18)(const void *, QResizeEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef void (*CuteQDateEditCall19)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef void (*CuteQDateEditCall20)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#if !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(spinbox)
#if QT_CONFIG(contextmenu)
typedef void (*CuteQDateEditCall21)(const void *, QContextMenuEvent *, int *);
#endif  // QT_CONFIG(contextmenu)
#endif  // QT_CONFIG(spinbox)
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(spinbox)
typedef void (*CuteQDateEditCall22)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef void (*CuteQDateEditCall23)(const void *, QCloseEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef void (*CuteQDateEditCall24)(const void *, QHideEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef void (*CuteQDateEditCall25)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef void (*CuteQDateEditCall26)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(spinbox)
typedef void (*CuteQDateEditCall27)(const void *, QTimerEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(spinbox)
typedef void (*CuteQDateEditCall28)(const void *, QShowEvent *, int *);
#endif  // QT_CONFIG(spinbox)
typedef int (*CuteQDateEditCall29)(const void *, int *);
typedef void (*CuteQDateEditCall30)(const void *, bool, int *);
typedef int (*CuteQDateEditCall31)(const void *, int, int *);
typedef bool (*CuteQDateEditCall32)(const void *, int *);
typedef void * (*CuteQDateEditCall33)(const void *, int *);
typedef void (*CuteQDateEditCall34)(const void *, QMouseEvent *, int *);
typedef void (*CuteQDateEditCall35)(const void *, QEnterEvent *, int *);
typedef void (*CuteQDateEditCall36)(const void *, QEvent *, int *);
typedef void (*CuteQDateEditCall37)(const void *, QMoveEvent *, int *);
#if QT_CONFIG(tabletevent)
typedef void (*CuteQDateEditCall38)(const void *, QTabletEvent *, int *);
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
typedef void (*CuteQDateEditCall39)(const void *, QActionEvent *, int *);
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQDateEditCall40)(const void *, QDragEnterEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQDateEditCall41)(const void *, QDragMoveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQDateEditCall42)(const void *, QDragLeaveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQDateEditCall43)(const void *, QDropEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
typedef bool (*CuteQDateEditCall44)(const void *, const QByteArray *, void *, qintptr *, int *);
typedef int (*CuteQDateEditCall45)(const void *, int, int *);
typedef void (*CuteQDateEditCall46)(const void *, QPainter *, int *);
typedef void * (*CuteQDateEditCall47)(const void *, QPoint *, int *);
typedef void * (*CuteQDateEditCall48)(const void *, int *);
typedef void (*CuteQDateEditCall49)(const void *, QInputMethodEvent *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDateEditCall50)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDateEditCall51)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDateEditCall52)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDateEditCall53)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDateEditCall54)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQDateEdit : public QDateEdit {
public:
  using QDateEdit::QDateEdit;
  void *taken[55] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(datetimeedit)
    if (!std::strcmp(key, "_ZNK7QWidget8sizeHintEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(datetimeedit)
#if QT_CONFIG(spinbox)
#if QT_CONFIG(datetimeedit)
    if (!std::strcmp(key, "_ZN16QAbstractSpinBox5clearEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(datetimeedit)
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
#if QT_CONFIG(datetimeedit)
    if (!std::strcmp(key, "_ZN16QAbstractSpinBox6stepByEi")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(datetimeedit)
#endif  // QT_CONFIG(spinbox)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(datetimeedit)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(datetimeedit)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(datetimeedit)
    if (!std::strcmp(key, "_ZN7QWidget13keyPressEventEP9QKeyEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(datetimeedit)
#if QT_CONFIG(wheelevent)
#if QT_CONFIG(datetimeedit)
    if (!std::strcmp(key, "_ZN7QWidget10wheelEventEP11QWheelEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(datetimeedit)
#endif  // QT_CONFIG(wheelevent)
#if QT_CONFIG(datetimeedit)
    if (!std::strcmp(key, "_ZN7QWidget12focusInEventEP11QFocusEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(datetimeedit)
#if QT_CONFIG(datetimeedit)
    if (!std::strcmp(key, "_ZN7QWidget18focusNextPrevChildEb")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(datetimeedit)
#if QT_CONFIG(spinbox)
#if QT_CONFIG(datetimeedit)
    if (!std::strcmp(key, "_ZNK16QAbstractSpinBox8validateER7QStringRi")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(datetimeedit)
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
#if QT_CONFIG(datetimeedit)
    if (!std::strcmp(key, "_ZNK16QAbstractSpinBox5fixupER7QString")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(datetimeedit)
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(datetimeedit)
    if (!std::strcmp(key, "_ZNK13QDateTimeEdit16dateTimeFromTextERK7QString")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(datetimeedit)
#if QT_CONFIG(datetimeedit)
    if (!std::strcmp(key, "_ZNK13QDateTimeEdit16textFromDateTimeERK9QDateTime")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(datetimeedit)
#if QT_CONFIG(spinbox)
#if QT_CONFIG(datetimeedit)
    if (!std::strcmp(key, "_ZNK16QAbstractSpinBox11stepEnabledEv")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(datetimeedit)
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(datetimeedit)
    if (!std::strcmp(key, "_ZN7QWidget15mousePressEventEP11QMouseEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(datetimeedit)
#if QT_CONFIG(datetimeedit)
    if (!std::strcmp(key, "_ZN7QWidget10paintEventEP11QPaintEvent")) {
      taken[14] = call;
      return true;
    }
#endif  // QT_CONFIG(datetimeedit)
#if QT_CONFIG(spinbox)
#if QT_CONFIG(datetimeedit)
    if (!std::strcmp(key, "_ZNK16QAbstractSpinBox15initStyleOptionEP19QStyleOptionSpinBox")) {
      taken[15] = call;
      return true;
    }
#endif  // QT_CONFIG(datetimeedit)
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZNK7QWidget15minimumSizeHintEv")) {
      taken[16] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZNK7QWidget16inputMethodQueryEN2Qt16InputMethodQueryE")) {
      taken[17] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZN7QWidget11resizeEventEP12QResizeEvent")) {
      taken[18] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZN7QWidget15keyReleaseEventEP9QKeyEvent")) {
      taken[19] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZN7QWidget13focusOutEventEP11QFocusEvent")) {
      taken[20] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(spinbox)
#if QT_CONFIG(contextmenu)
    if (!std::strcmp(key, "_ZN7QWidget16contextMenuEventEP17QContextMenuEvent")) {
      taken[21] = call;
      return true;
    }
#endif  // QT_CONFIG(contextmenu)
#endif  // QT_CONFIG(spinbox)
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZN7QWidget11changeEventEP6QEvent")) {
      taken[22] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZN7QWidget10closeEventEP11QCloseEvent")) {
      taken[23] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZN7QWidget9hideEventEP10QHideEvent")) {
      taken[24] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZN7QWidget17mouseReleaseEventEP11QMouseEvent")) {
      taken[25] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZN7QWidget14mouseMoveEventEP11QMouseEvent")) {
      taken[26] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[27] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZN7QWidget9showEventEP10QShowEvent")) {
      taken[28] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZNK12QPaintDevice7devTypeEv")) {
      taken[29] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10setVisibleEb")) {
      taken[30] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget14heightForWidthEi")) {
      taken[31] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget17hasHeightForWidthEv")) {
      taken[32] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11paintEngineEv")) {
      taken[33] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget21mouseDoubleClickEventEP11QMouseEvent")) {
      taken[34] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10enterEventEP11QEnterEvent")) {
      taken[35] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10leaveEventEP6QEvent")) {
      taken[36] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget9moveEventEP10QMoveEvent")) {
      taken[37] = call;
      return true;
    }
#if QT_CONFIG(tabletevent)
    if (!std::strcmp(key, "_ZN7QWidget11tabletEventEP12QTabletEvent")) {
      taken[38] = call;
      return true;
    }
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
    if (!std::strcmp(key, "_ZN7QWidget11actionEventEP12QActionEvent")) {
      taken[39] = call;
      return true;
    }
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget14dragEnterEventEP15QDragEnterEvent")) {
      taken[40] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget13dragMoveEventEP14QDragMoveEvent")) {
      taken[41] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget14dragLeaveEventEP15QDragLeaveEvent")) {
      taken[42] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget9dropEventEP10QDropEvent")) {
      taken[43] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget11nativeEventERK10QByteArrayPvPx")) {
      taken[44] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice6metricENS_17PaintDeviceMetricE")) {
      taken[45] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11initPainterEP8QPainter")) {
      taken[46] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice10redirectedEP6QPoint")) {
      taken[47] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice13sharedPainterEv")) {
      taken[48] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget16inputMethodEventEP17QInputMethodEvent")) {
      taken[49] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[50] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[51] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[52] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[53] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[54] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if QT_CONFIG(datetimeedit)
  //  QSize QDateTimeEdit::sizeHint() const
  QSize sizeHint() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQDateEditCall0 cuteCall = reinterpret_cast<CuteQDateEditCall0>(taken[0]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QDateTimeEdit::sizeHint();
  }
#endif  // QT_CONFIG(datetimeedit)

#if QT_CONFIG(spinbox)
#if QT_CONFIG(datetimeedit)
  //  void QDateTimeEdit::clear()
  void clear() override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQDateEditCall1 cuteCall = reinterpret_cast<CuteQDateEditCall1>(taken[1]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QDateTimeEdit::clear();
  }
#endif  // QT_CONFIG(datetimeedit)
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
#if QT_CONFIG(datetimeedit)
  //  void QDateTimeEdit::stepBy(int steps)
  void stepBy(int steps) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQDateEditCall2 cuteCall = reinterpret_cast<CuteQDateEditCall2>(taken[2]);
      cuteCall(this, steps, &cuteHandled);
      if (cuteHandled) return;
    }
    QDateTimeEdit::stepBy(steps);
  }
#endif  // QT_CONFIG(datetimeedit)
#endif  // QT_CONFIG(spinbox)

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(datetimeedit)
  //  bool QDateTimeEdit::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQDateEditCall3 cuteCall = reinterpret_cast<CuteQDateEditCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QDateTimeEdit::event(event);
  }
#endif  // QT_CONFIG(datetimeedit)
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(datetimeedit)
  //  void QDateTimeEdit::keyPressEvent(QKeyEvent *event)
  void keyPressEvent(QKeyEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQDateEditCall4 cuteCall = reinterpret_cast<CuteQDateEditCall4>(taken[4]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QDateTimeEdit::keyPressEvent(event);
  }
#endif  // QT_CONFIG(datetimeedit)

#if QT_CONFIG(wheelevent)
#if QT_CONFIG(datetimeedit)
  //  void QDateTimeEdit::wheelEvent(QWheelEvent *event)
  void wheelEvent(QWheelEvent *event) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQDateEditCall5 cuteCall = reinterpret_cast<CuteQDateEditCall5>(taken[5]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QDateTimeEdit::wheelEvent(event);
  }
#endif  // QT_CONFIG(datetimeedit)
#endif  // QT_CONFIG(wheelevent)

#if QT_CONFIG(datetimeedit)
  //  void QDateTimeEdit::focusInEvent(QFocusEvent *event)
  void focusInEvent(QFocusEvent *event) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQDateEditCall6 cuteCall = reinterpret_cast<CuteQDateEditCall6>(taken[6]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QDateTimeEdit::focusInEvent(event);
  }
#endif  // QT_CONFIG(datetimeedit)

#if QT_CONFIG(datetimeedit)
  //  bool QDateTimeEdit::focusNextPrevChild(bool next)
  bool focusNextPrevChild(bool next) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQDateEditCall7 cuteCall = reinterpret_cast<CuteQDateEditCall7>(taken[7]);
      bool cuteGiven = cuteCall(this, next, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QDateTimeEdit::focusNextPrevChild(next);
  }
#endif  // QT_CONFIG(datetimeedit)

#if QT_CONFIG(spinbox)
#if QT_CONFIG(datetimeedit)
  //  QValidator::State QDateTimeEdit::validate(QString &input, int &pos)
  //      const
  QValidator::State validate(QString &input, int &pos) const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQDateEditCall8 cuteCall = reinterpret_cast<CuteQDateEditCall8>(taken[8]);
      int cuteGiven = cuteCall(this, &input, &pos, &cuteHandled);
      if (cuteHandled) return static_cast<QValidator::State>(cuteGiven);
    }
    return QDateTimeEdit::validate(input, pos);
  }
#endif  // QT_CONFIG(datetimeedit)
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
#if QT_CONFIG(datetimeedit)
  //  void QDateTimeEdit::fixup(QString &input) const
  void fixup(QString &input) const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQDateEditCall9 cuteCall = reinterpret_cast<CuteQDateEditCall9>(taken[9]);
      cuteCall(this, &input, &cuteHandled);
      if (cuteHandled) return;
    }
    QDateTimeEdit::fixup(input);
  }
#endif  // QT_CONFIG(datetimeedit)
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(datetimeedit)
  //  QDateTime QDateTimeEdit::dateTimeFromText(const QString &text) const
  QDateTime dateTimeFromText(const QString &text) const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQDateEditCall10 cuteCall = reinterpret_cast<CuteQDateEditCall10>(taken[10]);
      const QDateTime * cuteGiven = cuteCall(this, &text, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QDateTimeEdit::dateTimeFromText(text);
  }
#endif  // QT_CONFIG(datetimeedit)

#if QT_CONFIG(datetimeedit)
  //  QString QDateTimeEdit::textFromDateTime(const QDateTime &dt) const
  QString textFromDateTime(const QDateTime &dt) const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQDateEditCall11 cuteCall = reinterpret_cast<CuteQDateEditCall11>(taken[11]);
      QString * cuteGiven = cuteCall(this, &dt, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QDateTimeEdit::textFromDateTime(dt);
  }
#endif  // QT_CONFIG(datetimeedit)

#if QT_CONFIG(spinbox)
#if QT_CONFIG(datetimeedit)
  //  StepEnabled QDateTimeEdit::stepEnabled() const
  QAbstractSpinBox::StepEnabled stepEnabled() const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQDateEditCall12 cuteCall = reinterpret_cast<CuteQDateEditCall12>(taken[12]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return QFlags<QAbstractSpinBox::StepEnabledFlag>::fromInt(cuteGiven);
    }
    return QDateTimeEdit::stepEnabled();
  }
#endif  // QT_CONFIG(datetimeedit)
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(datetimeedit)
  //  void QDateTimeEdit::mousePressEvent(QMouseEvent *event)
  void mousePressEvent(QMouseEvent *event) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQDateEditCall13 cuteCall = reinterpret_cast<CuteQDateEditCall13>(taken[13]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QDateTimeEdit::mousePressEvent(event);
  }
#endif  // QT_CONFIG(datetimeedit)

#if QT_CONFIG(datetimeedit)
  //  void QDateTimeEdit::paintEvent(QPaintEvent *event)
  void paintEvent(QPaintEvent *event) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQDateEditCall14 cuteCall = reinterpret_cast<CuteQDateEditCall14>(taken[14]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QDateTimeEdit::paintEvent(event);
  }
#endif  // QT_CONFIG(datetimeedit)

#if QT_CONFIG(spinbox)
#if QT_CONFIG(datetimeedit)
  //  void QDateTimeEdit::initStyleOption(QStyleOptionSpinBox *option)
  //      const
  void initStyleOption(QStyleOptionSpinBox *option) const override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQDateEditCall15 cuteCall = reinterpret_cast<CuteQDateEditCall15>(taken[15]);
      cuteCall(this, option, &cuteHandled);
      if (cuteHandled) return;
    }
    QDateTimeEdit::initStyleOption(option);
  }
#endif  // QT_CONFIG(datetimeedit)
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
  //  QSize QAbstractSpinBox::minimumSizeHint() const
  QSize minimumSizeHint() const override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQDateEditCall16 cuteCall = reinterpret_cast<CuteQDateEditCall16>(taken[16]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractSpinBox::minimumSizeHint();
  }
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
  //  QVariant QAbstractSpinBox::inputMethodQuery(Qt::InputMethodQuery a0)
  //      const
  QVariant inputMethodQuery(Qt::InputMethodQuery a0) const override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQDateEditCall17 cuteCall = reinterpret_cast<CuteQDateEditCall17>(taken[17]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractSpinBox::inputMethodQuery(a0);
  }
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
  //  void QAbstractSpinBox::resizeEvent(QResizeEvent *event)
  void resizeEvent(QResizeEvent *event) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQDateEditCall18 cuteCall = reinterpret_cast<CuteQDateEditCall18>(taken[18]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSpinBox::resizeEvent(event);
  }
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
  //  void QAbstractSpinBox::keyReleaseEvent(QKeyEvent *event)
  void keyReleaseEvent(QKeyEvent *event) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQDateEditCall19 cuteCall = reinterpret_cast<CuteQDateEditCall19>(taken[19]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSpinBox::keyReleaseEvent(event);
  }
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
  //  void QAbstractSpinBox::focusOutEvent(QFocusEvent *event)
  void focusOutEvent(QFocusEvent *event) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQDateEditCall20 cuteCall = reinterpret_cast<CuteQDateEditCall20>(taken[20]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSpinBox::focusOutEvent(event);
  }
#endif  // QT_CONFIG(spinbox)

#if !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(spinbox)
#if QT_CONFIG(contextmenu)
  //  void QAbstractSpinBox::contextMenuEvent(QContextMenuEvent *event)
  void contextMenuEvent(QContextMenuEvent *event) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQDateEditCall21 cuteCall = reinterpret_cast<CuteQDateEditCall21>(taken[21]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSpinBox::contextMenuEvent(event);
  }
#endif  // QT_CONFIG(contextmenu)
#endif  // QT_CONFIG(spinbox)
#endif  // !defined(QT_NO_CONTEXTMENU)

#if QT_CONFIG(spinbox)
  //  void QAbstractSpinBox::changeEvent(QEvent *event)
  void changeEvent(QEvent *event) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQDateEditCall22 cuteCall = reinterpret_cast<CuteQDateEditCall22>(taken[22]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSpinBox::changeEvent(event);
  }
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
  //  void QAbstractSpinBox::closeEvent(QCloseEvent *event)
  void closeEvent(QCloseEvent *event) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQDateEditCall23 cuteCall = reinterpret_cast<CuteQDateEditCall23>(taken[23]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSpinBox::closeEvent(event);
  }
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
  //  void QAbstractSpinBox::hideEvent(QHideEvent *event)
  void hideEvent(QHideEvent *event) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQDateEditCall24 cuteCall = reinterpret_cast<CuteQDateEditCall24>(taken[24]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSpinBox::hideEvent(event);
  }
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
  //  void QAbstractSpinBox::mouseReleaseEvent(QMouseEvent *event)
  void mouseReleaseEvent(QMouseEvent *event) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQDateEditCall25 cuteCall = reinterpret_cast<CuteQDateEditCall25>(taken[25]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSpinBox::mouseReleaseEvent(event);
  }
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
  //  void QAbstractSpinBox::mouseMoveEvent(QMouseEvent *event)
  void mouseMoveEvent(QMouseEvent *event) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQDateEditCall26 cuteCall = reinterpret_cast<CuteQDateEditCall26>(taken[26]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSpinBox::mouseMoveEvent(event);
  }
#endif  // QT_CONFIG(spinbox)

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(spinbox)
  //  void QAbstractSpinBox::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQDateEditCall27 cuteCall = reinterpret_cast<CuteQDateEditCall27>(taken[27]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSpinBox::timerEvent(event);
  }
#endif  // QT_CONFIG(spinbox)
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(spinbox)
  //  void QAbstractSpinBox::showEvent(QShowEvent *event)
  void showEvent(QShowEvent *event) override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQDateEditCall28 cuteCall = reinterpret_cast<CuteQDateEditCall28>(taken[28]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSpinBox::showEvent(event);
  }
#endif  // QT_CONFIG(spinbox)

  //  int QWidget::devType() const
  int devType() const override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQDateEditCall29 cuteCall = reinterpret_cast<CuteQDateEditCall29>(taken[29]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::devType();
  }

  //  void QWidget::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQDateEditCall30 cuteCall = reinterpret_cast<CuteQDateEditCall30>(taken[30]);
      cuteCall(this, visible, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::setVisible(visible);
  }

  //  int QWidget::heightForWidth(int a0) const
  int heightForWidth(int a0) const override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQDateEditCall31 cuteCall = reinterpret_cast<CuteQDateEditCall31>(taken[31]);
      int cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::heightForWidth(a0);
  }

  //  bool QWidget::hasHeightForWidth() const
  bool hasHeightForWidth() const override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQDateEditCall32 cuteCall = reinterpret_cast<CuteQDateEditCall32>(taken[32]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::hasHeightForWidth();
  }

  //  QPaintEngine *QWidget::paintEngine() const
  QPaintEngine *paintEngine() const override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQDateEditCall33 cuteCall = reinterpret_cast<CuteQDateEditCall33>(taken[33]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintEngine *>(cuteGiven);
    }
    return QWidget::paintEngine();
  }

  //  void QWidget::mouseDoubleClickEvent(QMouseEvent *event)
  void mouseDoubleClickEvent(QMouseEvent *event) override {
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQDateEditCall34 cuteCall = reinterpret_cast<CuteQDateEditCall34>(taken[34]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseDoubleClickEvent(event);
  }

  //  void QWidget::enterEvent(QEnterEvent *event)
  void enterEvent(QEnterEvent *event) override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQDateEditCall35 cuteCall = reinterpret_cast<CuteQDateEditCall35>(taken[35]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::enterEvent(event);
  }

  //  void QWidget::leaveEvent(QEvent *event)
  void leaveEvent(QEvent *event) override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQDateEditCall36 cuteCall = reinterpret_cast<CuteQDateEditCall36>(taken[36]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::leaveEvent(event);
  }

  //  void QWidget::moveEvent(QMoveEvent *event)
  void moveEvent(QMoveEvent *event) override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQDateEditCall37 cuteCall = reinterpret_cast<CuteQDateEditCall37>(taken[37]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::moveEvent(event);
  }

#if QT_CONFIG(tabletevent)
  //  void QWidget::tabletEvent(QTabletEvent *event)
  void tabletEvent(QTabletEvent *event) override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQDateEditCall38 cuteCall = reinterpret_cast<CuteQDateEditCall38>(taken[38]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::tabletEvent(event);
  }
#endif  // QT_CONFIG(tabletevent)

#if !defined(QT_NO_ACTION)
  //  void QWidget::actionEvent(QActionEvent *event)
  void actionEvent(QActionEvent *event) override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQDateEditCall39 cuteCall = reinterpret_cast<CuteQDateEditCall39>(taken[39]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::actionEvent(event);
  }
#endif  // !defined(QT_NO_ACTION)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragEnterEvent(QDragEnterEvent *event)
  void dragEnterEvent(QDragEnterEvent *event) override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQDateEditCall40 cuteCall = reinterpret_cast<CuteQDateEditCall40>(taken[40]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragEnterEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragMoveEvent(QDragMoveEvent *event)
  void dragMoveEvent(QDragMoveEvent *event) override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQDateEditCall41 cuteCall = reinterpret_cast<CuteQDateEditCall41>(taken[41]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragMoveEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragLeaveEvent(QDragLeaveEvent *event)
  void dragLeaveEvent(QDragLeaveEvent *event) override {
    if (taken[42]) {
      int cuteHandled = 0;
      CuteQDateEditCall42 cuteCall = reinterpret_cast<CuteQDateEditCall42>(taken[42]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragLeaveEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dropEvent(QDropEvent *event)
  void dropEvent(QDropEvent *event) override {
    if (taken[43]) {
      int cuteHandled = 0;
      CuteQDateEditCall43 cuteCall = reinterpret_cast<CuteQDateEditCall43>(taken[43]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dropEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

  //  bool QWidget::nativeEvent(const QByteArray &eventType, void *message,
  //      qintptr *result)
  bool nativeEvent(
      const QByteArray &eventType,
      void *message,
      qintptr *result) override {
    if (taken[44]) {
      int cuteHandled = 0;
      CuteQDateEditCall44 cuteCall = reinterpret_cast<CuteQDateEditCall44>(taken[44]);
      bool cuteGiven = cuteCall(this, &eventType, message, result, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::nativeEvent(eventType, message, result);
  }

  //  int QWidget::metric(PaintDeviceMetric a0) const
  int metric(QPaintDevice::PaintDeviceMetric a0) const override {
    if (taken[45]) {
      int cuteHandled = 0;
      CuteQDateEditCall45 cuteCall = reinterpret_cast<CuteQDateEditCall45>(taken[45]);
      int cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::metric(a0);
  }

  //  void QWidget::initPainter(QPainter *painter) const
  void initPainter(QPainter *painter) const override {
    if (taken[46]) {
      int cuteHandled = 0;
      CuteQDateEditCall46 cuteCall = reinterpret_cast<CuteQDateEditCall46>(taken[46]);
      cuteCall(this, painter, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::initPainter(painter);
  }

  //  QPaintDevice *QWidget::redirected(QPoint *offset) const
  QPaintDevice *redirected(QPoint *offset) const override {
    if (taken[47]) {
      int cuteHandled = 0;
      CuteQDateEditCall47 cuteCall = reinterpret_cast<CuteQDateEditCall47>(taken[47]);
      void * cuteGiven = cuteCall(this, offset, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintDevice *>(cuteGiven);
    }
    return QWidget::redirected(offset);
  }

  //  QPainter *QWidget::sharedPainter() const
  QPainter *sharedPainter() const override {
    if (taken[48]) {
      int cuteHandled = 0;
      CuteQDateEditCall48 cuteCall = reinterpret_cast<CuteQDateEditCall48>(taken[48]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPainter *>(cuteGiven);
    }
    return QWidget::sharedPainter();
  }

  //  void QWidget::inputMethodEvent(QInputMethodEvent *a0)
  void inputMethodEvent(QInputMethodEvent *a0) override {
    if (taken[49]) {
      int cuteHandled = 0;
      CuteQDateEditCall49 cuteCall = reinterpret_cast<CuteQDateEditCall49>(taken[49]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::inputMethodEvent(a0);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[50]) {
      int cuteHandled = 0;
      CuteQDateEditCall50 cuteCall = reinterpret_cast<CuteQDateEditCall50>(taken[50]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[51]) {
      int cuteHandled = 0;
      CuteQDateEditCall51 cuteCall = reinterpret_cast<CuteQDateEditCall51>(taken[51]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[52]) {
      int cuteHandled = 0;
      CuteQDateEditCall52 cuteCall = reinterpret_cast<CuteQDateEditCall52>(taken[52]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[53]) {
      int cuteHandled = 0;
      CuteQDateEditCall53 cuteCall = reinterpret_cast<CuteQDateEditCall53>(taken[53]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[54]) {
      int cuteHandled = 0;
      CuteQDateEditCall54 cuteCall = reinterpret_cast<CuteQDateEditCall54>(taken[54]);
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
    return cuteClassMeta ? cuteClassMeta : QDateEdit::metaObject();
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
    return QDateEdit::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QDateEdit::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK9QDateEdit10metaObjectEv(
    const QDateEdit *self) {
  return self->metaObject();
}

//  void *QDateEdit::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN9QDateEdit11qt_metacastEPKc(QDateEdit *self, const char *a0) {
  return self->qt_metacast(a0);
}

//  int QDateEdit::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN9QDateEdit11qt_metacallEN11QMetaObject4CallEiPPv(
    QDateEdit *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QDateEdit::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN9QDateEdit2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QDateEdit::tr(s, c, n));
}

//  QDateEdit::QDateEdit(QWidget *parent)
extern "C" Q_DECL_EXPORT
QDateEdit *ritual_ZN9QDateEditC1EP7QWidget(QWidget *parent) {
  return new CuteQDateEdit(parent);
}

//  QDateEdit::QDateEdit(QDate date, QWidget *parent)
extern "C" Q_DECL_EXPORT
QDateEdit *ritual_ZN9QDateEditC1E5QDateP7QWidget(
    const QDate *date,
    QWidget *parent) {
  return new CuteQDateEdit(*date, parent);
}

//  QDateEdit::~QDateEdit()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QDateEditD1Ev(QDateEdit *self) {
  delete self;
}

//  void QDateEdit::userDateChanged(QDate date)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QDateEdit15userDateChangedE5QDate(
    QDateEdit *self,
    const QDate *date) {
  self->userDateChanged(*date);
}

//  a Python function taken by a CuteQDateEdit, for the function named by the
//      key
extern "C" Q_DECL_EXPORT
bool ritual_take_QDateEdit(QDateEdit *self, const char *key, void *call) {
  return static_cast<CuteQDateEdit *>(self)->take(key, call);
}

//  the method list moc wrote for QDateEdit, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QDateEdit() {
  return &QDateEdit::staticMetaObject;
}

#endif  // QT_CONFIG(datetimeedit)
#endif  // QT_CONFIG(datetimeedit)
