//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qfontcombobox.h, Qt 6.12.0. Changes made here are lost, save
//  the look at some properties ('cuteChecked'), written by hand on
//  2026-12-23, and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtGui/qtguiglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(fontcombobox)
#if QT_CONFIG(fontcombobox)
#include <QtWidgets/qfontcombobox.h>
#include <QtCore/qstring.h>
#include <QtGui/qfont.h>
#include <QtCore/qsize.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <optional>
#include <QtGui/QFont>
#include <QtCore/QString>

//  Only a class built on QFontComboBox may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQFontComboBox : QFontComboBox {
  using QFontComboBox::event;
};

//  A QFontComboBox that Python can take functions over in. Every QFontComboBox
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(fontcombobox)
typedef const QSize * (*CuteQFontComboBoxCall0)(const void *, int *);
#endif  // QT_CONFIG(fontcombobox)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(fontcombobox)
typedef bool (*CuteQFontComboBoxCall1)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(fontcombobox)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(combobox)
typedef void (*CuteQFontComboBoxCall2)(const void *, QAbstractItemModel *, int *);
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
typedef const QSize * (*CuteQFontComboBoxCall3)(const void *, int *);
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
typedef void (*CuteQFontComboBoxCall4)(const void *, int *);
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
typedef void (*CuteQFontComboBoxCall5)(const void *, int *);
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
typedef const QVariant * (*CuteQFontComboBoxCall6)(const void *, int, int *);
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
typedef void (*CuteQFontComboBoxCall7)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
typedef void (*CuteQFontComboBoxCall8)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
typedef void (*CuteQFontComboBoxCall9)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
typedef void (*CuteQFontComboBoxCall10)(const void *, QResizeEvent *, int *);
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
typedef void (*CuteQFontComboBoxCall11)(const void *, QPaintEvent *, int *);
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
typedef void (*CuteQFontComboBoxCall12)(const void *, QShowEvent *, int *);
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
typedef void (*CuteQFontComboBoxCall13)(const void *, QHideEvent *, int *);
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
typedef void (*CuteQFontComboBoxCall14)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
typedef void (*CuteQFontComboBoxCall15)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
typedef void (*CuteQFontComboBoxCall16)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
typedef void (*CuteQFontComboBoxCall17)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(wheelevent)
#if QT_CONFIG(combobox)
typedef void (*CuteQFontComboBoxCall18)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(wheelevent)
#if !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(combobox)
typedef void (*CuteQFontComboBoxCall19)(const void *, QContextMenuEvent *, int *);
#endif  // QT_CONFIG(combobox)
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(combobox)
typedef void (*CuteQFontComboBoxCall20)(const void *, QInputMethodEvent *, int *);
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
typedef void (*CuteQFontComboBoxCall21)(const void *, QStyleOptionComboBox *, int *);
#endif  // QT_CONFIG(combobox)
typedef int (*CuteQFontComboBoxCall22)(const void *, int *);
typedef void (*CuteQFontComboBoxCall23)(const void *, bool, int *);
typedef int (*CuteQFontComboBoxCall24)(const void *, int, int *);
typedef bool (*CuteQFontComboBoxCall25)(const void *, int *);
typedef void * (*CuteQFontComboBoxCall26)(const void *, int *);
typedef void (*CuteQFontComboBoxCall27)(const void *, QMouseEvent *, int *);
typedef void (*CuteQFontComboBoxCall28)(const void *, QMouseEvent *, int *);
typedef void (*CuteQFontComboBoxCall29)(const void *, QEnterEvent *, int *);
typedef void (*CuteQFontComboBoxCall30)(const void *, QEvent *, int *);
typedef void (*CuteQFontComboBoxCall31)(const void *, QMoveEvent *, int *);
typedef void (*CuteQFontComboBoxCall32)(const void *, QCloseEvent *, int *);
#if QT_CONFIG(tabletevent)
typedef void (*CuteQFontComboBoxCall33)(const void *, QTabletEvent *, int *);
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
typedef void (*CuteQFontComboBoxCall34)(const void *, QActionEvent *, int *);
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQFontComboBoxCall35)(const void *, QDragEnterEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQFontComboBoxCall36)(const void *, QDragMoveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQFontComboBoxCall37)(const void *, QDragLeaveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQFontComboBoxCall38)(const void *, QDropEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
typedef bool (*CuteQFontComboBoxCall39)(const void *, const QByteArray *, void *, qintptr *, int *);
typedef int (*CuteQFontComboBoxCall40)(const void *, int, int *);
typedef void (*CuteQFontComboBoxCall41)(const void *, QPainter *, int *);
typedef void * (*CuteQFontComboBoxCall42)(const void *, QPoint *, int *);
typedef void * (*CuteQFontComboBoxCall43)(const void *, int *);
typedef bool (*CuteQFontComboBoxCall44)(const void *, bool, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQFontComboBoxCall45)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQFontComboBoxCall46)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQFontComboBoxCall47)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQFontComboBoxCall48)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQFontComboBoxCall49)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQFontComboBoxCall50)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQFontComboBox : public QFontComboBox {
public:
  using QFontComboBox::QFontComboBox;
  void *taken[51] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(fontcombobox)
    if (!std::strcmp(key, "_ZNK7QWidget8sizeHintEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(fontcombobox)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(fontcombobox)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(fontcombobox)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZN9QComboBox8setModelEP18QAbstractItemModel")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZNK7QWidget15minimumSizeHintEv")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZN9QComboBox9showPopupEv")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZN9QComboBox9hidePopupEv")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZNK7QWidget16inputMethodQueryEN2Qt16InputMethodQueryE")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZN7QWidget12focusInEventEP11QFocusEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZN7QWidget13focusOutEventEP11QFocusEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZN7QWidget11changeEventEP6QEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZN7QWidget11resizeEventEP12QResizeEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZN7QWidget10paintEventEP11QPaintEvent")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZN7QWidget9showEventEP10QShowEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZN7QWidget9hideEventEP10QHideEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZN7QWidget15mousePressEventEP11QMouseEvent")) {
      taken[14] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZN7QWidget17mouseReleaseEventEP11QMouseEvent")) {
      taken[15] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZN7QWidget13keyPressEventEP9QKeyEvent")) {
      taken[16] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZN7QWidget15keyReleaseEventEP9QKeyEvent")) {
      taken[17] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(wheelevent)
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZN7QWidget10wheelEventEP11QWheelEvent")) {
      taken[18] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(wheelevent)
#if !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZN7QWidget16contextMenuEventEP17QContextMenuEvent")) {
      taken[19] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZN7QWidget16inputMethodEventEP17QInputMethodEvent")) {
      taken[20] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZNK9QComboBox15initStyleOptionEP20QStyleOptionComboBox")) {
      taken[21] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZNK12QPaintDevice7devTypeEv")) {
      taken[22] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10setVisibleEb")) {
      taken[23] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget14heightForWidthEi")) {
      taken[24] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget17hasHeightForWidthEv")) {
      taken[25] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11paintEngineEv")) {
      taken[26] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget21mouseDoubleClickEventEP11QMouseEvent")) {
      taken[27] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget14mouseMoveEventEP11QMouseEvent")) {
      taken[28] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10enterEventEP11QEnterEvent")) {
      taken[29] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10leaveEventEP6QEvent")) {
      taken[30] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget9moveEventEP10QMoveEvent")) {
      taken[31] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10closeEventEP11QCloseEvent")) {
      taken[32] = call;
      return true;
    }
