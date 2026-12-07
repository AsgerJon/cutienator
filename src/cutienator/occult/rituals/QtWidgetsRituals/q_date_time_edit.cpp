//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qdatetimeedit.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(datetimeedit)
#if QT_CONFIG(datetimeedit)
#include <QtWidgets/qdatetimeedit.h>
#include <QtCore/qstring.h>
#include <QtCore/qdatetime.h>
#include <QtCore/qcalendar.h>
#include <QtCore/qtimezone.h>
#include <QtCore/qsize.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on QDateTimeEdit may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQDateTimeEdit : QDateTimeEdit {
  using QDateTimeEdit::keyPressEvent;
  using QDateTimeEdit::wheelEvent;
  using QDateTimeEdit::focusInEvent;
  using QDateTimeEdit::focusNextPrevChild;
  using QDateTimeEdit::validate;
  using QDateTimeEdit::fixup;
  using QDateTimeEdit::dateTimeFromText;
  using QDateTimeEdit::textFromDateTime;
  using QDateTimeEdit::stepEnabled;
  using QDateTimeEdit::mousePressEvent;
  using QDateTimeEdit::paintEvent;
  using QDateTimeEdit::initStyleOption;
};

//  A QDateTimeEdit that Python can take functions over in. Every QDateTimeEdit
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(datetimeedit)
typedef const QSize * (*CuteQDateTimeEditCall0)(const void *, int *);
#endif  // QT_CONFIG(datetimeedit)
#if QT_CONFIG(spinbox)
#if QT_CONFIG(datetimeedit)
typedef void (*CuteQDateTimeEditCall1)(const void *, int *);
#endif  // QT_CONFIG(datetimeedit)
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
#if QT_CONFIG(datetimeedit)
typedef void (*CuteQDateTimeEditCall2)(const void *, int, int *);
#endif  // QT_CONFIG(datetimeedit)
#endif  // QT_CONFIG(spinbox)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(datetimeedit)
typedef bool (*CuteQDateTimeEditCall3)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(datetimeedit)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(datetimeedit)
typedef void (*CuteQDateTimeEditCall4)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(datetimeedit)
#if QT_CONFIG(wheelevent)
#if QT_CONFIG(datetimeedit)
typedef void (*CuteQDateTimeEditCall5)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(datetimeedit)
#endif  // QT_CONFIG(wheelevent)
#if QT_CONFIG(datetimeedit)
typedef void (*CuteQDateTimeEditCall6)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(datetimeedit)
#if QT_CONFIG(datetimeedit)
typedef bool (*CuteQDateTimeEditCall7)(const void *, bool, int *);
#endif  // QT_CONFIG(datetimeedit)
#if QT_CONFIG(spinbox)
#if QT_CONFIG(datetimeedit)
typedef int (*CuteQDateTimeEditCall8)(const void *, QString *, int *, int *);
#endif  // QT_CONFIG(datetimeedit)
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
#if QT_CONFIG(datetimeedit)
typedef void (*CuteQDateTimeEditCall9)(const void *, QString *, int *);
#endif  // QT_CONFIG(datetimeedit)
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(datetimeedit)
typedef const QDateTime * (*CuteQDateTimeEditCall10)(const void *, const QString *, int *);
#endif  // QT_CONFIG(datetimeedit)
#if QT_CONFIG(datetimeedit)
typedef QString * (*CuteQDateTimeEditCall11)(const void *, const QDateTime *, int *);
#endif  // QT_CONFIG(datetimeedit)
#if QT_CONFIG(spinbox)
#if QT_CONFIG(datetimeedit)
typedef int (*CuteQDateTimeEditCall12)(const void *, int *);
#endif  // QT_CONFIG(datetimeedit)
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(datetimeedit)
typedef void (*CuteQDateTimeEditCall13)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(datetimeedit)
#if QT_CONFIG(datetimeedit)
typedef void (*CuteQDateTimeEditCall14)(const void *, QPaintEvent *, int *);
#endif  // QT_CONFIG(datetimeedit)
#if QT_CONFIG(spinbox)
#if QT_CONFIG(datetimeedit)
typedef void (*CuteQDateTimeEditCall15)(const void *, QStyleOptionSpinBox *, int *);
#endif  // QT_CONFIG(datetimeedit)
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef const QSize * (*CuteQDateTimeEditCall16)(const void *, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef const QVariant * (*CuteQDateTimeEditCall17)(const void *, int, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef void (*CuteQDateTimeEditCall18)(const void *, QResizeEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef void (*CuteQDateTimeEditCall19)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef void (*CuteQDateTimeEditCall20)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#if !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(spinbox)
#if QT_CONFIG(contextmenu)
typedef void (*CuteQDateTimeEditCall21)(const void *, QContextMenuEvent *, int *);
#endif  // QT_CONFIG(contextmenu)
#endif  // QT_CONFIG(spinbox)
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(spinbox)
typedef void (*CuteQDateTimeEditCall22)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef void (*CuteQDateTimeEditCall23)(const void *, QCloseEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef void (*CuteQDateTimeEditCall24)(const void *, QHideEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef void (*CuteQDateTimeEditCall25)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef void (*CuteQDateTimeEditCall26)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(spinbox)
typedef void (*CuteQDateTimeEditCall27)(const void *, QTimerEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(spinbox)
typedef void (*CuteQDateTimeEditCall28)(const void *, QShowEvent *, int *);
#endif  // QT_CONFIG(spinbox)
typedef int (*CuteQDateTimeEditCall29)(const void *, int *);
typedef void (*CuteQDateTimeEditCall30)(const void *, bool, int *);
typedef int (*CuteQDateTimeEditCall31)(const void *, int, int *);
typedef bool (*CuteQDateTimeEditCall32)(const void *, int *);
typedef void * (*CuteQDateTimeEditCall33)(const void *, int *);
typedef void (*CuteQDateTimeEditCall34)(const void *, QMouseEvent *, int *);
typedef void (*CuteQDateTimeEditCall35)(const void *, QEnterEvent *, int *);
typedef void (*CuteQDateTimeEditCall36)(const void *, QEvent *, int *);
typedef void (*CuteQDateTimeEditCall37)(const void *, QMoveEvent *, int *);
#if QT_CONFIG(tabletevent)
typedef void (*CuteQDateTimeEditCall38)(const void *, QTabletEvent *, int *);
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
typedef void (*CuteQDateTimeEditCall39)(const void *, QActionEvent *, int *);
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQDateTimeEditCall40)(const void *, QDragEnterEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQDateTimeEditCall41)(const void *, QDragMoveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQDateTimeEditCall42)(const void *, QDragLeaveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQDateTimeEditCall43)(const void *, QDropEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
typedef bool (*CuteQDateTimeEditCall44)(const void *, const QByteArray *, void *, qintptr *, int *);
typedef int (*CuteQDateTimeEditCall45)(const void *, int, int *);
typedef void (*CuteQDateTimeEditCall46)(const void *, QPainter *, int *);
typedef void * (*CuteQDateTimeEditCall47)(const void *, QPoint *, int *);
typedef void * (*CuteQDateTimeEditCall48)(const void *, int *);
typedef void (*CuteQDateTimeEditCall49)(const void *, QInputMethodEvent *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDateTimeEditCall50)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDateTimeEditCall51)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDateTimeEditCall52)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDateTimeEditCall53)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDateTimeEditCall54)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQDateTimeEdit : public QDateTimeEdit {
public:
  using QDateTimeEdit::QDateTimeEdit;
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
      CuteQDateTimeEditCall0 cuteCall = reinterpret_cast<CuteQDateTimeEditCall0>(taken[0]);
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
      CuteQDateTimeEditCall1 cuteCall = reinterpret_cast<CuteQDateTimeEditCall1>(taken[1]);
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
      CuteQDateTimeEditCall2 cuteCall = reinterpret_cast<CuteQDateTimeEditCall2>(taken[2]);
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
      CuteQDateTimeEditCall3 cuteCall = reinterpret_cast<CuteQDateTimeEditCall3>(taken[3]);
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
      CuteQDateTimeEditCall4 cuteCall = reinterpret_cast<CuteQDateTimeEditCall4>(taken[4]);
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
      CuteQDateTimeEditCall5 cuteCall = reinterpret_cast<CuteQDateTimeEditCall5>(taken[5]);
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
      CuteQDateTimeEditCall6 cuteCall = reinterpret_cast<CuteQDateTimeEditCall6>(taken[6]);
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
      CuteQDateTimeEditCall7 cuteCall = reinterpret_cast<CuteQDateTimeEditCall7>(taken[7]);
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
      CuteQDateTimeEditCall8 cuteCall = reinterpret_cast<CuteQDateTimeEditCall8>(taken[8]);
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
      CuteQDateTimeEditCall9 cuteCall = reinterpret_cast<CuteQDateTimeEditCall9>(taken[9]);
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
      CuteQDateTimeEditCall10 cuteCall = reinterpret_cast<CuteQDateTimeEditCall10>(taken[10]);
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
      CuteQDateTimeEditCall11 cuteCall = reinterpret_cast<CuteQDateTimeEditCall11>(taken[11]);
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
      CuteQDateTimeEditCall12 cuteCall = reinterpret_cast<CuteQDateTimeEditCall12>(taken[12]);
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
      CuteQDateTimeEditCall13 cuteCall = reinterpret_cast<CuteQDateTimeEditCall13>(taken[13]);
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
      CuteQDateTimeEditCall14 cuteCall = reinterpret_cast<CuteQDateTimeEditCall14>(taken[14]);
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
      CuteQDateTimeEditCall15 cuteCall = reinterpret_cast<CuteQDateTimeEditCall15>(taken[15]);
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
      CuteQDateTimeEditCall16 cuteCall = reinterpret_cast<CuteQDateTimeEditCall16>(taken[16]);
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
      CuteQDateTimeEditCall17 cuteCall = reinterpret_cast<CuteQDateTimeEditCall17>(taken[17]);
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
      CuteQDateTimeEditCall18 cuteCall = reinterpret_cast<CuteQDateTimeEditCall18>(taken[18]);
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
      CuteQDateTimeEditCall19 cuteCall = reinterpret_cast<CuteQDateTimeEditCall19>(taken[19]);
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
      CuteQDateTimeEditCall20 cuteCall = reinterpret_cast<CuteQDateTimeEditCall20>(taken[20]);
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
      CuteQDateTimeEditCall21 cuteCall = reinterpret_cast<CuteQDateTimeEditCall21>(taken[21]);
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
      CuteQDateTimeEditCall22 cuteCall = reinterpret_cast<CuteQDateTimeEditCall22>(taken[22]);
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
      CuteQDateTimeEditCall23 cuteCall = reinterpret_cast<CuteQDateTimeEditCall23>(taken[23]);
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
      CuteQDateTimeEditCall24 cuteCall = reinterpret_cast<CuteQDateTimeEditCall24>(taken[24]);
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
      CuteQDateTimeEditCall25 cuteCall = reinterpret_cast<CuteQDateTimeEditCall25>(taken[25]);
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
      CuteQDateTimeEditCall26 cuteCall = reinterpret_cast<CuteQDateTimeEditCall26>(taken[26]);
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
      CuteQDateTimeEditCall27 cuteCall = reinterpret_cast<CuteQDateTimeEditCall27>(taken[27]);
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
      CuteQDateTimeEditCall28 cuteCall = reinterpret_cast<CuteQDateTimeEditCall28>(taken[28]);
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
      CuteQDateTimeEditCall29 cuteCall = reinterpret_cast<CuteQDateTimeEditCall29>(taken[29]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::devType();
  }

  //  void QWidget::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQDateTimeEditCall30 cuteCall = reinterpret_cast<CuteQDateTimeEditCall30>(taken[30]);
      cuteCall(this, visible, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::setVisible(visible);
  }

  //  int QWidget::heightForWidth(int a0) const
  int heightForWidth(int a0) const override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQDateTimeEditCall31 cuteCall = reinterpret_cast<CuteQDateTimeEditCall31>(taken[31]);
      int cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::heightForWidth(a0);
  }

  //  bool QWidget::hasHeightForWidth() const
  bool hasHeightForWidth() const override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQDateTimeEditCall32 cuteCall = reinterpret_cast<CuteQDateTimeEditCall32>(taken[32]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::hasHeightForWidth();
  }

  //  QPaintEngine *QWidget::paintEngine() const
  QPaintEngine *paintEngine() const override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQDateTimeEditCall33 cuteCall = reinterpret_cast<CuteQDateTimeEditCall33>(taken[33]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintEngine *>(cuteGiven);
    }
    return QWidget::paintEngine();
  }

  //  void QWidget::mouseDoubleClickEvent(QMouseEvent *event)
  void mouseDoubleClickEvent(QMouseEvent *event) override {
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQDateTimeEditCall34 cuteCall = reinterpret_cast<CuteQDateTimeEditCall34>(taken[34]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseDoubleClickEvent(event);
  }

  //  void QWidget::enterEvent(QEnterEvent *event)
  void enterEvent(QEnterEvent *event) override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQDateTimeEditCall35 cuteCall = reinterpret_cast<CuteQDateTimeEditCall35>(taken[35]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::enterEvent(event);
  }

  //  void QWidget::leaveEvent(QEvent *event)
  void leaveEvent(QEvent *event) override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQDateTimeEditCall36 cuteCall = reinterpret_cast<CuteQDateTimeEditCall36>(taken[36]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::leaveEvent(event);
  }

  //  void QWidget::moveEvent(QMoveEvent *event)
  void moveEvent(QMoveEvent *event) override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQDateTimeEditCall37 cuteCall = reinterpret_cast<CuteQDateTimeEditCall37>(taken[37]);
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
      CuteQDateTimeEditCall38 cuteCall = reinterpret_cast<CuteQDateTimeEditCall38>(taken[38]);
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
      CuteQDateTimeEditCall39 cuteCall = reinterpret_cast<CuteQDateTimeEditCall39>(taken[39]);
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
      CuteQDateTimeEditCall40 cuteCall = reinterpret_cast<CuteQDateTimeEditCall40>(taken[40]);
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
      CuteQDateTimeEditCall41 cuteCall = reinterpret_cast<CuteQDateTimeEditCall41>(taken[41]);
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
      CuteQDateTimeEditCall42 cuteCall = reinterpret_cast<CuteQDateTimeEditCall42>(taken[42]);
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
      CuteQDateTimeEditCall43 cuteCall = reinterpret_cast<CuteQDateTimeEditCall43>(taken[43]);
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
      CuteQDateTimeEditCall44 cuteCall = reinterpret_cast<CuteQDateTimeEditCall44>(taken[44]);
      bool cuteGiven = cuteCall(this, &eventType, message, result, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::nativeEvent(eventType, message, result);
  }

  //  int QWidget::metric(PaintDeviceMetric a0) const
  int metric(QPaintDevice::PaintDeviceMetric a0) const override {
    if (taken[45]) {
      int cuteHandled = 0;
      CuteQDateTimeEditCall45 cuteCall = reinterpret_cast<CuteQDateTimeEditCall45>(taken[45]);
      int cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::metric(a0);
  }

  //  void QWidget::initPainter(QPainter *painter) const
  void initPainter(QPainter *painter) const override {
    if (taken[46]) {
      int cuteHandled = 0;
      CuteQDateTimeEditCall46 cuteCall = reinterpret_cast<CuteQDateTimeEditCall46>(taken[46]);
      cuteCall(this, painter, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::initPainter(painter);
  }

  //  QPaintDevice *QWidget::redirected(QPoint *offset) const
  QPaintDevice *redirected(QPoint *offset) const override {
    if (taken[47]) {
      int cuteHandled = 0;
      CuteQDateTimeEditCall47 cuteCall = reinterpret_cast<CuteQDateTimeEditCall47>(taken[47]);
      void * cuteGiven = cuteCall(this, offset, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintDevice *>(cuteGiven);
    }
    return QWidget::redirected(offset);
  }

  //  QPainter *QWidget::sharedPainter() const
  QPainter *sharedPainter() const override {
    if (taken[48]) {
      int cuteHandled = 0;
      CuteQDateTimeEditCall48 cuteCall = reinterpret_cast<CuteQDateTimeEditCall48>(taken[48]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPainter *>(cuteGiven);
    }
    return QWidget::sharedPainter();
  }

  //  void QWidget::inputMethodEvent(QInputMethodEvent *a0)
  void inputMethodEvent(QInputMethodEvent *a0) override {
    if (taken[49]) {
      int cuteHandled = 0;
      CuteQDateTimeEditCall49 cuteCall = reinterpret_cast<CuteQDateTimeEditCall49>(taken[49]);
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
      CuteQDateTimeEditCall50 cuteCall = reinterpret_cast<CuteQDateTimeEditCall50>(taken[50]);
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
      CuteQDateTimeEditCall51 cuteCall = reinterpret_cast<CuteQDateTimeEditCall51>(taken[51]);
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
      CuteQDateTimeEditCall52 cuteCall = reinterpret_cast<CuteQDateTimeEditCall52>(taken[52]);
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
      CuteQDateTimeEditCall53 cuteCall = reinterpret_cast<CuteQDateTimeEditCall53>(taken[53]);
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
      CuteQDateTimeEditCall54 cuteCall = reinterpret_cast<CuteQDateTimeEditCall54>(taken[54]);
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
    return cuteClassMeta ? cuteClassMeta : QDateTimeEdit::metaObject();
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
    return QDateTimeEdit::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QDateTimeEdit::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK13QDateTimeEdit10metaObjectEv(
    const QDateTimeEdit *self) {
  return self->metaObject();
}

//  void *QDateTimeEdit::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN13QDateTimeEdit11qt_metacastEPKc(
    QDateTimeEdit *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QDateTimeEdit::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN13QDateTimeEdit11qt_metacallEN11QMetaObject4CallEiPPv(
    QDateTimeEdit *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QDateTimeEdit::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN13QDateTimeEdit2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QDateTimeEdit::tr(s, c, n));
}

//  QDateTimeEdit::QDateTimeEdit(QWidget *parent)
extern "C" Q_DECL_EXPORT
QDateTimeEdit *ritual_ZN13QDateTimeEditC1EP7QWidget(QWidget *parent) {
  return new CuteQDateTimeEdit(parent);
}

//  QDateTimeEdit::QDateTimeEdit(const QDateTime &dt, QWidget *parent)
extern "C" Q_DECL_EXPORT
QDateTimeEdit *ritual_ZN13QDateTimeEditC1ERK9QDateTimeP7QWidget(
    const QDateTime *dt,
    QWidget *parent) {
  return new CuteQDateTimeEdit(*dt, parent);
}

//  QDateTimeEdit::QDateTimeEdit(QDate d, QWidget *parent)
extern "C" Q_DECL_EXPORT
QDateTimeEdit *ritual_ZN13QDateTimeEditC1E5QDateP7QWidget(
    const QDate *d,
    QWidget *parent) {
  return new CuteQDateTimeEdit(*d, parent);
}

//  QDateTimeEdit::QDateTimeEdit(QTime t, QWidget *parent)
extern "C" Q_DECL_EXPORT
QDateTimeEdit *ritual_ZN13QDateTimeEditC1E5QTimeP7QWidget(
    const QTime *t,
    QWidget *parent) {
  return new CuteQDateTimeEdit(*t, parent);
}

//  QDateTimeEdit::~QDateTimeEdit()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeEditD1Ev(QDateTimeEdit *self) {
  delete self;
}

//  QDateTime QDateTimeEdit::dateTime() const
extern "C" Q_DECL_EXPORT
QDateTime *ritual_ZNK13QDateTimeEdit8dateTimeEv(const QDateTimeEdit *self) {
  return new QDateTime(self->dateTime());
}

//  QDate QDateTimeEdit::date() const
extern "C" Q_DECL_EXPORT
QDate *ritual_ZNK13QDateTimeEdit4dateEv(const QDateTimeEdit *self) {
  return new QDate(self->date());
}

//  QTime QDateTimeEdit::time() const
extern "C" Q_DECL_EXPORT
QTime *ritual_ZNK13QDateTimeEdit4timeEv(const QDateTimeEdit *self) {
  return new QTime(self->time());
}

//  QCalendar QDateTimeEdit::calendar() const
extern "C" Q_DECL_EXPORT
QCalendar *ritual_ZNK13QDateTimeEdit8calendarEv(const QDateTimeEdit *self) {
  return new QCalendar(self->calendar());
}

//  void QDateTimeEdit::setCalendar(QCalendar calendar)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeEdit11setCalendarE9QCalendar(
    QDateTimeEdit *self,
    const QCalendar *calendar) {
  self->setCalendar(*calendar);
}

//  QDateTime QDateTimeEdit::minimumDateTime() const
extern "C" Q_DECL_EXPORT
QDateTime *ritual_ZNK13QDateTimeEdit15minimumDateTimeEv(
    const QDateTimeEdit *self) {
  return new QDateTime(self->minimumDateTime());
}

//  void QDateTimeEdit::clearMinimumDateTime()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeEdit20clearMinimumDateTimeEv(QDateTimeEdit *self) {
  self->clearMinimumDateTime();
}

//  void QDateTimeEdit::setMinimumDateTime(const QDateTime &dt)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeEdit18setMinimumDateTimeERK9QDateTime(
    QDateTimeEdit *self,
    const QDateTime *dt) {
  self->setMinimumDateTime(*dt);
}

//  QDateTime QDateTimeEdit::maximumDateTime() const
extern "C" Q_DECL_EXPORT
QDateTime *ritual_ZNK13QDateTimeEdit15maximumDateTimeEv(
    const QDateTimeEdit *self) {
  return new QDateTime(self->maximumDateTime());
}

//  void QDateTimeEdit::clearMaximumDateTime()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeEdit20clearMaximumDateTimeEv(QDateTimeEdit *self) {
  self->clearMaximumDateTime();
}

//  void QDateTimeEdit::setMaximumDateTime(const QDateTime &dt)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeEdit18setMaximumDateTimeERK9QDateTime(
    QDateTimeEdit *self,
    const QDateTime *dt) {
  self->setMaximumDateTime(*dt);
}

//  void QDateTimeEdit::setDateTimeRange(const QDateTime &min, const
//      QDateTime &max)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeEdit16setDateTimeRangeERK9QDateTimeS2_(
    QDateTimeEdit *self,
    const QDateTime *min,
    const QDateTime *max) {
  self->setDateTimeRange(*min, *max);
}

//  QDate QDateTimeEdit::minimumDate() const
extern "C" Q_DECL_EXPORT
QDate *ritual_ZNK13QDateTimeEdit11minimumDateEv(const QDateTimeEdit *self) {
  return new QDate(self->minimumDate());
}

//  void QDateTimeEdit::setMinimumDate(QDate min)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeEdit14setMinimumDateE5QDate(
    QDateTimeEdit *self,
    const QDate *min) {
  self->setMinimumDate(*min);
}

