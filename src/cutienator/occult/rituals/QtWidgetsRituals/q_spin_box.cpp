//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qspinbox.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
#include <QtWidgets/qspinbox.h>
#include <QtCore/qstring.h>
#include <QtCore/qsize.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on QSpinBox may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQSpinBox : QSpinBox {
  using QSpinBox::event;
  using QSpinBox::validate;
  using QSpinBox::valueFromText;
  using QSpinBox::textFromValue;
  using QSpinBox::fixup;
};

//  A QSpinBox that Python can take functions over in. Every QSpinBox
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(spinbox)
typedef bool (*CuteQSpinBoxCall0)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(spinbox)
typedef int (*CuteQSpinBoxCall1)(const void *, QString *, int *, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef int (*CuteQSpinBoxCall2)(const void *, const QString *, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef QString * (*CuteQSpinBoxCall3)(const void *, int, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef void (*CuteQSpinBoxCall4)(const void *, QString *, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef const QSize * (*CuteQSpinBoxCall5)(const void *, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef const QSize * (*CuteQSpinBoxCall6)(const void *, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef const QVariant * (*CuteQSpinBoxCall7)(const void *, int, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef void (*CuteQSpinBoxCall8)(const void *, int, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef void (*CuteQSpinBoxCall9)(const void *, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef void (*CuteQSpinBoxCall10)(const void *, QResizeEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef void (*CuteQSpinBoxCall11)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef void (*CuteQSpinBoxCall12)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(wheelevent)
#if QT_CONFIG(spinbox)
typedef void (*CuteQSpinBoxCall13)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#endif  // QT_CONFIG(wheelevent)
#if QT_CONFIG(spinbox)
typedef void (*CuteQSpinBoxCall14)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef void (*CuteQSpinBoxCall15)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#if !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(spinbox)
#if QT_CONFIG(contextmenu)
typedef void (*CuteQSpinBoxCall16)(const void *, QContextMenuEvent *, int *);
#endif  // QT_CONFIG(contextmenu)
#endif  // QT_CONFIG(spinbox)
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(spinbox)
typedef void (*CuteQSpinBoxCall17)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef void (*CuteQSpinBoxCall18)(const void *, QCloseEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef void (*CuteQSpinBoxCall19)(const void *, QHideEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef void (*CuteQSpinBoxCall20)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef void (*CuteQSpinBoxCall21)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef void (*CuteQSpinBoxCall22)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(spinbox)
typedef void (*CuteQSpinBoxCall23)(const void *, QTimerEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(spinbox)
typedef void (*CuteQSpinBoxCall24)(const void *, QPaintEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef void (*CuteQSpinBoxCall25)(const void *, QShowEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef void (*CuteQSpinBoxCall26)(const void *, QStyleOptionSpinBox *, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef int (*CuteQSpinBoxCall27)(const void *, int *);
#endif  // QT_CONFIG(spinbox)
typedef int (*CuteQSpinBoxCall28)(const void *, int *);
typedef void (*CuteQSpinBoxCall29)(const void *, bool, int *);
typedef int (*CuteQSpinBoxCall30)(const void *, int, int *);
typedef bool (*CuteQSpinBoxCall31)(const void *, int *);
typedef void * (*CuteQSpinBoxCall32)(const void *, int *);
typedef void (*CuteQSpinBoxCall33)(const void *, QMouseEvent *, int *);
typedef void (*CuteQSpinBoxCall34)(const void *, QEnterEvent *, int *);
typedef void (*CuteQSpinBoxCall35)(const void *, QEvent *, int *);
typedef void (*CuteQSpinBoxCall36)(const void *, QMoveEvent *, int *);
#if QT_CONFIG(tabletevent)
typedef void (*CuteQSpinBoxCall37)(const void *, QTabletEvent *, int *);
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
typedef void (*CuteQSpinBoxCall38)(const void *, QActionEvent *, int *);
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQSpinBoxCall39)(const void *, QDragEnterEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQSpinBoxCall40)(const void *, QDragMoveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQSpinBoxCall41)(const void *, QDragLeaveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQSpinBoxCall42)(const void *, QDropEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
typedef bool (*CuteQSpinBoxCall43)(const void *, const QByteArray *, void *, qintptr *, int *);
typedef int (*CuteQSpinBoxCall44)(const void *, int, int *);
typedef void (*CuteQSpinBoxCall45)(const void *, QPainter *, int *);
typedef void * (*CuteQSpinBoxCall46)(const void *, QPoint *, int *);
typedef void * (*CuteQSpinBoxCall47)(const void *, int *);
typedef void (*CuteQSpinBoxCall48)(const void *, QInputMethodEvent *, int *);
typedef bool (*CuteQSpinBoxCall49)(const void *, bool, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQSpinBoxCall50)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSpinBoxCall51)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSpinBoxCall52)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSpinBoxCall53)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSpinBoxCall54)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQSpinBox : public QSpinBox {
public:
  using QSpinBox::QSpinBox;
  void *taken[55] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZNK16QAbstractSpinBox8validateER7QStringRi")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZNK8QSpinBox13valueFromTextERK7QString")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZNK8QSpinBox13textFromValueEi")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZNK16QAbstractSpinBox5fixupER7QString")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZNK7QWidget8sizeHintEv")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZNK7QWidget15minimumSizeHintEv")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZNK7QWidget16inputMethodQueryEN2Qt16InputMethodQueryE")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZN16QAbstractSpinBox6stepByEi")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZN16QAbstractSpinBox5clearEv")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZN7QWidget11resizeEventEP12QResizeEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZN7QWidget13keyPressEventEP9QKeyEvent")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZN7QWidget15keyReleaseEventEP9QKeyEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(wheelevent)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZN7QWidget10wheelEventEP11QWheelEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#endif  // QT_CONFIG(wheelevent)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZN7QWidget12focusInEventEP11QFocusEvent")) {
      taken[14] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZN7QWidget13focusOutEventEP11QFocusEvent")) {
      taken[15] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(spinbox)
#if QT_CONFIG(contextmenu)
    if (!std::strcmp(key, "_ZN7QWidget16contextMenuEventEP17QContextMenuEvent")) {
      taken[16] = call;
      return true;
    }
#endif  // QT_CONFIG(contextmenu)
#endif  // QT_CONFIG(spinbox)
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZN7QWidget11changeEventEP6QEvent")) {
      taken[17] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZN7QWidget10closeEventEP11QCloseEvent")) {
      taken[18] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZN7QWidget9hideEventEP10QHideEvent")) {
      taken[19] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZN7QWidget15mousePressEventEP11QMouseEvent")) {
      taken[20] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZN7QWidget17mouseReleaseEventEP11QMouseEvent")) {
      taken[21] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZN7QWidget14mouseMoveEventEP11QMouseEvent")) {
      taken[22] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[23] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZN7QWidget10paintEventEP11QPaintEvent")) {
      taken[24] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZN7QWidget9showEventEP10QShowEvent")) {
      taken[25] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZNK16QAbstractSpinBox15initStyleOptionEP19QStyleOptionSpinBox")) {
      taken[26] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZNK16QAbstractSpinBox11stepEnabledEv")) {
      taken[27] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZNK12QPaintDevice7devTypeEv")) {
      taken[28] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10setVisibleEb")) {
      taken[29] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget14heightForWidthEi")) {
      taken[30] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget17hasHeightForWidthEv")) {
      taken[31] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11paintEngineEv")) {
      taken[32] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget21mouseDoubleClickEventEP11QMouseEvent")) {
      taken[33] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10enterEventEP11QEnterEvent")) {
      taken[34] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10leaveEventEP6QEvent")) {
      taken[35] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget9moveEventEP10QMoveEvent")) {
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
    if (!std::strcmp(key, "_ZN7QWidget11nativeEventERK10QByteArrayPvPx")) {
      taken[43] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice6metricENS_17PaintDeviceMetricE")) {
      taken[44] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11initPainterEP8QPainter")) {
      taken[45] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice10redirectedEP6QPoint")) {
      taken[46] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice13sharedPainterEv")) {
      taken[47] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget16inputMethodEventEP17QInputMethodEvent")) {
      taken[48] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget18focusNextPrevChildEb")) {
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

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(spinbox)
  //  bool QSpinBox::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQSpinBoxCall0 cuteCall = reinterpret_cast<CuteQSpinBoxCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSpinBox::event(event);
  }
#endif  // QT_CONFIG(spinbox)
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(spinbox)
  //  QValidator::State QSpinBox::validate(QString &input, int &pos) const
  QValidator::State validate(QString &input, int &pos) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQSpinBoxCall1 cuteCall = reinterpret_cast<CuteQSpinBoxCall1>(taken[1]);
      int cuteGiven = cuteCall(this, &input, &pos, &cuteHandled);
      if (cuteHandled) return static_cast<QValidator::State>(cuteGiven);
    }
    return QSpinBox::validate(input, pos);
  }
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
  //  int QSpinBox::valueFromText(const QString &text) const
  int valueFromText(const QString &text) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQSpinBoxCall2 cuteCall = reinterpret_cast<CuteQSpinBoxCall2>(taken[2]);
      int cuteGiven = cuteCall(this, &text, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSpinBox::valueFromText(text);
  }
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
  //  QString QSpinBox::textFromValue(int val) const
  QString textFromValue(int val) const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQSpinBoxCall3 cuteCall = reinterpret_cast<CuteQSpinBoxCall3>(taken[3]);
      QString * cuteGiven = cuteCall(this, val, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QSpinBox::textFromValue(val);
  }
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
  //  void QSpinBox::fixup(QString &str) const
  void fixup(QString &str) const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQSpinBoxCall4 cuteCall = reinterpret_cast<CuteQSpinBoxCall4>(taken[4]);
      cuteCall(this, &str, &cuteHandled);
      if (cuteHandled) return;
    }
    QSpinBox::fixup(str);
  }
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
  //  QSize QAbstractSpinBox::sizeHint() const
  QSize sizeHint() const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQSpinBoxCall5 cuteCall = reinterpret_cast<CuteQSpinBoxCall5>(taken[5]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractSpinBox::sizeHint();
  }
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
  //  QSize QAbstractSpinBox::minimumSizeHint() const
  QSize minimumSizeHint() const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQSpinBoxCall6 cuteCall = reinterpret_cast<CuteQSpinBoxCall6>(taken[6]);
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
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQSpinBoxCall7 cuteCall = reinterpret_cast<CuteQSpinBoxCall7>(taken[7]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractSpinBox::inputMethodQuery(a0);
  }
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
  //  void QAbstractSpinBox::stepBy(int steps)
  void stepBy(int steps) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQSpinBoxCall8 cuteCall = reinterpret_cast<CuteQSpinBoxCall8>(taken[8]);
      cuteCall(this, steps, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSpinBox::stepBy(steps);
  }
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
  //  void QAbstractSpinBox::clear()
  void clear() override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQSpinBoxCall9 cuteCall = reinterpret_cast<CuteQSpinBoxCall9>(taken[9]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSpinBox::clear();
  }
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
  //  void QAbstractSpinBox::resizeEvent(QResizeEvent *event)
  void resizeEvent(QResizeEvent *event) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQSpinBoxCall10 cuteCall = reinterpret_cast<CuteQSpinBoxCall10>(taken[10]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSpinBox::resizeEvent(event);
  }
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
  //  void QAbstractSpinBox::keyPressEvent(QKeyEvent *event)
  void keyPressEvent(QKeyEvent *event) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQSpinBoxCall11 cuteCall = reinterpret_cast<CuteQSpinBoxCall11>(taken[11]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSpinBox::keyPressEvent(event);
  }
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
  //  void QAbstractSpinBox::keyReleaseEvent(QKeyEvent *event)
  void keyReleaseEvent(QKeyEvent *event) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQSpinBoxCall12 cuteCall = reinterpret_cast<CuteQSpinBoxCall12>(taken[12]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSpinBox::keyReleaseEvent(event);
  }
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(wheelevent)
#if QT_CONFIG(spinbox)
  //  void QAbstractSpinBox::wheelEvent(QWheelEvent *event)
  void wheelEvent(QWheelEvent *event) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQSpinBoxCall13 cuteCall = reinterpret_cast<CuteQSpinBoxCall13>(taken[13]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSpinBox::wheelEvent(event);
  }
#endif  // QT_CONFIG(spinbox)
#endif  // QT_CONFIG(wheelevent)

#if QT_CONFIG(spinbox)
  //  void QAbstractSpinBox::focusInEvent(QFocusEvent *event)
  void focusInEvent(QFocusEvent *event) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQSpinBoxCall14 cuteCall = reinterpret_cast<CuteQSpinBoxCall14>(taken[14]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSpinBox::focusInEvent(event);
  }
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
  //  void QAbstractSpinBox::focusOutEvent(QFocusEvent *event)
  void focusOutEvent(QFocusEvent *event) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQSpinBoxCall15 cuteCall = reinterpret_cast<CuteQSpinBoxCall15>(taken[15]);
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
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQSpinBoxCall16 cuteCall = reinterpret_cast<CuteQSpinBoxCall16>(taken[16]);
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
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQSpinBoxCall17 cuteCall = reinterpret_cast<CuteQSpinBoxCall17>(taken[17]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSpinBox::changeEvent(event);
  }
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
  //  void QAbstractSpinBox::closeEvent(QCloseEvent *event)
  void closeEvent(QCloseEvent *event) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQSpinBoxCall18 cuteCall = reinterpret_cast<CuteQSpinBoxCall18>(taken[18]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSpinBox::closeEvent(event);
  }
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
  //  void QAbstractSpinBox::hideEvent(QHideEvent *event)
  void hideEvent(QHideEvent *event) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQSpinBoxCall19 cuteCall = reinterpret_cast<CuteQSpinBoxCall19>(taken[19]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSpinBox::hideEvent(event);
  }
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
  //  void QAbstractSpinBox::mousePressEvent(QMouseEvent *event)
  void mousePressEvent(QMouseEvent *event) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQSpinBoxCall20 cuteCall = reinterpret_cast<CuteQSpinBoxCall20>(taken[20]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSpinBox::mousePressEvent(event);
  }
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
  //  void QAbstractSpinBox::mouseReleaseEvent(QMouseEvent *event)
  void mouseReleaseEvent(QMouseEvent *event) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQSpinBoxCall21 cuteCall = reinterpret_cast<CuteQSpinBoxCall21>(taken[21]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSpinBox::mouseReleaseEvent(event);
  }
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
  //  void QAbstractSpinBox::mouseMoveEvent(QMouseEvent *event)
  void mouseMoveEvent(QMouseEvent *event) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQSpinBoxCall22 cuteCall = reinterpret_cast<CuteQSpinBoxCall22>(taken[22]);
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
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQSpinBoxCall23 cuteCall = reinterpret_cast<CuteQSpinBoxCall23>(taken[23]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSpinBox::timerEvent(event);
  }
#endif  // QT_CONFIG(spinbox)
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(spinbox)
  //  void QAbstractSpinBox::paintEvent(QPaintEvent *event)
  void paintEvent(QPaintEvent *event) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQSpinBoxCall24 cuteCall = reinterpret_cast<CuteQSpinBoxCall24>(taken[24]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSpinBox::paintEvent(event);
  }
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
  //  void QAbstractSpinBox::showEvent(QShowEvent *event)
  void showEvent(QShowEvent *event) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQSpinBoxCall25 cuteCall = reinterpret_cast<CuteQSpinBoxCall25>(taken[25]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSpinBox::showEvent(event);
  }
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
  //  void QAbstractSpinBox::initStyleOption(QStyleOptionSpinBox *option)
  //      const
  void initStyleOption(QStyleOptionSpinBox *option) const override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQSpinBoxCall26 cuteCall = reinterpret_cast<CuteQSpinBoxCall26>(taken[26]);
      cuteCall(this, option, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSpinBox::initStyleOption(option);
  }
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
  //  StepEnabled QAbstractSpinBox::stepEnabled() const
  QAbstractSpinBox::StepEnabled stepEnabled() const override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQSpinBoxCall27 cuteCall = reinterpret_cast<CuteQSpinBoxCall27>(taken[27]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return QFlags<QAbstractSpinBox::StepEnabledFlag>::fromInt(cuteGiven);
    }
    return QAbstractSpinBox::stepEnabled();
  }
#endif  // QT_CONFIG(spinbox)

  //  int QWidget::devType() const
  int devType() const override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQSpinBoxCall28 cuteCall = reinterpret_cast<CuteQSpinBoxCall28>(taken[28]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::devType();
  }

  //  void QWidget::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQSpinBoxCall29 cuteCall = reinterpret_cast<CuteQSpinBoxCall29>(taken[29]);
      cuteCall(this, visible, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::setVisible(visible);
  }

  //  int QWidget::heightForWidth(int a0) const
  int heightForWidth(int a0) const override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQSpinBoxCall30 cuteCall = reinterpret_cast<CuteQSpinBoxCall30>(taken[30]);
      int cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::heightForWidth(a0);
  }

  //  bool QWidget::hasHeightForWidth() const
  bool hasHeightForWidth() const override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQSpinBoxCall31 cuteCall = reinterpret_cast<CuteQSpinBoxCall31>(taken[31]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::hasHeightForWidth();
  }

  //  QPaintEngine *QWidget::paintEngine() const
  QPaintEngine *paintEngine() const override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQSpinBoxCall32 cuteCall = reinterpret_cast<CuteQSpinBoxCall32>(taken[32]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintEngine *>(cuteGiven);
    }
    return QWidget::paintEngine();
  }

  //  void QWidget::mouseDoubleClickEvent(QMouseEvent *event)
  void mouseDoubleClickEvent(QMouseEvent *event) override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQSpinBoxCall33 cuteCall = reinterpret_cast<CuteQSpinBoxCall33>(taken[33]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseDoubleClickEvent(event);
  }

  //  void QWidget::enterEvent(QEnterEvent *event)
  void enterEvent(QEnterEvent *event) override {
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQSpinBoxCall34 cuteCall = reinterpret_cast<CuteQSpinBoxCall34>(taken[34]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::enterEvent(event);
  }

  //  void QWidget::leaveEvent(QEvent *event)
  void leaveEvent(QEvent *event) override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQSpinBoxCall35 cuteCall = reinterpret_cast<CuteQSpinBoxCall35>(taken[35]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::leaveEvent(event);
  }

  //  void QWidget::moveEvent(QMoveEvent *event)
  void moveEvent(QMoveEvent *event) override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQSpinBoxCall36 cuteCall = reinterpret_cast<CuteQSpinBoxCall36>(taken[36]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::moveEvent(event);
  }

#if QT_CONFIG(tabletevent)
  //  void QWidget::tabletEvent(QTabletEvent *event)
  void tabletEvent(QTabletEvent *event) override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQSpinBoxCall37 cuteCall = reinterpret_cast<CuteQSpinBoxCall37>(taken[37]);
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
      CuteQSpinBoxCall38 cuteCall = reinterpret_cast<CuteQSpinBoxCall38>(taken[38]);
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
      CuteQSpinBoxCall39 cuteCall = reinterpret_cast<CuteQSpinBoxCall39>(taken[39]);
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
      CuteQSpinBoxCall40 cuteCall = reinterpret_cast<CuteQSpinBoxCall40>(taken[40]);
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
      CuteQSpinBoxCall41 cuteCall = reinterpret_cast<CuteQSpinBoxCall41>(taken[41]);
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
      CuteQSpinBoxCall42 cuteCall = reinterpret_cast<CuteQSpinBoxCall42>(taken[42]);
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
    if (taken[43]) {
      int cuteHandled = 0;
      CuteQSpinBoxCall43 cuteCall = reinterpret_cast<CuteQSpinBoxCall43>(taken[43]);
      bool cuteGiven = cuteCall(this, &eventType, message, result, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::nativeEvent(eventType, message, result);
  }

  //  int QWidget::metric(PaintDeviceMetric a0) const
  int metric(QPaintDevice::PaintDeviceMetric a0) const override {
    if (taken[44]) {
      int cuteHandled = 0;
      CuteQSpinBoxCall44 cuteCall = reinterpret_cast<CuteQSpinBoxCall44>(taken[44]);
      int cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::metric(a0);
  }

  //  void QWidget::initPainter(QPainter *painter) const
  void initPainter(QPainter *painter) const override {
    if (taken[45]) {
      int cuteHandled = 0;
      CuteQSpinBoxCall45 cuteCall = reinterpret_cast<CuteQSpinBoxCall45>(taken[45]);
      cuteCall(this, painter, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::initPainter(painter);
  }

  //  QPaintDevice *QWidget::redirected(QPoint *offset) const
  QPaintDevice *redirected(QPoint *offset) const override {
    if (taken[46]) {
      int cuteHandled = 0;
      CuteQSpinBoxCall46 cuteCall = reinterpret_cast<CuteQSpinBoxCall46>(taken[46]);
      void * cuteGiven = cuteCall(this, offset, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintDevice *>(cuteGiven);
    }
    return QWidget::redirected(offset);
  }

  //  QPainter *QWidget::sharedPainter() const
  QPainter *sharedPainter() const override {
    if (taken[47]) {
      int cuteHandled = 0;
      CuteQSpinBoxCall47 cuteCall = reinterpret_cast<CuteQSpinBoxCall47>(taken[47]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPainter *>(cuteGiven);
    }
    return QWidget::sharedPainter();
  }

  //  void QWidget::inputMethodEvent(QInputMethodEvent *a0)
  void inputMethodEvent(QInputMethodEvent *a0) override {
    if (taken[48]) {
      int cuteHandled = 0;
      CuteQSpinBoxCall48 cuteCall = reinterpret_cast<CuteQSpinBoxCall48>(taken[48]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::inputMethodEvent(a0);
  }

  //  bool QWidget::focusNextPrevChild(bool next)
  bool focusNextPrevChild(bool next) override {
    if (taken[49]) {
      int cuteHandled = 0;
      CuteQSpinBoxCall49 cuteCall = reinterpret_cast<CuteQSpinBoxCall49>(taken[49]);
      bool cuteGiven = cuteCall(this, next, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::focusNextPrevChild(next);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[50]) {
      int cuteHandled = 0;
      CuteQSpinBoxCall50 cuteCall = reinterpret_cast<CuteQSpinBoxCall50>(taken[50]);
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
      CuteQSpinBoxCall51 cuteCall = reinterpret_cast<CuteQSpinBoxCall51>(taken[51]);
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
      CuteQSpinBoxCall52 cuteCall = reinterpret_cast<CuteQSpinBoxCall52>(taken[52]);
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
      CuteQSpinBoxCall53 cuteCall = reinterpret_cast<CuteQSpinBoxCall53>(taken[53]);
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
      CuteQSpinBoxCall54 cuteCall = reinterpret_cast<CuteQSpinBoxCall54>(taken[54]);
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
    return cuteClassMeta ? cuteClassMeta : QSpinBox::metaObject();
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
    return QSpinBox::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QSpinBox::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK8QSpinBox10metaObjectEv(const QSpinBox *self) {
  return self->metaObject();
}

//  void *QSpinBox::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN8QSpinBox11qt_metacastEPKc(QSpinBox *self, const char *a0) {
  return self->qt_metacast(a0);
}

//  int QSpinBox::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN8QSpinBox11qt_metacallEN11QMetaObject4CallEiPPv(
    QSpinBox *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QSpinBox::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN8QSpinBox2trEPKcS1_i(const char *s, const char *c, int n) {
  return new QString(QSpinBox::tr(s, c, n));
}

//  QSpinBox::QSpinBox(QWidget *parent)
extern "C" Q_DECL_EXPORT
QSpinBox *ritual_ZN8QSpinBoxC1EP7QWidget(QWidget *parent) {
  return new CuteQSpinBox(parent);
}

//  QSpinBox::~QSpinBox()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSpinBoxD1Ev(QSpinBox *self) {
  delete self;
}

//  int QSpinBox::value() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK8QSpinBox5valueEv(const QSpinBox *self) {
  return self->value();
}

//  QString QSpinBox::prefix() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK8QSpinBox6prefixEv(const QSpinBox *self) {
  return new QString(self->prefix());
}

//  void QSpinBox::setPrefix(const QString &prefix)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSpinBox9setPrefixERK7QString(
    QSpinBox *self,
    const QString *prefix) {
  self->setPrefix(*prefix);
}

//  QString QSpinBox::suffix() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK8QSpinBox6suffixEv(const QSpinBox *self) {
  return new QString(self->suffix());
}

//  void QSpinBox::setSuffix(const QString &suffix)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSpinBox9setSuffixERK7QString(
    QSpinBox *self,
    const QString *suffix) {
  self->setSuffix(*suffix);
}

//  QString QSpinBox::cleanText() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK8QSpinBox9cleanTextEv(const QSpinBox *self) {
  return new QString(self->cleanText());
}

//  int QSpinBox::singleStep() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK8QSpinBox10singleStepEv(const QSpinBox *self) {
  return self->singleStep();
}

//  void QSpinBox::setSingleStep(int val)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSpinBox13setSingleStepEi(QSpinBox *self, int val) {
  self->setSingleStep(val);
}

//  int QSpinBox::minimum() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK8QSpinBox7minimumEv(const QSpinBox *self) {
  return self->minimum();
}

//  void QSpinBox::setMinimum(int min)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSpinBox10setMinimumEi(QSpinBox *self, int min) {
  self->setMinimum(min);
}

//  int QSpinBox::maximum() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK8QSpinBox7maximumEv(const QSpinBox *self) {
  return self->maximum();
}