#if QT_CONFIG(tabletevent)
    if (!std::strcmp(key, "_ZN7QWidget11tabletEventEP12QTabletEvent")) {
      taken[33] = call;
      return true;
    }
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
    if (!std::strcmp(key, "_ZN7QWidget11actionEventEP12QActionEvent")) {
      taken[34] = call;
      return true;
    }
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget14dragEnterEventEP15QDragEnterEvent")) {
      taken[35] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget13dragMoveEventEP14QDragMoveEvent")) {
      taken[36] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget14dragLeaveEventEP15QDragLeaveEvent")) {
      taken[37] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget9dropEventEP10QDropEvent")) {
      taken[38] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget11nativeEventERK10QByteArrayPvPx")) {
      taken[39] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice6metricENS_17PaintDeviceMetricE")) {
      taken[40] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11initPainterEP8QPainter")) {
      taken[41] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice10redirectedEP6QPoint")) {
      taken[42] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice13sharedPainterEv")) {
      taken[43] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget18focusNextPrevChildEb")) {
      taken[44] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[45] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[46] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[47] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[48] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[49] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[50] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if QT_CONFIG(fontcombobox)
  //  QSize QFontComboBox::sizeHint() const
  QSize sizeHint() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQFontComboBoxCall0 cuteCall = reinterpret_cast<CuteQFontComboBoxCall0>(taken[0]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontComboBox::sizeHint();
  }