//  void QDateTimeEdit::clearMinimumDate()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeEdit16clearMinimumDateEv(QDateTimeEdit *self) {
  self->clearMinimumDate();
}

//  QDate QDateTimeEdit::maximumDate() const
extern "C" Q_DECL_EXPORT
QDate *ritual_ZNK13QDateTimeEdit11maximumDateEv(const QDateTimeEdit *self) {
  return new QDate(self->maximumDate());
}

//  void QDateTimeEdit::setMaximumDate(QDate max)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeEdit14setMaximumDateE5QDate(
    QDateTimeEdit *self,
    const QDate *max) {
  self->setMaximumDate(*max);
}

//  void QDateTimeEdit::clearMaximumDate()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeEdit16clearMaximumDateEv(QDateTimeEdit *self) {
  self->clearMaximumDate();
}

//  void QDateTimeEdit::setDateRange(QDate min, QDate max)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeEdit12setDateRangeE5QDateS0_(
    QDateTimeEdit *self,
    const QDate *min,
    const QDate *max) {
  self->setDateRange(*min, *max);
}

//  QTime QDateTimeEdit::minimumTime() const
extern "C" Q_DECL_EXPORT
QTime *ritual_ZNK13QDateTimeEdit11minimumTimeEv(const QDateTimeEdit *self) {
  return new QTime(self->minimumTime());
}