//  void QSpinBox::setMaximum(int max)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSpinBox10setMaximumEi(QSpinBox *self, int max) {
  self->setMaximum(max);
}

//  void QSpinBox::setRange(int min, int max)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSpinBox8setRangeEii(QSpinBox *self, int min, int max) {
  self->setRange(min, max);
}

//  StepType QSpinBox::stepType() const
extern "C" Q_DECL_EXPORT
QAbstractSpinBox::StepType ritual_ZNK8QSpinBox8stepTypeEv(
    const QSpinBox *self) {
  return self->stepType();
}

//  void QSpinBox::setStepType(StepType stepType)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSpinBox11setStepTypeEN16QAbstractSpinBox8StepTypeE(
    QSpinBox *self,
    QAbstractSpinBox::StepType stepType) {
  self->setStepType(stepType);
}

//  int QSpinBox::displayIntegerBase() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK8QSpinBox18displayIntegerBaseEv(const QSpinBox *self) {
  return self->displayIntegerBase();
}

//  void QSpinBox::setDisplayIntegerBase(int base)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSpinBox21setDisplayIntegerBaseEi(QSpinBox *self, int base) {
  self->setDisplayIntegerBase(base);
}

//  bool QSpinBox::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN8QSpinBox5eventEP6QEvent(QSpinBox *self, QEvent *event) {
  return self->event(event);
}