#endif  // QT_CONFIG(fontcombobox)

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(fontcombobox)
  //  bool QFontComboBox::event(QEvent *e)
  bool event(QEvent *e) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQFontComboBoxCall1 cuteCall = reinterpret_cast<CuteQFontComboBoxCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFontComboBox::event(e);
  }
#endif  // QT_CONFIG(fontcombobox)
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(combobox)
  //  void QComboBox::setModel(QAbstractItemModel *model)
  void setModel(QAbstractItemModel *model) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQFontComboBoxCall2 cuteCall = reinterpret_cast<CuteQFontComboBoxCall2>(taken[2]);
      cuteCall(this, model, &cuteHandled);
      if (cuteHandled) return;
    }
    QComboBox::setModel(model);
  }
#endif  // QT_CONFIG(combobox)

#if QT_CONFIG(combobox)
  //  QSize QComboBox::minimumSizeHint() const
  QSize minimumSizeHint() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQFontComboBoxCall3 cuteCall = reinterpret_cast<CuteQFontComboBoxCall3>(taken[3]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QComboBox::minimumSizeHint();
  }
#endif  // QT_CONFIG(combobox)

#if QT_CONFIG(combobox)
  //  void QComboBox::showPopup()
  void showPopup() override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQFontComboBoxCall4 cuteCall = reinterpret_cast<CuteQFontComboBoxCall4>(taken[4]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QComboBox::showPopup();
  }
#endif  // QT_CONFIG(combobox)

#if QT_CONFIG(combobox)
  //  void QComboBox::hidePopup()
  void hidePopup() override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQFontComboBoxCall5 cuteCall = reinterpret_cast<CuteQFontComboBoxCall5>(taken[5]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QComboBox::hidePopup();
  }
#endif  // QT_CONFIG(combobox)

#if QT_CONFIG(combobox)
  //  QVariant QComboBox::inputMethodQuery(Qt::InputMethodQuery a0) const
  QVariant inputMethodQuery(Qt::InputMethodQuery a0) const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQFontComboBoxCall6 cuteCall = reinterpret_cast<CuteQFontComboBoxCall6>(taken[6]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QComboBox::inputMethodQuery(a0);
  }
#endif  // QT_CONFIG(combobox)

#if QT_CONFIG(combobox)
  //  void QComboBox::focusInEvent(QFocusEvent *e)
  void focusInEvent(QFocusEvent *e) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQFontComboBoxCall7 cuteCall = reinterpret_cast<CuteQFontComboBoxCall7>(taken[7]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QComboBox::focusInEvent(e);
  }
#endif  // QT_CONFIG(combobox)

#if QT_CONFIG(combobox)
  //  void QComboBox::focusOutEvent(QFocusEvent *e)
  void focusOutEvent(QFocusEvent *e) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQFontComboBoxCall8 cuteCall = reinterpret_cast<CuteQFontComboBoxCall8>(taken[8]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QComboBox::focusOutEvent(e);
  }