//  void QDateTimeEdit::setMinimumTime(QTime min)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeEdit14setMinimumTimeE5QTime(
    QDateTimeEdit *self,
    const QTime *min) {
  self->setMinimumTime(*min);
}

//  void QDateTimeEdit::clearMinimumTime()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeEdit16clearMinimumTimeEv(QDateTimeEdit *self) {
  self->clearMinimumTime();
}

//  QTime QDateTimeEdit::maximumTime() const
extern "C" Q_DECL_EXPORT
QTime *ritual_ZNK13QDateTimeEdit11maximumTimeEv(const QDateTimeEdit *self) {
  return new QTime(self->maximumTime());
}

//  void QDateTimeEdit::setMaximumTime(QTime max)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeEdit14setMaximumTimeE5QTime(
    QDateTimeEdit *self,
    const QTime *max) {
  self->setMaximumTime(*max);
}

//  void QDateTimeEdit::clearMaximumTime()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeEdit16clearMaximumTimeEv(QDateTimeEdit *self) {
  self->clearMaximumTime();
}

//  void QDateTimeEdit::setTimeRange(QTime min, QTime max)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeEdit12setTimeRangeE5QTimeS0_(
    QDateTimeEdit *self,
    const QTime *min,
    const QTime *max) {
  self->setTimeRange(*min, *max);
}

