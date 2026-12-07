//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qcolordialog.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(colordialog)
#if QT_CONFIG(colordialog)
#include <QtWidgets/qcolordialog.h>
#include <QtCore/qstring.h>
#include <QtGui/qcolor.h>
#include <QtCore/qsize.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on QColorDialog may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQColorDialog : QColorDialog {
  using QColorDialog::changeEvent;
  using QColorDialog::done;
};

//  A QColorDialog that Python can take functions over in. Every QColorDialog
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(colordialog)
typedef void (*CuteQColorDialogCall0)(const void *, bool, int *);
#endif  // QT_CONFIG(colordialog)
#if QT_CONFIG(colordialog)
typedef void (*CuteQColorDialogCall1)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(colordialog)
#if QT_CONFIG(dialog)
#if QT_CONFIG(colordialog)
typedef void (*CuteQColorDialogCall2)(const void *, int, int *);
#endif  // QT_CONFIG(colordialog)
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef const QSize * (*CuteQColorDialogCall3)(const void *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef const QSize * (*CuteQColorDialogCall4)(const void *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef void (*CuteQColorDialogCall5)(const void *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef int (*CuteQColorDialogCall6)(const void *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef void (*CuteQColorDialogCall7)(const void *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef void (*CuteQColorDialogCall8)(const void *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef void (*CuteQColorDialogCall9)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef void (*CuteQColorDialogCall10)(const void *, QCloseEvent *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef void (*CuteQColorDialogCall11)(const void *, QShowEvent *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef void (*CuteQColorDialogCall12)(const void *, QResizeEvent *, int *);
#endif  // QT_CONFIG(dialog)
#if !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(dialog)
typedef void (*CuteQColorDialogCall13)(const void *, QContextMenuEvent *, int *);
#endif  // QT_CONFIG(dialog)
#endif  // !defined(QT_NO_CONTEXTMENU)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(dialog)
typedef bool (*CuteQColorDialogCall14)(const void *, QObject *, QEvent *, int *);
#endif  // QT_CONFIG(dialog)
#endif  // !defined(QT_NO_QOBJECT)
typedef int (*CuteQColorDialogCall15)(const void *, int *);
typedef int (*CuteQColorDialogCall16)(const void *, int, int *);
typedef bool (*CuteQColorDialogCall17)(const void *, int *);
typedef void * (*CuteQColorDialogCall18)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQColorDialogCall19)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
typedef void (*CuteQColorDialogCall20)(const void *, QMouseEvent *, int *);
typedef void (*CuteQColorDialogCall21)(const void *, QMouseEvent *, int *);
typedef void (*CuteQColorDialogCall22)(const void *, QMouseEvent *, int *);
typedef void (*CuteQColorDialogCall23)(const void *, QMouseEvent *, int *);
#if QT_CONFIG(wheelevent)
typedef void (*CuteQColorDialogCall24)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(wheelevent)
typedef void (*CuteQColorDialogCall25)(const void *, QKeyEvent *, int *);
typedef void (*CuteQColorDialogCall26)(const void *, QFocusEvent *, int *);
typedef void (*CuteQColorDialogCall27)(const void *, QFocusEvent *, int *);
typedef void (*CuteQColorDialogCall28)(const void *, QEnterEvent *, int *);
typedef void (*CuteQColorDialogCall29)(const void *, QEvent *, int *);
typedef void (*CuteQColorDialogCall30)(const void *, QPaintEvent *, int *);
typedef void (*CuteQColorDialogCall31)(const void *, QMoveEvent *, int *);
#if QT_CONFIG(tabletevent)
typedef void (*CuteQColorDialogCall32)(const void *, QTabletEvent *, int *);
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
typedef void (*CuteQColorDialogCall33)(const void *, QActionEvent *, int *);
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQColorDialogCall34)(const void *, QDragEnterEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQColorDialogCall35)(const void *, QDragMoveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQColorDialogCall36)(const void *, QDragLeaveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQColorDialogCall37)(const void *, QDropEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
typedef void (*CuteQColorDialogCall38)(const void *, QHideEvent *, int *);
typedef bool (*CuteQColorDialogCall39)(const void *, const QByteArray *, void *, qintptr *, int *);
typedef int (*CuteQColorDialogCall40)(const void *, int, int *);
typedef void (*CuteQColorDialogCall41)(const void *, QPainter *, int *);
typedef void * (*CuteQColorDialogCall42)(const void *, QPoint *, int *);
typedef void * (*CuteQColorDialogCall43)(const void *, int *);
typedef void (*CuteQColorDialogCall44)(const void *, QInputMethodEvent *, int *);
typedef const QVariant * (*CuteQColorDialogCall45)(const void *, int, int *);
typedef bool (*CuteQColorDialogCall46)(const void *, bool, int *);
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQColorDialogCall47)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQColorDialogCall48)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQColorDialogCall49)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQColorDialogCall50)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQColorDialogCall51)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQColorDialog : public QColorDialog {
public:
  using QColorDialog::QColorDialog;
  void *taken[52] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(colordialog)
    if (!std::strcmp(key, "_ZN7QWidget10setVisibleEb")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(colordialog)
#if QT_CONFIG(colordialog)
    if (!std::strcmp(key, "_ZN7QWidget11changeEventEP6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(colordialog)
#if QT_CONFIG(dialog)
#if QT_CONFIG(colordialog)
    if (!std::strcmp(key, "_ZN7QDialog4doneEi")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(colordialog)
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZNK7QWidget8sizeHintEv")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZNK7QWidget15minimumSizeHintEv")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZN7QDialog4openEv")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZN7QDialog4execEv")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZN7QDialog6acceptEv")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZN7QDialog6rejectEv")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZN7QWidget13keyPressEventEP9QKeyEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZN7QWidget10closeEventEP11QCloseEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZN7QWidget9showEventEP10QShowEvent")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZN7QWidget11resizeEventEP12QResizeEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
#if !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZN7QWidget16contextMenuEventEP17QContextMenuEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
#endif  // !defined(QT_NO_CONTEXTMENU)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[14] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
#endif  // !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZNK12QPaintDevice7devTypeEv")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget14heightForWidthEi")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget17hasHeightForWidthEv")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11paintEngineEv")) {
      taken[18] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[19] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QWidget15mousePressEventEP11QMouseEvent")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget17mouseReleaseEventEP11QMouseEvent")) {
      taken[21] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget21mouseDoubleClickEventEP11QMouseEvent")) {
      taken[22] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget14mouseMoveEventEP11QMouseEvent")) {
      taken[23] = call;
      return true;
    }
#if QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWidget10wheelEventEP11QWheelEvent")) {
      taken[24] = call;
      return true;
    }
#endif  // QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWidget15keyReleaseEventEP9QKeyEvent")) {
      taken[25] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget12focusInEventEP11QFocusEvent")) {
      taken[26] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget13focusOutEventEP11QFocusEvent")) {
      taken[27] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10enterEventEP11QEnterEvent")) {
      taken[28] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10leaveEventEP6QEvent")) {
      taken[29] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10paintEventEP11QPaintEvent")) {
      taken[30] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget9moveEventEP10QMoveEvent")) {
      taken[31] = call;
      return true;
    }