#endif  // QT_CONFIG(combobox)

#if QT_CONFIG(combobox)
  //  void QComboBox::changeEvent(QEvent *e)
  void changeEvent(QEvent *e) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQFontComboBoxCall9 cuteCall = reinterpret_cast<CuteQFontComboBoxCall9>(taken[9]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QComboBox::changeEvent(e);
  }
#endif  // QT_CONFIG(combobox)

#if QT_CONFIG(combobox)
  //  void QComboBox::resizeEvent(QResizeEvent *e)
  void resizeEvent(QResizeEvent *e) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQFontComboBoxCall10 cuteCall = reinterpret_cast<CuteQFontComboBoxCall10>(taken[10]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QComboBox::resizeEvent(e);
  }
#endif  // QT_CONFIG(combobox)

#if QT_CONFIG(combobox)
  //  void QComboBox::paintEvent(QPaintEvent *e)
  void paintEvent(QPaintEvent *e) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQFontComboBoxCall11 cuteCall = reinterpret_cast<CuteQFontComboBoxCall11>(taken[11]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QComboBox::paintEvent(e);
  }
#endif  // QT_CONFIG(combobox)

#if QT_CONFIG(combobox)
  //  void QComboBox::showEvent(QShowEvent *e)
  void showEvent(QShowEvent *e) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQFontComboBoxCall12 cuteCall = reinterpret_cast<CuteQFontComboBoxCall12>(taken[12]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QComboBox::showEvent(e);
  }
#endif  // QT_CONFIG(combobox)

#if QT_CONFIG(combobox)
  //  void QComboBox::hideEvent(QHideEvent *e)
  void hideEvent(QHideEvent *e) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQFontComboBoxCall13 cuteCall = reinterpret_cast<CuteQFontComboBoxCall13>(taken[13]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QComboBox::hideEvent(e);
  }
#endif  // QT_CONFIG(combobox)

#if QT_CONFIG(combobox)
  //  void QComboBox::mousePressEvent(QMouseEvent *e)
  void mousePressEvent(QMouseEvent *e) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQFontComboBoxCall14 cuteCall = reinterpret_cast<CuteQFontComboBoxCall14>(taken[14]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QComboBox::mousePressEvent(e);
  }
#endif  // QT_CONFIG(combobox)

#if QT_CONFIG(combobox)
  //  void QComboBox::mouseReleaseEvent(QMouseEvent *e)
  void mouseReleaseEvent(QMouseEvent *e) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQFontComboBoxCall15 cuteCall = reinterpret_cast<CuteQFontComboBoxCall15>(taken[15]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QComboBox::mouseReleaseEvent(e);
  }
#endif  // QT_CONFIG(combobox)

#if QT_CONFIG(combobox)
  //  void QComboBox::keyPressEvent(QKeyEvent *e)
  void keyPressEvent(QKeyEvent *e) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQFontComboBoxCall16 cuteCall = reinterpret_cast<CuteQFontComboBoxCall16>(taken[16]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QComboBox::keyPressEvent(e);
  }
#endif  // QT_CONFIG(combobox)

#if QT_CONFIG(combobox)
  //  void QComboBox::keyReleaseEvent(QKeyEvent *e)
  void keyReleaseEvent(QKeyEvent *e) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQFontComboBoxCall17 cuteCall = reinterpret_cast<CuteQFontComboBoxCall17>(taken[17]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QComboBox::keyReleaseEvent(e);
  }
#endif  // QT_CONFIG(combobox)

#if QT_CONFIG(wheelevent)
#if QT_CONFIG(combobox)
  //  void QComboBox::wheelEvent(QWheelEvent *e)
  void wheelEvent(QWheelEvent *e) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQFontComboBoxCall18 cuteCall = reinterpret_cast<CuteQFontComboBoxCall18>(taken[18]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QComboBox::wheelEvent(e);
  }
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(wheelevent)