//  Sections QDateTimeEdit::displayedSections() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13QDateTimeEdit17displayedSectionsEv(
    const QDateTimeEdit *self) {
  return static_cast<int>(self->displayedSections().toInt());
}

//  Section QDateTimeEdit::currentSection() const
extern "C" Q_DECL_EXPORT
QDateTimeEdit::Section ritual_ZNK13QDateTimeEdit14currentSectionEv(
    const QDateTimeEdit *self) {
  return self->currentSection();
}

//  Section QDateTimeEdit::sectionAt(int index) const
extern "C" Q_DECL_EXPORT
QDateTimeEdit::Section ritual_ZNK13QDateTimeEdit9sectionAtEi(
    const QDateTimeEdit *self,
    int index) {
  return self->sectionAt(index);
}

//  void QDateTimeEdit::setCurrentSection(Section section)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeEdit17setCurrentSectionENS_7SectionE(
    QDateTimeEdit *self,
    QDateTimeEdit::Section section) {
  self->setCurrentSection(section);
}

//  int QDateTimeEdit::currentSectionIndex() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13QDateTimeEdit19currentSectionIndexEv(
    const QDateTimeEdit *self) {
  return self->currentSectionIndex();
}

//  void QDateTimeEdit::setCurrentSectionIndex(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeEdit22setCurrentSectionIndexEi(
    QDateTimeEdit *self,
    int index) {
  self->setCurrentSectionIndex(index);
}