#if QT_CONFIG(tabletevent)
    if (!std::strcmp(key, "_ZN7QWidget11tabletEventEP12QTabletEvent")) {
      taken[32] = call;
      return true;
    }
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
    if (!std::strcmp(key, "_ZN7QWidget11actionEventEP12QActionEvent")) {
      taken[33] = call;
      return true;
    }
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget14dragEnterEventEP15QDragEnterEvent")) {
      taken[34] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget13dragMoveEventEP14QDragMoveEvent")) {
      taken[35] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget14dragLeaveEventEP15QDragLeaveEvent")) {
      taken[36] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget9dropEventEP10QDropEvent")) {
      taken[37] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget9hideEventEP10QHideEvent")) {
      taken[38] = call;
      return true;
    }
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
    if (!std::strcmp(key, "_ZN7QWidget16inputMethodEventEP17QInputMethodEvent")) {
      taken[44] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget16inputMethodQueryEN2Qt16InputMethodQueryE")) {
      taken[45] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget18focusNextPrevChildEb")) {
      taken[46] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[47] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[48] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[49] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[50] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[51] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if QT_CONFIG(colordialog)
  //  void QColorDialog::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQColorDialogCall0 cuteCall = reinterpret_cast<CuteQColorDialogCall0>(taken[0]);
      cuteCall(this, visible, &cuteHandled);
      if (cuteHandled) return;
    }
    QColorDialog::setVisible(visible);
  }