#if !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(combobox)
  //  void QComboBox::contextMenuEvent(QContextMenuEvent *e)
  void contextMenuEvent(QContextMenuEvent *e) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQFontComboBoxCall19 cuteCall = reinterpret_cast<CuteQFontComboBoxCall19>(taken[19]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QComboBox::contextMenuEvent(e);
  }
#endif  // QT_CONFIG(combobox)
#endif  // !defined(QT_NO_CONTEXTMENU)

#if QT_CONFIG(combobox)
  //  void QComboBox::inputMethodEvent(QInputMethodEvent *a0)
  void inputMethodEvent(QInputMethodEvent *a0) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQFontComboBoxCall20 cuteCall = reinterpret_cast<CuteQFontComboBoxCall20>(taken[20]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QComboBox::inputMethodEvent(a0);
  }
#endif  // QT_CONFIG(combobox)

#if QT_CONFIG(combobox)
  //  void QComboBox::initStyleOption(QStyleOptionComboBox *option) const
  void initStyleOption(QStyleOptionComboBox *option) const override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQFontComboBoxCall21 cuteCall = reinterpret_cast<CuteQFontComboBoxCall21>(taken[21]);
      cuteCall(this, option, &cuteHandled);
      if (cuteHandled) return;
    }
    QComboBox::initStyleOption(option);
  }
#endif  // QT_CONFIG(combobox)

  //  int QWidget::devType() const
  int devType() const override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQFontComboBoxCall22 cuteCall = reinterpret_cast<CuteQFontComboBoxCall22>(taken[22]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::devType();
  }

  //  void QWidget::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQFontComboBoxCall23 cuteCall = reinterpret_cast<CuteQFontComboBoxCall23>(taken[23]);
      cuteCall(this, visible, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::setVisible(visible);
  }

  //  int QWidget::heightForWidth(int a0) const
  int heightForWidth(int a0) const override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQFontComboBoxCall24 cuteCall = reinterpret_cast<CuteQFontComboBoxCall24>(taken[24]);
      int cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::heightForWidth(a0);
  }

  //  bool QWidget::hasHeightForWidth() const
  bool hasHeightForWidth() const override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQFontComboBoxCall25 cuteCall = reinterpret_cast<CuteQFontComboBoxCall25>(taken[25]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::hasHeightForWidth();
  }

  //  QPaintEngine *QWidget::paintEngine() const
  QPaintEngine *paintEngine() const override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQFontComboBoxCall26 cuteCall = reinterpret_cast<CuteQFontComboBoxCall26>(taken[26]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintEngine *>(cuteGiven);
    }
    return QWidget::paintEngine();
  }

  //  void QWidget::mouseDoubleClickEvent(QMouseEvent *event)
  void mouseDoubleClickEvent(QMouseEvent *event) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQFontComboBoxCall27 cuteCall = reinterpret_cast<CuteQFontComboBoxCall27>(taken[27]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseDoubleClickEvent(event);
  }

  //  void QWidget::mouseMoveEvent(QMouseEvent *event)
  void mouseMoveEvent(QMouseEvent *event) override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQFontComboBoxCall28 cuteCall = reinterpret_cast<CuteQFontComboBoxCall28>(taken[28]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseMoveEvent(event);
  }

  //  void QWidget::enterEvent(QEnterEvent *event)
  void enterEvent(QEnterEvent *event) override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQFontComboBoxCall29 cuteCall = reinterpret_cast<CuteQFontComboBoxCall29>(taken[29]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::enterEvent(event);
  }

  //  void QWidget::leaveEvent(QEvent *event)
  void leaveEvent(QEvent *event) override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQFontComboBoxCall30 cuteCall = reinterpret_cast<CuteQFontComboBoxCall30>(taken[30]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::leaveEvent(event);
  }

  //  void QWidget::moveEvent(QMoveEvent *event)
  void moveEvent(QMoveEvent *event) override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQFontComboBoxCall31 cuteCall = reinterpret_cast<CuteQFontComboBoxCall31>(taken[31]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::moveEvent(event);
  }

  //  void QWidget::closeEvent(QCloseEvent *event)
  void closeEvent(QCloseEvent *event) override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQFontComboBoxCall32 cuteCall = reinterpret_cast<CuteQFontComboBoxCall32>(taken[32]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::closeEvent(event);
  }