//  QCalendarWidget *QDateTimeEdit::calendarWidget() const
extern "C" Q_DECL_EXPORT
QCalendarWidget *ritual_ZNK13QDateTimeEdit14calendarWidgetEv(
    const QDateTimeEdit *self) {
  return self->calendarWidget();
}

//  void QDateTimeEdit::setCalendarWidget(QCalendarWidget *calendarWidget)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeEdit17setCalendarWidgetEP15QCalendarWidget(
    QDateTimeEdit *self,
    QCalendarWidget *calendarWidget) {
  self->setCalendarWidget(calendarWidget);
}

//  int QDateTimeEdit::sectionCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13QDateTimeEdit12sectionCountEv(const QDateTimeEdit *self) {
  return self->sectionCount();
}

//  void QDateTimeEdit::setSelectedSection(Section section)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeEdit18setSelectedSectionENS_7SectionE(
    QDateTimeEdit *self,
    QDateTimeEdit::Section section) {
  self->setSelectedSection(section);
}

//  QString QDateTimeEdit::sectionText(Section section) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13QDateTimeEdit11sectionTextENS_7SectionE(
    const QDateTimeEdit *self,
    QDateTimeEdit::Section section) {
  return new QString(self->sectionText(section));
}

//  QString QDateTimeEdit::displayFormat() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13QDateTimeEdit13displayFormatEv(
    const QDateTimeEdit *self) {
  return new QString(self->displayFormat());
}