//  QValidator::State QSpinBox::validate(QString &input, int &pos) const
extern "C" Q_DECL_EXPORT
QValidator::State ritual_ZNK8QSpinBox8validateER7QStringRi(
    const QSpinBox *self,
    QString *input,
    int *pos) {
  return self->validate(*input, *pos);
}

//  int QSpinBox::valueFromText(const QString &text) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK8QSpinBox13valueFromTextERK7QString(
    const QSpinBox *self,
    const QString *text) {
  return self->valueFromText(*text);
}

//  QString QSpinBox::textFromValue(int val) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK8QSpinBox13textFromValueEi(
    const QSpinBox *self,
    int val) {
  return new QString(self->textFromValue(val));
}

//  void QSpinBox::fixup(QString &str) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK8QSpinBox5fixupER7QString(
    const QSpinBox *self,
    QString *str) {
  self->fixup(*str);
}

//  void QSpinBox::setValue(int val)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSpinBox8setValueEi(QSpinBox *self, int val) {
  self->setValue(val);
}

//  void QSpinBox::valueChanged(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSpinBox12valueChangedEi(QSpinBox *self, int a0) {
  self->valueChanged(a0);
}

//  void QSpinBox::textChanged(const QString &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSpinBox11textChangedERK7QString(
    QSpinBox *self,
    const QString *a0) {
  self->textChanged(*a0);
}