#endif  // QT_CONFIG(colordialog)

#if QT_CONFIG(colordialog)
  //  void QColorDialog::changeEvent(QEvent *event)
  void changeEvent(QEvent *event) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQColorDialogCall1 cuteCall = reinterpret_cast<CuteQColorDialogCall1>(taken[1]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QColorDialog::changeEvent(event);
  }
#endif  // QT_CONFIG(colordialog)

#if QT_CONFIG(dialog)
#if QT_CONFIG(colordialog)
  //  void QColorDialog::done(int result)
  void done(int result) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQColorDialogCall2 cuteCall = reinterpret_cast<CuteQColorDialogCall2>(taken[2]);
      cuteCall(this, result, &cuteHandled);
      if (cuteHandled) return;
    }
    QColorDialog::done(result);
  }
#endif  // QT_CONFIG(colordialog)
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
  //  QSize QDialog::sizeHint() const
  QSize sizeHint() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQColorDialogCall3 cuteCall = reinterpret_cast<CuteQColorDialogCall3>(taken[3]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QDialog::sizeHint();
  }
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
  //  QSize QDialog::minimumSizeHint() const
  QSize minimumSizeHint() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQColorDialogCall4 cuteCall = reinterpret_cast<CuteQColorDialogCall4>(taken[4]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QDialog::minimumSizeHint();
  }
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
  //  void QDialog::open()
  void open() override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQColorDialogCall5 cuteCall = reinterpret_cast<CuteQColorDialogCall5>(taken[5]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QDialog::open();
  }
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
  //  int QDialog::exec()
  int exec() override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQColorDialogCall6 cuteCall = reinterpret_cast<CuteQColorDialogCall6>(taken[6]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QDialog::exec();
  }
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
  //  void QDialog::accept()
  void accept() override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQColorDialogCall7 cuteCall = reinterpret_cast<CuteQColorDialogCall7>(taken[7]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QDialog::accept();
  }
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
  //  void QDialog::reject()
  void reject() override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQColorDialogCall8 cuteCall = reinterpret_cast<CuteQColorDialogCall8>(taken[8]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QDialog::reject();
  }
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
  //  void QDialog::keyPressEvent(QKeyEvent *a0)
  void keyPressEvent(QKeyEvent *a0) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQColorDialogCall9 cuteCall = reinterpret_cast<CuteQColorDialogCall9>(taken[9]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QDialog::keyPressEvent(a0);
  }
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
  //  void QDialog::closeEvent(QCloseEvent *a0)
  void closeEvent(QCloseEvent *a0) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQColorDialogCall10 cuteCall = reinterpret_cast<CuteQColorDialogCall10>(taken[10]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QDialog::closeEvent(a0);
  }
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
  //  void QDialog::showEvent(QShowEvent *a0)
  void showEvent(QShowEvent *a0) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQColorDialogCall11 cuteCall = reinterpret_cast<CuteQColorDialogCall11>(taken[11]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QDialog::showEvent(a0);
  }
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
  //  void QDialog::resizeEvent(QResizeEvent *a0)
  void resizeEvent(QResizeEvent *a0) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQColorDialogCall12 cuteCall = reinterpret_cast<CuteQColorDialogCall12>(taken[12]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QDialog::resizeEvent(a0);
  }
#endif  // QT_CONFIG(dialog)

#if !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(dialog)
  //  void QDialog::contextMenuEvent(QContextMenuEvent *a0)
  void contextMenuEvent(QContextMenuEvent *a0) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQColorDialogCall13 cuteCall = reinterpret_cast<CuteQColorDialogCall13>(taken[13]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QDialog::contextMenuEvent(a0);
  }
#endif  // QT_CONFIG(dialog)
#endif  // !defined(QT_NO_CONTEXTMENU)

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(dialog)
  //  bool QDialog::eventFilter(QObject *a0, QEvent *a1)
  bool eventFilter(QObject *a0, QEvent *a1) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQColorDialogCall14 cuteCall = reinterpret_cast<CuteQColorDialogCall14>(taken[14]);
      bool cuteGiven = cuteCall(this, a0, a1, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QDialog::eventFilter(a0, a1);
  }