//  void QDateTimeEdit::setDisplayFormat(const QString &format)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeEdit16setDisplayFormatERK7QString(
    QDateTimeEdit *self,
    const QString *format) {
  self->setDisplayFormat(*format);
}

//  bool QDateTimeEdit::calendarPopup() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QDateTimeEdit13calendarPopupEv(const QDateTimeEdit *self) {
  return self->calendarPopup();
}

//  void QDateTimeEdit::setCalendarPopup(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeEdit16setCalendarPopupEb(
    QDateTimeEdit *self,
    bool enable) {
  self->setCalendarPopup(enable);
}

#if QT_DEPRECATED_SINCE(6, 10)
//  Qt::TimeSpec QDateTimeEdit::timeSpec() const
extern "C" Q_DECL_EXPORT
Qt::TimeSpec ritual_ZNK13QDateTimeEdit8timeSpecEv(
    const QDateTimeEdit *self) {
  return self->timeSpec();
}
#endif  // QT_DEPRECATED_SINCE(6, 10)

#if QT_DEPRECATED_SINCE(6, 10)
//  void QDateTimeEdit::setTimeSpec(Qt::TimeSpec spec)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeEdit11setTimeSpecEN2Qt8TimeSpecE(
    QDateTimeEdit *self,
    Qt::TimeSpec spec) {
  self->setTimeSpec(spec);
}
#endif  // QT_DEPRECATED_SINCE(6, 10)

//  QTimeZone QDateTimeEdit::timeZone() const
extern "C" Q_DECL_EXPORT
QTimeZone *ritual_ZNK13QDateTimeEdit8timeZoneEv(const QDateTimeEdit *self) {
  return new QTimeZone(self->timeZone());
}

//  void QDateTimeEdit::setTimeZone(const QTimeZone &zone)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeEdit11setTimeZoneERK9QTimeZone(
    QDateTimeEdit *self,
    const QTimeZone *zone) {
  self->setTimeZone(*zone);
}

//  QSize QDateTimeEdit::sizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK13QDateTimeEdit8sizeHintEv(const QDateTimeEdit *self) {
  return new QSize(self->sizeHint());
}

//  void QDateTimeEdit::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeEdit5clearEv(QDateTimeEdit *self) {
  self->clear();
}

//  void QDateTimeEdit::stepBy(int steps)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeEdit6stepByEi(QDateTimeEdit *self, int steps) {
  self->stepBy(steps);
}

//  bool QDateTimeEdit::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN13QDateTimeEdit5eventEP6QEvent(
    QDateTimeEdit *self,
    QEvent *event) {
  return self->event(event);
}

//  void QDateTimeEdit::dateTimeChanged(const QDateTime &dateTime)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeEdit15dateTimeChangedERK9QDateTime(
    QDateTimeEdit *self,
    const QDateTime *dateTime) {
  self->dateTimeChanged(*dateTime);
}

//  void QDateTimeEdit::timeChanged(QTime time)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeEdit11timeChangedE5QTime(
    QDateTimeEdit *self,
    const QTime *time) {
  self->timeChanged(*time);
}

//  void QDateTimeEdit::dateChanged(QDate date)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeEdit11dateChangedE5QDate(
    QDateTimeEdit *self,
    const QDate *date) {
  self->dateChanged(*date);
}