//  QSpinBoxPrivate *QSpinBox::d_func()
extern "C" Q_DECL_EXPORT
QSpinBoxPrivate *ritual_ZN8QSpinBox6d_funcEv(QSpinBox *self) {
  return self->d_func();
}

//  const QSpinBoxPrivate *QSpinBox::d_func() const
extern "C" Q_DECL_EXPORT
const QSpinBoxPrivate *ritual_ZNK8QSpinBox6d_funcEv(const QSpinBox *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQSpinBox, for the function named by the
//      key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSpinBox(QSpinBox *self, const char *key, void *call) {
  return static_cast<CuteQSpinBox *>(self)->take(key, call);
}

//  the method list moc wrote for QSpinBox, for the extra method lists of the
//      classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QSpinBox() {
  return &QSpinBox::staticMetaObject;
}

//  bool QSpinBox::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN8QSpinBox5eventEP6QEvent(QSpinBox *self, QEvent *event) {
  return static_cast<OwnQSpinBox *>(self)->OwnQSpinBox::event(event);
}

//  int QSpinBox::valueFromText(const QString &text) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK8QSpinBox13valueFromTextERK7QString(
    const QSpinBox *self,
    const QString *text) {
  return static_cast<const OwnQSpinBox *>(self)->OwnQSpinBox::valueFromText(
      *text);
}

//  QString QSpinBox::textFromValue(int val) const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK8QSpinBox13textFromValueEi(
    const QSpinBox *self,
    int val) {
  return new QString(
      static_cast<const OwnQSpinBox *>(self)->OwnQSpinBox::textFromValue(
          val));
}

#endif  // QT_CONFIG(spinbox)
#endif  // QT_CONFIG(spinbox)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)

//  QValidator::State QSpinBox::validate(QString &input, int &pos) const
extern "C" Q_DECL_EXPORT
QValidator::State ritual_own_ZNK8QSpinBox8validateER7QStringRi(
    const QSpinBox *self,
    QString *input,
    int *pos) {
  return static_cast<const OwnQSpinBox *>(self)->OwnQSpinBox::validate(
      *input,
      *pos);
}

//  void QSpinBox::fixup(QString &str) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK8QSpinBox5fixupER7QString(
    const QSpinBox *self,
    QString *str) {
  static_cast<const OwnQSpinBox *>(self)->OwnQSpinBox::fixup(*str);
}

#endif  // QT_CONFIG(spinbox)
#endif  // QT_CONFIG(spinbox)