#endif  // QT_CONFIG(dialog)
#endif  // !defined(QT_NO_QOBJECT)

  //  int QWidget::devType() const
  int devType() const override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQColorDialogCall15 cuteCall = reinterpret_cast<CuteQColorDialogCall15>(taken[15]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::devType();
  }

  //  int QWidget::heightForWidth(int a0) const
  int heightForWidth(int a0) const override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQColorDialogCall16 cuteCall = reinterpret_cast<CuteQColorDialogCall16>(taken[16]);
      int cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::heightForWidth(a0);
  }

  //  bool QWidget::hasHeightForWidth() const
  bool hasHeightForWidth() const override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQColorDialogCall17 cuteCall = reinterpret_cast<CuteQColorDialogCall17>(taken[17]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::hasHeightForWidth();
  }

  //  QPaintEngine *QWidget::paintEngine() const
  QPaintEngine *paintEngine() const override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQColorDialogCall18 cuteCall = reinterpret_cast<CuteQColorDialogCall18>(taken[18]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintEngine *>(cuteGiven);
    }
    return QWidget::paintEngine();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QWidget::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQColorDialogCall19 cuteCall = reinterpret_cast<CuteQColorDialogCall19>(taken[19]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  void QWidget::mousePressEvent(QMouseEvent *event)
  void mousePressEvent(QMouseEvent *event) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQColorDialogCall20 cuteCall = reinterpret_cast<CuteQColorDialogCall20>(taken[20]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mousePressEvent(event);
  }

  //  void QWidget::mouseReleaseEvent(QMouseEvent *event)
  void mouseReleaseEvent(QMouseEvent *event) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQColorDialogCall21 cuteCall = reinterpret_cast<CuteQColorDialogCall21>(taken[21]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseReleaseEvent(event);
  }

  //  void QWidget::mouseDoubleClickEvent(QMouseEvent *event)
  void mouseDoubleClickEvent(QMouseEvent *event) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQColorDialogCall22 cuteCall = reinterpret_cast<CuteQColorDialogCall22>(taken[22]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseDoubleClickEvent(event);
  }

  //  void QWidget::mouseMoveEvent(QMouseEvent *event)
  void mouseMoveEvent(QMouseEvent *event) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQColorDialogCall23 cuteCall = reinterpret_cast<CuteQColorDialogCall23>(taken[23]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseMoveEvent(event);
  }

#if QT_CONFIG(wheelevent)
  //  void QWidget::wheelEvent(QWheelEvent *event)
  void wheelEvent(QWheelEvent *event) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQColorDialogCall24 cuteCall = reinterpret_cast<CuteQColorDialogCall24>(taken[24]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::wheelEvent(event);
  }
#endif  // QT_CONFIG(wheelevent)

  //  void QWidget::keyReleaseEvent(QKeyEvent *event)
  void keyReleaseEvent(QKeyEvent *event) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQColorDialogCall25 cuteCall = reinterpret_cast<CuteQColorDialogCall25>(taken[25]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::keyReleaseEvent(event);
  }

  //  void QWidget::focusInEvent(QFocusEvent *event)
  void focusInEvent(QFocusEvent *event) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQColorDialogCall26 cuteCall = reinterpret_cast<CuteQColorDialogCall26>(taken[26]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusInEvent(event);
  }

  //  void QWidget::focusOutEvent(QFocusEvent *event)
  void focusOutEvent(QFocusEvent *event) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQColorDialogCall27 cuteCall = reinterpret_cast<CuteQColorDialogCall27>(taken[27]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusOutEvent(event);
  }

  //  void QWidget::enterEvent(QEnterEvent *event)
  void enterEvent(QEnterEvent *event) override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQColorDialogCall28 cuteCall = reinterpret_cast<CuteQColorDialogCall28>(taken[28]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::enterEvent(event);
  }

  //  void QWidget::leaveEvent(QEvent *event)
  void leaveEvent(QEvent *event) override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQColorDialogCall29 cuteCall = reinterpret_cast<CuteQColorDialogCall29>(taken[29]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::leaveEvent(event);
  }

  //  void QWidget::paintEvent(QPaintEvent *event)
  void paintEvent(QPaintEvent *event) override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQColorDialogCall30 cuteCall = reinterpret_cast<CuteQColorDialogCall30>(taken[30]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::paintEvent(event);
  }

  //  void QWidget::moveEvent(QMoveEvent *event)
  void moveEvent(QMoveEvent *event) override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQColorDialogCall31 cuteCall = reinterpret_cast<CuteQColorDialogCall31>(taken[31]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::moveEvent(event);
  }

#if QT_CONFIG(tabletevent)
  //  void QWidget::tabletEvent(QTabletEvent *event)
  void tabletEvent(QTabletEvent *event) override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQColorDialogCall32 cuteCall = reinterpret_cast<CuteQColorDialogCall32>(taken[32]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::tabletEvent(event);
  }
#endif  // QT_CONFIG(tabletevent)

#if !defined(QT_NO_ACTION)
  //  void QWidget::actionEvent(QActionEvent *event)
  void actionEvent(QActionEvent *event) override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQColorDialogCall33 cuteCall = reinterpret_cast<CuteQColorDialogCall33>(taken[33]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::actionEvent(event);
  }
#endif  // !defined(QT_NO_ACTION)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragEnterEvent(QDragEnterEvent *event)
  void dragEnterEvent(QDragEnterEvent *event) override {
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQColorDialogCall34 cuteCall = reinterpret_cast<CuteQColorDialogCall34>(taken[34]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragEnterEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragMoveEvent(QDragMoveEvent *event)
  void dragMoveEvent(QDragMoveEvent *event) override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQColorDialogCall35 cuteCall = reinterpret_cast<CuteQColorDialogCall35>(taken[35]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragMoveEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragLeaveEvent(QDragLeaveEvent *event)
  void dragLeaveEvent(QDragLeaveEvent *event) override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQColorDialogCall36 cuteCall = reinterpret_cast<CuteQColorDialogCall36>(taken[36]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragLeaveEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dropEvent(QDropEvent *event)
  void dropEvent(QDropEvent *event) override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQColorDialogCall37 cuteCall = reinterpret_cast<CuteQColorDialogCall37>(taken[37]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dropEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

  //  void QWidget::hideEvent(QHideEvent *event)
  void hideEvent(QHideEvent *event) override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQColorDialogCall38 cuteCall = reinterpret_cast<CuteQColorDialogCall38>(taken[38]);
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
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQColorDialogCall39 cuteCall = reinterpret_cast<CuteQColorDialogCall39>(taken[39]);
      bool cuteGiven = cuteCall(this, &eventType, message, result, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::nativeEvent(eventType, message, result);
  }

  //  int QWidget::metric(PaintDeviceMetric a0) const
  int metric(QPaintDevice::PaintDeviceMetric a0) const override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQColorDialogCall40 cuteCall = reinterpret_cast<CuteQColorDialogCall40>(taken[40]);
      int cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::metric(a0);
  }

  //  void QWidget::initPainter(QPainter *painter) const
  void initPainter(QPainter *painter) const override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQColorDialogCall41 cuteCall = reinterpret_cast<CuteQColorDialogCall41>(taken[41]);
      cuteCall(this, painter, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::initPainter(painter);
  }

  //  QPaintDevice *QWidget::redirected(QPoint *offset) const
  QPaintDevice *redirected(QPoint *offset) const override {
    if (taken[42]) {
      int cuteHandled = 0;
      CuteQColorDialogCall42 cuteCall = reinterpret_cast<CuteQColorDialogCall42>(taken[42]);
      void * cuteGiven = cuteCall(this, offset, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintDevice *>(cuteGiven);
    }
    return QWidget::redirected(offset);
  }

  //  QPainter *QWidget::sharedPainter() const
  QPainter *sharedPainter() const override {
    if (taken[43]) {
      int cuteHandled = 0;
      CuteQColorDialogCall43 cuteCall = reinterpret_cast<CuteQColorDialogCall43>(taken[43]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPainter *>(cuteGiven);
    }
    return QWidget::sharedPainter();
  }

  //  void QWidget::inputMethodEvent(QInputMethodEvent *a0)
  void inputMethodEvent(QInputMethodEvent *a0) override {
    if (taken[44]) {
      int cuteHandled = 0;
      CuteQColorDialogCall44 cuteCall = reinterpret_cast<CuteQColorDialogCall44>(taken[44]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::inputMethodEvent(a0);
  }

  //  QVariant QWidget::inputMethodQuery(Qt::InputMethodQuery a0) const
  QVariant inputMethodQuery(Qt::InputMethodQuery a0) const override {
    if (taken[45]) {
      int cuteHandled = 0;
      CuteQColorDialogCall45 cuteCall = reinterpret_cast<CuteQColorDialogCall45>(taken[45]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::inputMethodQuery(a0);
  }

  //  bool QWidget::focusNextPrevChild(bool next)
  bool focusNextPrevChild(bool next) override {
    if (taken[46]) {
      int cuteHandled = 0;
      CuteQColorDialogCall46 cuteCall = reinterpret_cast<CuteQColorDialogCall46>(taken[46]);
      bool cuteGiven = cuteCall(this, next, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::focusNextPrevChild(next);
  }

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[47]) {
      int cuteHandled = 0;
      CuteQColorDialogCall47 cuteCall = reinterpret_cast<CuteQColorDialogCall47>(taken[47]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[48]) {
      int cuteHandled = 0;
      CuteQColorDialogCall48 cuteCall = reinterpret_cast<CuteQColorDialogCall48>(taken[48]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[49]) {
      int cuteHandled = 0;
      CuteQColorDialogCall49 cuteCall = reinterpret_cast<CuteQColorDialogCall49>(taken[49]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[50]) {
      int cuteHandled = 0;
      CuteQColorDialogCall50 cuteCall = reinterpret_cast<CuteQColorDialogCall50>(taken[50]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[51]) {
      int cuteHandled = 0;
      CuteQColorDialogCall51 cuteCall = reinterpret_cast<CuteQColorDialogCall51>(taken[51]);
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
    return cuteClassMeta ? cuteClassMeta : QColorDialog::metaObject();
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
    return QColorDialog::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QColorDialog::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK12QColorDialog10metaObjectEv(
    const QColorDialog *self) {
  return self->metaObject();
}

//  void *QColorDialog::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN12QColorDialog11qt_metacastEPKc(
    QColorDialog *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QColorDialog::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN12QColorDialog11qt_metacallEN11QMetaObject4CallEiPPv(
    QColorDialog *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QColorDialog::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN12QColorDialog2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QColorDialog::tr(s, c, n));
}

//  QColorDialogPrivate *QColorDialog::d_func()
extern "C" Q_DECL_EXPORT
QColorDialogPrivate *ritual_ZN12QColorDialog6d_funcEv(QColorDialog *self) {
  return self->d_func();
}

//  const QColorDialogPrivate *QColorDialog::d_func() const
extern "C" Q_DECL_EXPORT
const QColorDialogPrivate *ritual_ZNK12QColorDialog6d_funcEv(
    const QColorDialog *self) {
  return self->d_func();
}

//  QColorDialog::QColorDialog(QWidget *parent)
extern "C" Q_DECL_EXPORT
QColorDialog *ritual_ZN12QColorDialogC1EP7QWidget(QWidget *parent) {
  return new CuteQColorDialog(parent);
}

//  QColorDialog::QColorDialog(const QColor &initial, QWidget *parent)
extern "C" Q_DECL_EXPORT
QColorDialog *ritual_ZN12QColorDialogC1ERK6QColorP7QWidget(
    const QColor *initial,
    QWidget *parent) {
  return new CuteQColorDialog(*initial, parent);
}

//  QColorDialog::~QColorDialog()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QColorDialogD1Ev(QColorDialog *self) {
  delete self;
}

//  void QColorDialog::setCurrentColor(const QColor &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QColorDialog15setCurrentColorERK6QColor(
    QColorDialog *self,
    const QColor *color) {
  self->setCurrentColor(*color);
}

//  QColor QColorDialog::currentColor() const
extern "C" Q_DECL_EXPORT
QColor *ritual_ZNK12QColorDialog12currentColorEv(const QColorDialog *self) {
  return new QColor(self->currentColor());
}

//  QColor QColorDialog::selectedColor() const
extern "C" Q_DECL_EXPORT
QColor *ritual_ZNK12QColorDialog13selectedColorEv(const QColorDialog *self) {
  return new QColor(self->selectedColor());
}

//  void QColorDialog::setOption(ColorDialogOption option, bool on)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QColorDialog9setOptionENS_17ColorDialogOptionEb(
    QColorDialog *self,
    QColorDialog::ColorDialogOption option,
    bool on) {
  self->setOption(option, on);
}

//  bool QColorDialog::testOption(ColorDialogOption option) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QColorDialog10testOptionENS_17ColorDialogOptionE(
    const QColorDialog *self,
    QColorDialog::ColorDialogOption option) {
  return self->testOption(option);
}

//  void QColorDialog::setOptions(ColorDialogOptions options)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QColorDialog10setOptionsE6QFlagsINS_17ColorDialogOptionEE(
    QColorDialog *self,
    int options) {
  self->setOptions(
      QFlags<QColorDialog::ColorDialogOption>::fromInt(options));
}

//  ColorDialogOptions QColorDialog::options() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QColorDialog7optionsEv(const QColorDialog *self) {
  return static_cast<int>(self->options().toInt());
}

//  void QColorDialog::open(QObject *receiver, const char *member)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QColorDialog4openEP7QObjectPKc(
    QColorDialog *self,
    QObject *receiver,
    const char *member) {
  self->open(receiver, member);
}

//  void QColorDialog::setVisible(bool visible)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QColorDialog10setVisibleEb(
    QColorDialog *self,
    bool visible) {
  self->setVisible(visible);
}

//  QColor QColorDialog::getColor(const QColor &initial, QWidget *parent,
//      const QString &title, ColorDialogOptions options)
extern "C" Q_DECL_EXPORT
QColor *ritual_ZN12QColorDialog8getColorERK6QColorP7QWidgetRK7QString6QFlagsINS_17ColorDialogOptionEE(
    const QColor *initial,
    QWidget *parent,
    const QString *title,
    int options) {
  return new QColor(
      QColorDialog::getColor(
          *initial,
          parent,
          *title,
          QFlags<QColorDialog::ColorDialogOption>::fromInt(options)));
}

//  int QColorDialog::customCount()
extern "C" Q_DECL_EXPORT
int ritual_ZN12QColorDialog11customCountEv() {
  return QColorDialog::customCount();
}

//  QColor QColorDialog::customColor(int index)
extern "C" Q_DECL_EXPORT
QColor *ritual_ZN12QColorDialog11customColorEi(int index) {
  return new QColor(QColorDialog::customColor(index));
}

//  void QColorDialog::setCustomColor(int index, QColor color)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QColorDialog14setCustomColorEi6QColor(
    int index,
    const QColor *color) {
  QColorDialog::setCustomColor(index, *color);
}

//  QColor QColorDialog::standardColor(int index)
extern "C" Q_DECL_EXPORT
QColor *ritual_ZN12QColorDialog13standardColorEi(int index) {
  return new QColor(QColorDialog::standardColor(index));
}

//  void QColorDialog::setStandardColor(int index, QColor color)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QColorDialog16setStandardColorEi6QColor(
    int index,
    const QColor *color) {
  QColorDialog::setStandardColor(index, *color);
}

//  void QColorDialog::currentColorChanged(const QColor &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QColorDialog19currentColorChangedERK6QColor(
    QColorDialog *self,
    const QColor *color) {
  self->currentColorChanged(*color);
}

//  void QColorDialog::colorSelected(const QColor &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QColorDialog13colorSelectedERK6QColor(
    QColorDialog *self,
    const QColor *color) {
  self->colorSelected(*color);
}

//  void QColorDialog::changeEvent(QEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QColorDialog11changeEventEP6QEvent(
    QColorDialog *self,
    QEvent *event) {
  self->changeEvent(event);
}

//  void QColorDialog::done(int result)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QColorDialog4doneEi(QColorDialog *self, int result) {
  self->done(result);
}

//  a Python function taken by a CuteQColorDialog, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QColorDialog(
    QColorDialog *self,
    const char *key,
    void *call) {
  return static_cast<CuteQColorDialog *>(self)->take(key, call);
}

//  the method list moc wrote for QColorDialog, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QColorDialog() {
  return &QColorDialog::staticMetaObject;
}

//  void QColorDialog::setVisible(bool visible)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN12QColorDialog10setVisibleEb(
    QColorDialog *self,
    bool visible) {
  self->QColorDialog::setVisible(visible);
}

//  void QColorDialog::changeEvent(QEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN12QColorDialog11changeEventEP6QEvent(
    QColorDialog *self,
    QEvent *event) {
  static_cast<OwnQColorDialog *>(self)->OwnQColorDialog::changeEvent(event);
}

//  void QColorDialog::done(int result)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN12QColorDialog4doneEi(QColorDialog *self, int result) {
  static_cast<OwnQColorDialog *>(self)->OwnQColorDialog::done(result);
}

#endif  // QT_CONFIG(colordialog)
#endif  // QT_CONFIG(colordialog)