//  void QDateTimeEdit::setDateTime(const QDateTime &dateTime)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeEdit11setDateTimeERK9QDateTime(
    QDateTimeEdit *self,
    const QDateTime *dateTime) {
  self->setDateTime(*dateTime);
}

//  void QDateTimeEdit::setDate(QDate date)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeEdit7setDateE5QDate(
    QDateTimeEdit *self,
    const QDate *date) {
  self->setDate(*date);
}

//  void QDateTimeEdit::setTime(QTime time)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeEdit7setTimeE5QTime(
    QDateTimeEdit *self,
    const QTime *time) {
  self->setTime(*time);
}

//  void QDateTimeEdit::keyPressEvent(QKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeEdit13keyPressEventEP9QKeyEvent(
    QDateTimeEdit *self,
    QKeyEvent *event) {
  self->keyPressEvent(event);
}

#if QT_CONFIG(wheelevent)
//  void QDateTimeEdit::wheelEvent(QWheelEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeEdit10wheelEventEP11QWheelEvent(
    QDateTimeEdit *self,
    QWheelEvent *event) {
  self->wheelEvent(event);
}
#endif  // QT_CONFIG(wheelevent)

//  void QDateTimeEdit::focusInEvent(QFocusEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeEdit12focusInEventEP11QFocusEvent(
    QDateTimeEdit *self,
    QFocusEvent *event) {
  self->focusInEvent(event);
}

//  bool QDateTimeEdit::focusNextPrevChild(bool next)
extern "C" Q_DECL_EXPORT
bool ritual_ZN13QDateTimeEdit18focusNextPrevChildEb(
    QDateTimeEdit *self,
    bool next) {
  return self->focusNextPrevChild(next);
}

//  QValidator::State QDateTimeEdit::validate(QString &input, int &pos) const
extern "C" Q_DECL_EXPORT
QValidator::State ritual_ZNK13QDateTimeEdit8validateER7QStringRi(
    const QDateTimeEdit *self,
    QString *input,
    int *pos) {
  return self->validate(*input, *pos);
}

//  void QDateTimeEdit::fixup(QString &input) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK13QDateTimeEdit5fixupER7QString(
    const QDateTimeEdit *self,
    QString *input) {
  self->fixup(*input);
}

//  QDateTime QDateTimeEdit::dateTimeFromText(const QString &text) const
extern "C" Q_DECL_EXPORT
QDateTime *ritual_ZNK13QDateTimeEdit16dateTimeFromTextERK7QString(
    const QDateTimeEdit *self,
    const QString *text) {
  return new QDateTime(self->dateTimeFromText(*text));
}

//  QString QDateTimeEdit::textFromDateTime(const QDateTime &dt) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13QDateTimeEdit16textFromDateTimeERK9QDateTime(
    const QDateTimeEdit *self,
    const QDateTime *dt) {
  return new QString(self->textFromDateTime(*dt));
}

//  StepEnabled QDateTimeEdit::stepEnabled() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13QDateTimeEdit11stepEnabledEv(const QDateTimeEdit *self) {
  return static_cast<int>(self->stepEnabled().toInt());
}

//  void QDateTimeEdit::mousePressEvent(QMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeEdit15mousePressEventEP11QMouseEvent(
    QDateTimeEdit *self,
    QMouseEvent *event) {
  self->mousePressEvent(event);
}

//  void QDateTimeEdit::paintEvent(QPaintEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeEdit10paintEventEP11QPaintEvent(
    QDateTimeEdit *self,
    QPaintEvent *event) {
  self->paintEvent(event);
}

//  void QDateTimeEdit::initStyleOption(QStyleOptionSpinBox *option) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK13QDateTimeEdit15initStyleOptionEP19QStyleOptionSpinBox(
    const QDateTimeEdit *self,
    QStyleOptionSpinBox *option) {
  self->initStyleOption(option);
}

//  QDateTimeEdit::QDateTimeEdit(const QVariant &val, QMetaType::Type
//      parserType, QWidget *parent)
extern "C" Q_DECL_EXPORT
QDateTimeEdit *ritual_ZN13QDateTimeEditC1ERK8QVariantN9QMetaType4TypeEP7QWidget(
    const QVariant *val,
    QMetaType::Type parserType,
    QWidget *parent) {
  return new CuteQDateTimeEdit(*val, parserType, parent);
}

//  QDateTimeEditPrivate *QDateTimeEdit::d_func()
extern "C" Q_DECL_EXPORT
QDateTimeEditPrivate *ritual_ZN13QDateTimeEdit6d_funcEv(
    QDateTimeEdit *self) {
  return self->d_func();
}

//  const QDateTimeEditPrivate *QDateTimeEdit::d_func() const
extern "C" Q_DECL_EXPORT
const QDateTimeEditPrivate *ritual_ZNK13QDateTimeEdit6d_funcEv(
    const QDateTimeEdit *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQDateTimeEdit, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QDateTimeEdit(
    QDateTimeEdit *self,
    const char *key,
    void *call) {
  return static_cast<CuteQDateTimeEdit *>(self)->take(key, call);
}

//  the method list moc wrote for QDateTimeEdit, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QDateTimeEdit() {
  return &QDateTimeEdit::staticMetaObject;
}