#if QT_CONFIG(tabletevent)
  //  void QWidget::tabletEvent(QTabletEvent *event)
  void tabletEvent(QTabletEvent *event) override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQFontComboBoxCall33 cuteCall = reinterpret_cast<CuteQFontComboBoxCall33>(taken[33]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::tabletEvent(event);
  }
#endif  // QT_CONFIG(tabletevent)

#if !defined(QT_NO_ACTION)
  //  void QWidget::actionEvent(QActionEvent *event)
  void actionEvent(QActionEvent *event) override {
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQFontComboBoxCall34 cuteCall = reinterpret_cast<CuteQFontComboBoxCall34>(taken[34]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::actionEvent(event);
  }
#endif  // !defined(QT_NO_ACTION)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragEnterEvent(QDragEnterEvent *event)
  void dragEnterEvent(QDragEnterEvent *event) override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQFontComboBoxCall35 cuteCall = reinterpret_cast<CuteQFontComboBoxCall35>(taken[35]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragEnterEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragMoveEvent(QDragMoveEvent *event)
  void dragMoveEvent(QDragMoveEvent *event) override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQFontComboBoxCall36 cuteCall = reinterpret_cast<CuteQFontComboBoxCall36>(taken[36]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragMoveEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragLeaveEvent(QDragLeaveEvent *event)
  void dragLeaveEvent(QDragLeaveEvent *event) override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQFontComboBoxCall37 cuteCall = reinterpret_cast<CuteQFontComboBoxCall37>(taken[37]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragLeaveEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dropEvent(QDropEvent *event)
  void dropEvent(QDropEvent *event) override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQFontComboBoxCall38 cuteCall = reinterpret_cast<CuteQFontComboBoxCall38>(taken[38]);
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
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQFontComboBoxCall39 cuteCall = reinterpret_cast<CuteQFontComboBoxCall39>(taken[39]);
      bool cuteGiven = cuteCall(this, &eventType, message, result, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::nativeEvent(eventType, message, result);
  }

  //  int QWidget::metric(PaintDeviceMetric a0) const
  int metric(QPaintDevice::PaintDeviceMetric a0) const override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQFontComboBoxCall40 cuteCall = reinterpret_cast<CuteQFontComboBoxCall40>(taken[40]);
      int cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::metric(a0);
  }

  //  void QWidget::initPainter(QPainter *painter) const
  void initPainter(QPainter *painter) const override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQFontComboBoxCall41 cuteCall = reinterpret_cast<CuteQFontComboBoxCall41>(taken[41]);
      cuteCall(this, painter, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::initPainter(painter);
  }

  //  QPaintDevice *QWidget::redirected(QPoint *offset) const
  QPaintDevice *redirected(QPoint *offset) const override {
    if (taken[42]) {
      int cuteHandled = 0;
      CuteQFontComboBoxCall42 cuteCall = reinterpret_cast<CuteQFontComboBoxCall42>(taken[42]);
      void * cuteGiven = cuteCall(this, offset, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintDevice *>(cuteGiven);
    }
    return QWidget::redirected(offset);
  }

  //  QPainter *QWidget::sharedPainter() const
  QPainter *sharedPainter() const override {
    if (taken[43]) {
      int cuteHandled = 0;
      CuteQFontComboBoxCall43 cuteCall = reinterpret_cast<CuteQFontComboBoxCall43>(taken[43]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPainter *>(cuteGiven);
    }
    return QWidget::sharedPainter();
  }

  //  bool QWidget::focusNextPrevChild(bool next)
  bool focusNextPrevChild(bool next) override {
    if (taken[44]) {
      int cuteHandled = 0;
      CuteQFontComboBoxCall44 cuteCall = reinterpret_cast<CuteQFontComboBoxCall44>(taken[44]);
      bool cuteGiven = cuteCall(this, next, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::focusNextPrevChild(next);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[45]) {
      int cuteHandled = 0;
      CuteQFontComboBoxCall45 cuteCall = reinterpret_cast<CuteQFontComboBoxCall45>(taken[45]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[46]) {
      int cuteHandled = 0;
      CuteQFontComboBoxCall46 cuteCall = reinterpret_cast<CuteQFontComboBoxCall46>(taken[46]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[47]) {
      int cuteHandled = 0;
      CuteQFontComboBoxCall47 cuteCall = reinterpret_cast<CuteQFontComboBoxCall47>(taken[47]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[48]) {
      int cuteHandled = 0;
      CuteQFontComboBoxCall48 cuteCall = reinterpret_cast<CuteQFontComboBoxCall48>(taken[48]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[49]) {
      int cuteHandled = 0;
      CuteQFontComboBoxCall49 cuteCall = reinterpret_cast<CuteQFontComboBoxCall49>(taken[49]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[50]) {
      int cuteHandled = 0;
      CuteQFontComboBoxCall50 cuteCall = reinterpret_cast<CuteQFontComboBoxCall50>(taken[50]);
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
    return cuteClassMeta ? cuteClassMeta : QFontComboBox::metaObject();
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
    return QFontComboBox::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QFontComboBox::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK13QFontComboBox10metaObjectEv(
    const QFontComboBox *self) {
  return self->metaObject();
}

//  void *QFontComboBox::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN13QFontComboBox11qt_metacastEPKc(
    QFontComboBox *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QFontComboBox::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN13QFontComboBox11qt_metacallEN11QMetaObject4CallEiPPv(
    QFontComboBox *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QFontComboBox::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN13QFontComboBox2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QFontComboBox::tr(s, c, n));
}

//  QFontComboBox::QFontComboBox(QWidget *parent)
extern "C" Q_DECL_EXPORT
QFontComboBox *ritual_ZN13QFontComboBoxC1EP7QWidget(QWidget *parent) {
  return new CuteQFontComboBox(parent);
}

//  QFontComboBox::~QFontComboBox()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QFontComboBoxD1Ev(QFontComboBox *self) {
  delete self;
}

//  void QFontComboBox::setWritingSystem(QFontDatabase::WritingSystem a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QFontComboBox16setWritingSystemEN13QFontDatabase13WritingSystemE(
    QFontComboBox *self,
    QFontDatabase::WritingSystem a0) {
  self->setWritingSystem(a0);
}

//  QFontDatabase::WritingSystem QFontComboBox::writingSystem() const
extern "C" Q_DECL_EXPORT
QFontDatabase::WritingSystem ritual_ZNK13QFontComboBox13writingSystemEv(
    const QFontComboBox *self) {
  return self->writingSystem();
}

//  void QFontComboBox::setFontFilters(FontFilters filters)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QFontComboBox14setFontFiltersE6QFlagsINS_10FontFilterEE(
    QFontComboBox *self,
    int filters) {
  self->setFontFilters(QFlags<QFontComboBox::FontFilter>::fromInt(filters));
}

//  FontFilters QFontComboBox::fontFilters() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13QFontComboBox11fontFiltersEv(const QFontComboBox *self) {
  return static_cast<int>(self->fontFilters().toInt());
}

//  QFont QFontComboBox::currentFont() const
extern "C" Q_DECL_EXPORT
QFont *ritual_ZNK13QFontComboBox11currentFontEv(const QFontComboBox *self) {
  return new QFont(self->currentFont());
}

//  QSize QFontComboBox::sizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK13QFontComboBox8sizeHintEv(const QFontComboBox *self) {
  return new QSize(self->sizeHint());
}

//  void QFontComboBox::setSampleTextForSystem(QFontDatabase::WritingSystem
//      writingSystem, const QString &sampleText)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QFontComboBox22setSampleTextForSystemEN13QFontDatabase13WritingSystemERK7QString(
    QFontComboBox *self,
    QFontDatabase::WritingSystem writingSystem,
    const QString *sampleText) {
  self->setSampleTextForSystem(writingSystem, *sampleText);
}

//  QString QFontComboBox::sampleTextForSystem(QFontDatabase::WritingSystem
//      writingSystem) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13QFontComboBox19sampleTextForSystemEN13QFontDatabase13WritingSystemE(
    const QFontComboBox *self,
    QFontDatabase::WritingSystem writingSystem) {
  return new QString(self->sampleTextForSystem(writingSystem));
}

//  void QFontComboBox::setSampleTextForFont(const QString &fontFamily, const
//      QString &sampleText)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QFontComboBox20setSampleTextForFontERK7QStringS2_(
    QFontComboBox *self,
    const QString *fontFamily,
    const QString *sampleText) {
  self->setSampleTextForFont(*fontFamily, *sampleText);
}

//  QString QFontComboBox::sampleTextForFont(const QString &fontFamily) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13QFontComboBox17sampleTextForFontERK7QString(
    const QFontComboBox *self,
    const QString *fontFamily) {
  return new QString(self->sampleTextForFont(*fontFamily));
}

//  void QFontComboBox::setDisplayFont(const QString &fontFamily, const QFont
//      &font)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QFontComboBox14setDisplayFontERK7QStringRK5QFont(
    QFontComboBox *self,
    const QString *fontFamily,
    const QFont *font) {
  self->setDisplayFont(*fontFamily, *font);
}

//  std::optional<QFont> QFontComboBox::displayFont(const QString
//      &fontFamily) const
extern "C" Q_DECL_EXPORT
QFont *ritual_ZNK13QFontComboBox11displayFontERK7QString(
    const QFontComboBox *self,
    const QString *fontFamily) {
  return [](std::optional<QFont> given) -> QFont * {
    return given ? new QFont(std::move(*given)) : nullptr;
  }(
      self->displayFont(
          *fontFamily));
}

//  void QFontComboBox::setCurrentFont(const QFont &f)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QFontComboBox14setCurrentFontERK5QFont(
    QFontComboBox *self,
    const QFont *f) {
  self->setCurrentFont(*f);
}

//  void QFontComboBox::currentFontChanged(const QFont &f)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QFontComboBox18currentFontChangedERK5QFont(
    QFontComboBox *self,
    const QFont *f) {
  self->currentFontChanged(*f);
}