//  QSize QDateTimeEdit::sizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_own_ZNK13QDateTimeEdit8sizeHintEv(const QDateTimeEdit *self) {
  return new QSize(self->QDateTimeEdit::sizeHint());
}

//  void QDateTimeEdit::clear()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QDateTimeEdit5clearEv(QDateTimeEdit *self) {
  self->QDateTimeEdit::clear();
}

//  void QDateTimeEdit::stepBy(int steps)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QDateTimeEdit6stepByEi(QDateTimeEdit *self, int steps) {
  self->QDateTimeEdit::stepBy(steps);
}

//  bool QDateTimeEdit::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN13QDateTimeEdit5eventEP6QEvent(
    QDateTimeEdit *self,
    QEvent *event) {
  return self->QDateTimeEdit::event(event);
}

//  void QDateTimeEdit::keyPressEvent(QKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QDateTimeEdit13keyPressEventEP9QKeyEvent(
    QDateTimeEdit *self,
    QKeyEvent *event) {
  static_cast<OwnQDateTimeEdit *>(self)->OwnQDateTimeEdit::keyPressEvent(
      event);
}

#if QT_CONFIG(wheelevent)
//  void QDateTimeEdit::wheelEvent(QWheelEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QDateTimeEdit10wheelEventEP11QWheelEvent(
    QDateTimeEdit *self,
    QWheelEvent *event) {
  static_cast<OwnQDateTimeEdit *>(self)->OwnQDateTimeEdit::wheelEvent(event);
}
#endif  // QT_CONFIG(wheelevent)

//  void QDateTimeEdit::focusInEvent(QFocusEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QDateTimeEdit12focusInEventEP11QFocusEvent(
    QDateTimeEdit *self,
    QFocusEvent *event) {
  static_cast<OwnQDateTimeEdit *>(self)->OwnQDateTimeEdit::focusInEvent(
      event);
}

//  bool QDateTimeEdit::focusNextPrevChild(bool next)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN13QDateTimeEdit18focusNextPrevChildEb(
    QDateTimeEdit *self,
    bool next) {
  return static_cast<OwnQDateTimeEdit *>(self)->OwnQDateTimeEdit::focusNextPrevChild(
      next);
}

//  QDateTime QDateTimeEdit::dateTimeFromText(const QString &text) const
extern "C" Q_DECL_EXPORT
QDateTime *ritual_own_ZNK13QDateTimeEdit16dateTimeFromTextERK7QString(
    const QDateTimeEdit *self,
    const QString *text) {
  return new QDateTime(
      static_cast<const OwnQDateTimeEdit *>(self)->OwnQDateTimeEdit::dateTimeFromText(
          *text));
}

//  QString QDateTimeEdit::textFromDateTime(const QDateTime &dt) const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK13QDateTimeEdit16textFromDateTimeERK9QDateTime(
    const QDateTimeEdit *self,
    const QDateTime *dt) {
  return new QString(
      static_cast<const OwnQDateTimeEdit *>(self)->OwnQDateTimeEdit::textFromDateTime(
          *dt));
}

//  StepEnabled QDateTimeEdit::stepEnabled() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK13QDateTimeEdit11stepEnabledEv(const QDateTimeEdit *self) {
  return static_cast<int>(
      static_cast<const OwnQDateTimeEdit *>(self)->OwnQDateTimeEdit::stepEnabled().toInt());
}

//  void QDateTimeEdit::mousePressEvent(QMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QDateTimeEdit15mousePressEventEP11QMouseEvent(
    QDateTimeEdit *self,
    QMouseEvent *event) {
  static_cast<OwnQDateTimeEdit *>(self)->OwnQDateTimeEdit::mousePressEvent(
      event);
}

//  void QDateTimeEdit::paintEvent(QPaintEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QDateTimeEdit10paintEventEP11QPaintEvent(
    QDateTimeEdit *self,
    QPaintEvent *event) {
  static_cast<OwnQDateTimeEdit *>(self)->OwnQDateTimeEdit::paintEvent(event);
}

//  void QDateTimeEdit::initStyleOption(QStyleOptionSpinBox *option) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK13QDateTimeEdit15initStyleOptionEP19QStyleOptionSpinBox(
    const QDateTimeEdit *self,
    QStyleOptionSpinBox *option) {
  static_cast<const OwnQDateTimeEdit *>(self)->OwnQDateTimeEdit::initStyleOption(
      option);
}

#endif  // QT_CONFIG(datetimeedit)
#endif  // QT_CONFIG(datetimeedit)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(datetimeedit)
#if QT_CONFIG(datetimeedit)

//  QValidator::State QDateTimeEdit::validate(QString &input, int &pos) const
extern "C" Q_DECL_EXPORT
QValidator::State ritual_own_ZNK13QDateTimeEdit8validateER7QStringRi(
    const QDateTimeEdit *self,
    QString *input,
    int *pos) {
  return static_cast<const OwnQDateTimeEdit *>(self)->OwnQDateTimeEdit::validate(
      *input,
      *pos);
}

//  void QDateTimeEdit::fixup(QString &input) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK13QDateTimeEdit5fixupER7QString(
    const QDateTimeEdit *self,
    QString *input) {
  static_cast<const OwnQDateTimeEdit *>(self)->OwnQDateTimeEdit::fixup(
      *input);
}

#endif  // QT_CONFIG(datetimeedit)
#endif  // QT_CONFIG(datetimeedit)