//  bool QFontComboBox::event(QEvent *e)
extern "C" Q_DECL_EXPORT
bool ritual_ZN13QFontComboBox5eventEP6QEvent(
    QFontComboBox *self,
    QEvent *e) {
  return self->event(e);
}



//  a Python function taken by a CuteQFontComboBox, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QFontComboBox(
    QFontComboBox *self,
    const char *key,
    void *call) {
  return static_cast<CuteQFontComboBox *>(self)->take(key, call);
}

//  the method list moc wrote for QFontComboBox, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QFontComboBox() {
  return &QFontComboBox::staticMetaObject;
}

//  QSize QFontComboBox::sizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_own_ZNK13QFontComboBox8sizeHintEv(const QFontComboBox *self) {
  return new QSize(self->QFontComboBox::sizeHint());
}

//  bool QFontComboBox::event(QEvent *e)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN13QFontComboBox5eventEP6QEvent(
    QFontComboBox *self,
    QEvent *e) {
  return static_cast<OwnQFontComboBox *>(self)->OwnQFontComboBox::event(e);
}

//  a std::optional<QFont> a ritual of QFontComboBox gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QFontComboBox__std_optional_QFont(
    std::optional<QFont> *self) {
  delete self;
}

#endif  // QT_CONFIG(fontcombobox)
#endif  // QT_CONFIG(fontcombobox)
