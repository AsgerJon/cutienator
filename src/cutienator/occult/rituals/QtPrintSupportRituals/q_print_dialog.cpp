//  Written by dev_tooling.RitualGenerator from the records of
//  QtPrintSupport/qprintdialog.h, Qt 6.12.0. Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtGui/qtguiglobal.h>
#include <QtPrintSupport/qtprintsupportglobal.h>
#if QT_CONFIG(printdialog)
#if QT_CONFIG(printdialog)
#include <QtPrintSupport/qprintdialog.h>
#include <QtCore/qstring.h>
#include <QtCore/qsize.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QPrintDialog that Python can take functions over in. Every QPrintDialog
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(dialog)
#if QT_CONFIG(printdialog)
typedef int (*CuteQPrintDialogCall0)(const void *, int *);
#endif  // QT_CONFIG(printdialog)
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
#if QT_CONFIG(printdialog)
#if defined(Q_OS_UNIX) && !defined(Q_OS_MACOS)
typedef void (*CuteQPrintDialogCall1)(const void *, int *);
#endif  // defined(Q_OS_UNIX) && !defined(Q_OS_MACOS)
#endif  // QT_CONFIG(printdialog)
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
#if QT_CONFIG(printdialog)
typedef void (*CuteQPrintDialogCall2)(const void *, int, int *);
#endif  // QT_CONFIG(printdialog)
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(printdialog)
#if defined(Q_OS_UNIX) || defined(Q_OS_WIN)
typedef void (*CuteQPrintDialogCall3)(const void *, bool, int *);
#endif  // defined(Q_OS_UNIX) || defined(Q_OS_WIN)
#endif  // QT_CONFIG(printdialog)
#if QT_CONFIG(dialog)
typedef const QSize * (*CuteQPrintDialogCall4)(const void *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef const QSize * (*CuteQPrintDialogCall5)(const void *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef void (*CuteQPrintDialogCall6)(const void *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef void (*CuteQPrintDialogCall7)(const void *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef void (*CuteQPrintDialogCall8)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef void (*CuteQPrintDialogCall9)(const void *, QCloseEvent *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef void (*CuteQPrintDialogCall10)(const void *, QShowEvent *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef void (*CuteQPrintDialogCall11)(const void *, QResizeEvent *, int *);
#endif  // QT_CONFIG(dialog)
#if !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(dialog)
typedef void (*CuteQPrintDialogCall12)(const void *, QContextMenuEvent *, int *);
#endif  // QT_CONFIG(dialog)
#endif  // !defined(QT_NO_CONTEXTMENU)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(dialog)
typedef bool (*CuteQPrintDialogCall13)(const void *, QObject *, QEvent *, int *);
#endif  // QT_CONFIG(dialog)
#endif  // !defined(QT_NO_QOBJECT)
typedef int (*CuteQPrintDialogCall14)(const void *, int *);
typedef int (*CuteQPrintDialogCall15)(const void *, int, int *);
typedef bool (*CuteQPrintDialogCall16)(const void *, int *);
typedef void * (*CuteQPrintDialogCall17)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQPrintDialogCall18)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
typedef void (*CuteQPrintDialogCall19)(const void *, QMouseEvent *, int *);
typedef void (*CuteQPrintDialogCall20)(const void *, QMouseEvent *, int *);
typedef void (*CuteQPrintDialogCall21)(const void *, QMouseEvent *, int *);
typedef void (*CuteQPrintDialogCall22)(const void *, QMouseEvent *, int *);
#if QT_CONFIG(wheelevent)
typedef void (*CuteQPrintDialogCall23)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(wheelevent)
typedef void (*CuteQPrintDialogCall24)(const void *, QKeyEvent *, int *);
typedef void (*CuteQPrintDialogCall25)(const void *, QFocusEvent *, int *);
typedef void (*CuteQPrintDialogCall26)(const void *, QFocusEvent *, int *);
typedef void (*CuteQPrintDialogCall27)(const void *, QEnterEvent *, int *);
typedef void (*CuteQPrintDialogCall28)(const void *, QEvent *, int *);
typedef void (*CuteQPrintDialogCall29)(const void *, QPaintEvent *, int *);
typedef void (*CuteQPrintDialogCall30)(const void *, QMoveEvent *, int *);
#if QT_CONFIG(tabletevent)
typedef void (*CuteQPrintDialogCall31)(const void *, QTabletEvent *, int *);
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
typedef void (*CuteQPrintDialogCall32)(const void *, QActionEvent *, int *);
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQPrintDialogCall33)(const void *, QDragEnterEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQPrintDialogCall34)(const void *, QDragMoveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQPrintDialogCall35)(const void *, QDragLeaveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQPrintDialogCall36)(const void *, QDropEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
typedef void (*CuteQPrintDialogCall37)(const void *, QHideEvent *, int *);
typedef bool (*CuteQPrintDialogCall38)(const void *, const QByteArray *, void *, qintptr *, int *);
typedef void (*CuteQPrintDialogCall39)(const void *, QEvent *, int *);
typedef int (*CuteQPrintDialogCall40)(const void *, int, int *);
typedef void (*CuteQPrintDialogCall41)(const void *, QPainter *, int *);
typedef void * (*CuteQPrintDialogCall42)(const void *, QPoint *, int *);
typedef void * (*CuteQPrintDialogCall43)(const void *, int *);
typedef void (*CuteQPrintDialogCall44)(const void *, QInputMethodEvent *, int *);
typedef const QVariant * (*CuteQPrintDialogCall45)(const void *, int, int *);
typedef bool (*CuteQPrintDialogCall46)(const void *, bool, int *);
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPrintDialogCall47)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPrintDialogCall48)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPrintDialogCall49)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPrintDialogCall50)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPrintDialogCall51)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQPrintDialog : public QPrintDialog {
public:
  using QPrintDialog::QPrintDialog;
  void *taken[52] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(dialog)
#if QT_CONFIG(printdialog)
    if (!std::strcmp(key, "_ZN7QDialog4execEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(printdialog)
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
#if QT_CONFIG(printdialog)
#if defined(Q_OS_UNIX) && !defined(Q_OS_MACOS)
    if (!std::strcmp(key, "_ZN7QDialog6acceptEv")) {
      taken[1] = call;
      return true;
    }
#endif  // defined(Q_OS_UNIX) && !defined(Q_OS_MACOS)
#endif  // QT_CONFIG(printdialog)
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
#if QT_CONFIG(printdialog)
    if (!std::strcmp(key, "_ZN7QDialog4doneEi")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(printdialog)
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(printdialog)
#if defined(Q_OS_UNIX) || defined(Q_OS_WIN)
    if (!std::strcmp(key, "_ZN7QWidget10setVisibleEb")) {
      taken[3] = call;
      return true;
    }
#endif  // defined(Q_OS_UNIX) || defined(Q_OS_WIN)
#endif  // QT_CONFIG(printdialog)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZNK7QWidget8sizeHintEv")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZNK7QWidget15minimumSizeHintEv")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZN7QDialog4openEv")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZN7QDialog6rejectEv")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZN7QWidget13keyPressEventEP9QKeyEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZN7QWidget10closeEventEP11QCloseEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZN7QWidget9showEventEP10QShowEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZN7QWidget11resizeEventEP12QResizeEvent")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
#if !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZN7QWidget16contextMenuEventEP17QContextMenuEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
#endif  // !defined(QT_NO_CONTEXTMENU)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
#endif  // !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZNK12QPaintDevice7devTypeEv")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget14heightForWidthEi")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget17hasHeightForWidthEv")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11paintEngineEv")) {
      taken[17] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[18] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QWidget15mousePressEventEP11QMouseEvent")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget17mouseReleaseEventEP11QMouseEvent")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget21mouseDoubleClickEventEP11QMouseEvent")) {
      taken[21] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget14mouseMoveEventEP11QMouseEvent")) {
      taken[22] = call;
      return true;
    }
#if QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWidget10wheelEventEP11QWheelEvent")) {
      taken[23] = call;
      return true;
    }
#endif  // QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWidget15keyReleaseEventEP9QKeyEvent")) {
      taken[24] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget12focusInEventEP11QFocusEvent")) {
      taken[25] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget13focusOutEventEP11QFocusEvent")) {
      taken[26] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10enterEventEP11QEnterEvent")) {
      taken[27] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10leaveEventEP6QEvent")) {
      taken[28] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10paintEventEP11QPaintEvent")) {
      taken[29] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget9moveEventEP10QMoveEvent")) {
      taken[30] = call;
      return true;
    }
#if QT_CONFIG(tabletevent)
    if (!std::strcmp(key, "_ZN7QWidget11tabletEventEP12QTabletEvent")) {
      taken[31] = call;
      return true;
    }
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
    if (!std::strcmp(key, "_ZN7QWidget11actionEventEP12QActionEvent")) {
      taken[32] = call;
      return true;
    }
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget14dragEnterEventEP15QDragEnterEvent")) {
      taken[33] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget13dragMoveEventEP14QDragMoveEvent")) {
      taken[34] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget14dragLeaveEventEP15QDragLeaveEvent")) {
      taken[35] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget9dropEventEP10QDropEvent")) {
      taken[36] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget9hideEventEP10QHideEvent")) {
      taken[37] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget11nativeEventERK10QByteArrayPvPx")) {
      taken[38] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget11changeEventEP6QEvent")) {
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

#if QT_CONFIG(dialog)
#if QT_CONFIG(printdialog)
  //  int QPrintDialog::exec()
  int exec() override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQPrintDialogCall0 cuteCall = reinterpret_cast<CuteQPrintDialogCall0>(taken[0]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QPrintDialog::exec();
  }
#endif  // QT_CONFIG(printdialog)
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
#if QT_CONFIG(printdialog)
#if defined(Q_OS_UNIX) && !defined(Q_OS_MACOS)
  //  void QPrintDialog::accept()
  void accept() override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQPrintDialogCall1 cuteCall = reinterpret_cast<CuteQPrintDialogCall1>(taken[1]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QPrintDialog::accept();
  }
#endif  // defined(Q_OS_UNIX) && !defined(Q_OS_MACOS)
#endif  // QT_CONFIG(printdialog)
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
#if QT_CONFIG(printdialog)
  //  void QPrintDialog::done(int result)
  void done(int result) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQPrintDialogCall2 cuteCall = reinterpret_cast<CuteQPrintDialogCall2>(taken[2]);
      cuteCall(this, result, &cuteHandled);
      if (cuteHandled) return;
    }
    QPrintDialog::done(result);
  }
#endif  // QT_CONFIG(printdialog)
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(printdialog)
#if defined(Q_OS_UNIX) || defined(Q_OS_WIN)
  //  void QPrintDialog::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQPrintDialogCall3 cuteCall = reinterpret_cast<CuteQPrintDialogCall3>(taken[3]);
      cuteCall(this, visible, &cuteHandled);
      if (cuteHandled) return;
    }
    QPrintDialog::setVisible(visible);
  }
#endif  // defined(Q_OS_UNIX) || defined(Q_OS_WIN)
#endif  // QT_CONFIG(printdialog)

#if QT_CONFIG(dialog)
  //  QSize QDialog::sizeHint() const
  QSize sizeHint() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQPrintDialogCall4 cuteCall = reinterpret_cast<CuteQPrintDialogCall4>(taken[4]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QDialog::sizeHint();
  }
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
  //  QSize QDialog::minimumSizeHint() const
  QSize minimumSizeHint() const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQPrintDialogCall5 cuteCall = reinterpret_cast<CuteQPrintDialogCall5>(taken[5]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QDialog::minimumSizeHint();
  }
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
  //  void QDialog::open()
  void open() override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQPrintDialogCall6 cuteCall = reinterpret_cast<CuteQPrintDialogCall6>(taken[6]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QDialog::open();
  }
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
  //  void QDialog::reject()
  void reject() override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQPrintDialogCall7 cuteCall = reinterpret_cast<CuteQPrintDialogCall7>(taken[7]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QDialog::reject();
  }
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
  //  void QDialog::keyPressEvent(QKeyEvent *a0)
  void keyPressEvent(QKeyEvent *a0) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQPrintDialogCall8 cuteCall = reinterpret_cast<CuteQPrintDialogCall8>(taken[8]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QDialog::keyPressEvent(a0);
  }
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
  //  void QDialog::closeEvent(QCloseEvent *a0)
  void closeEvent(QCloseEvent *a0) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQPrintDialogCall9 cuteCall = reinterpret_cast<CuteQPrintDialogCall9>(taken[9]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QDialog::closeEvent(a0);
  }
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
  //  void QDialog::showEvent(QShowEvent *a0)
  void showEvent(QShowEvent *a0) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQPrintDialogCall10 cuteCall = reinterpret_cast<CuteQPrintDialogCall10>(taken[10]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QDialog::showEvent(a0);
  }
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
  //  void QDialog::resizeEvent(QResizeEvent *a0)
  void resizeEvent(QResizeEvent *a0) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQPrintDialogCall11 cuteCall = reinterpret_cast<CuteQPrintDialogCall11>(taken[11]);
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
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQPrintDialogCall12 cuteCall = reinterpret_cast<CuteQPrintDialogCall12>(taken[12]);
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
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQPrintDialogCall13 cuteCall = reinterpret_cast<CuteQPrintDialogCall13>(taken[13]);
      bool cuteGiven = cuteCall(this, a0, a1, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QDialog::eventFilter(a0, a1);
  }
#endif  // QT_CONFIG(dialog)
#endif  // !defined(QT_NO_QOBJECT)

  //  int QWidget::devType() const
  int devType() const override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQPrintDialogCall14 cuteCall = reinterpret_cast<CuteQPrintDialogCall14>(taken[14]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::devType();
  }

  //  int QWidget::heightForWidth(int a0) const
  int heightForWidth(int a0) const override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQPrintDialogCall15 cuteCall = reinterpret_cast<CuteQPrintDialogCall15>(taken[15]);
      int cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::heightForWidth(a0);
  }

  //  bool QWidget::hasHeightForWidth() const
  bool hasHeightForWidth() const override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQPrintDialogCall16 cuteCall = reinterpret_cast<CuteQPrintDialogCall16>(taken[16]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::hasHeightForWidth();
  }

  //  QPaintEngine *QWidget::paintEngine() const
  QPaintEngine *paintEngine() const override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQPrintDialogCall17 cuteCall = reinterpret_cast<CuteQPrintDialogCall17>(taken[17]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintEngine *>(cuteGiven);
    }
    return QWidget::paintEngine();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QWidget::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQPrintDialogCall18 cuteCall = reinterpret_cast<CuteQPrintDialogCall18>(taken[18]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  void QWidget::mousePressEvent(QMouseEvent *event)
  void mousePressEvent(QMouseEvent *event) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQPrintDialogCall19 cuteCall = reinterpret_cast<CuteQPrintDialogCall19>(taken[19]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mousePressEvent(event);
  }

  //  void QWidget::mouseReleaseEvent(QMouseEvent *event)
  void mouseReleaseEvent(QMouseEvent *event) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQPrintDialogCall20 cuteCall = reinterpret_cast<CuteQPrintDialogCall20>(taken[20]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseReleaseEvent(event);
  }

  //  void QWidget::mouseDoubleClickEvent(QMouseEvent *event)
  void mouseDoubleClickEvent(QMouseEvent *event) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQPrintDialogCall21 cuteCall = reinterpret_cast<CuteQPrintDialogCall21>(taken[21]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseDoubleClickEvent(event);
  }

  //  void QWidget::mouseMoveEvent(QMouseEvent *event)
  void mouseMoveEvent(QMouseEvent *event) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQPrintDialogCall22 cuteCall = reinterpret_cast<CuteQPrintDialogCall22>(taken[22]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseMoveEvent(event);
  }

#if QT_CONFIG(wheelevent)
  //  void QWidget::wheelEvent(QWheelEvent *event)
  void wheelEvent(QWheelEvent *event) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQPrintDialogCall23 cuteCall = reinterpret_cast<CuteQPrintDialogCall23>(taken[23]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::wheelEvent(event);
  }
#endif  // QT_CONFIG(wheelevent)

  //  void QWidget::keyReleaseEvent(QKeyEvent *event)
  void keyReleaseEvent(QKeyEvent *event) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQPrintDialogCall24 cuteCall = reinterpret_cast<CuteQPrintDialogCall24>(taken[24]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::keyReleaseEvent(event);
  }

  //  void QWidget::focusInEvent(QFocusEvent *event)
  void focusInEvent(QFocusEvent *event) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQPrintDialogCall25 cuteCall = reinterpret_cast<CuteQPrintDialogCall25>(taken[25]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusInEvent(event);
  }

  //  void QWidget::focusOutEvent(QFocusEvent *event)
  void focusOutEvent(QFocusEvent *event) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQPrintDialogCall26 cuteCall = reinterpret_cast<CuteQPrintDialogCall26>(taken[26]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusOutEvent(event);
  }

  //  void QWidget::enterEvent(QEnterEvent *event)
  void enterEvent(QEnterEvent *event) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQPrintDialogCall27 cuteCall = reinterpret_cast<CuteQPrintDialogCall27>(taken[27]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::enterEvent(event);
  }

  //  void QWidget::leaveEvent(QEvent *event)
  void leaveEvent(QEvent *event) override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQPrintDialogCall28 cuteCall = reinterpret_cast<CuteQPrintDialogCall28>(taken[28]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::leaveEvent(event);
  }

  //  void QWidget::paintEvent(QPaintEvent *event)
  void paintEvent(QPaintEvent *event) override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQPrintDialogCall29 cuteCall = reinterpret_cast<CuteQPrintDialogCall29>(taken[29]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::paintEvent(event);
  }

  //  void QWidget::moveEvent(QMoveEvent *event)
  void moveEvent(QMoveEvent *event) override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQPrintDialogCall30 cuteCall = reinterpret_cast<CuteQPrintDialogCall30>(taken[30]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::moveEvent(event);
  }

#if QT_CONFIG(tabletevent)
  //  void QWidget::tabletEvent(QTabletEvent *event)
  void tabletEvent(QTabletEvent *event) override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQPrintDialogCall31 cuteCall = reinterpret_cast<CuteQPrintDialogCall31>(taken[31]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::tabletEvent(event);
  }
#endif  // QT_CONFIG(tabletevent)

#if !defined(QT_NO_ACTION)
  //  void QWidget::actionEvent(QActionEvent *event)
  void actionEvent(QActionEvent *event) override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQPrintDialogCall32 cuteCall = reinterpret_cast<CuteQPrintDialogCall32>(taken[32]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::actionEvent(event);
  }
#endif  // !defined(QT_NO_ACTION)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragEnterEvent(QDragEnterEvent *event)
  void dragEnterEvent(QDragEnterEvent *event) override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQPrintDialogCall33 cuteCall = reinterpret_cast<CuteQPrintDialogCall33>(taken[33]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragEnterEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragMoveEvent(QDragMoveEvent *event)
  void dragMoveEvent(QDragMoveEvent *event) override {
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQPrintDialogCall34 cuteCall = reinterpret_cast<CuteQPrintDialogCall34>(taken[34]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragMoveEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragLeaveEvent(QDragLeaveEvent *event)
  void dragLeaveEvent(QDragLeaveEvent *event) override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQPrintDialogCall35 cuteCall = reinterpret_cast<CuteQPrintDialogCall35>(taken[35]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragLeaveEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dropEvent(QDropEvent *event)
  void dropEvent(QDropEvent *event) override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQPrintDialogCall36 cuteCall = reinterpret_cast<CuteQPrintDialogCall36>(taken[36]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dropEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

  //  void QWidget::hideEvent(QHideEvent *event)
  void hideEvent(QHideEvent *event) override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQPrintDialogCall37 cuteCall = reinterpret_cast<CuteQPrintDialogCall37>(taken[37]);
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
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQPrintDialogCall38 cuteCall = reinterpret_cast<CuteQPrintDialogCall38>(taken[38]);
      bool cuteGiven = cuteCall(this, &eventType, message, result, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::nativeEvent(eventType, message, result);
  }

  //  void QWidget::changeEvent(QEvent *a0)
  void changeEvent(QEvent *a0) override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQPrintDialogCall39 cuteCall = reinterpret_cast<CuteQPrintDialogCall39>(taken[39]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::changeEvent(a0);
  }

  //  int QWidget::metric(PaintDeviceMetric a0) const
  int metric(QPaintDevice::PaintDeviceMetric a0) const override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQPrintDialogCall40 cuteCall = reinterpret_cast<CuteQPrintDialogCall40>(taken[40]);
      int cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::metric(a0);
  }

  //  void QWidget::initPainter(QPainter *painter) const
  void initPainter(QPainter *painter) const override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQPrintDialogCall41 cuteCall = reinterpret_cast<CuteQPrintDialogCall41>(taken[41]);
      cuteCall(this, painter, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::initPainter(painter);
  }

  //  QPaintDevice *QWidget::redirected(QPoint *offset) const
  QPaintDevice *redirected(QPoint *offset) const override {
    if (taken[42]) {
      int cuteHandled = 0;
      CuteQPrintDialogCall42 cuteCall = reinterpret_cast<CuteQPrintDialogCall42>(taken[42]);
      void * cuteGiven = cuteCall(this, offset, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintDevice *>(cuteGiven);
    }
    return QWidget::redirected(offset);
  }

  //  QPainter *QWidget::sharedPainter() const
  QPainter *sharedPainter() const override {
    if (taken[43]) {
      int cuteHandled = 0;
      CuteQPrintDialogCall43 cuteCall = reinterpret_cast<CuteQPrintDialogCall43>(taken[43]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPainter *>(cuteGiven);
    }
    return QWidget::sharedPainter();
  }

  //  void QWidget::inputMethodEvent(QInputMethodEvent *a0)
  void inputMethodEvent(QInputMethodEvent *a0) override {
    if (taken[44]) {
      int cuteHandled = 0;
      CuteQPrintDialogCall44 cuteCall = reinterpret_cast<CuteQPrintDialogCall44>(taken[44]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::inputMethodEvent(a0);
  }

  //  QVariant QWidget::inputMethodQuery(Qt::InputMethodQuery a0) const
  QVariant inputMethodQuery(Qt::InputMethodQuery a0) const override {
    if (taken[45]) {
      int cuteHandled = 0;
      CuteQPrintDialogCall45 cuteCall = reinterpret_cast<CuteQPrintDialogCall45>(taken[45]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::inputMethodQuery(a0);
  }

  //  bool QWidget::focusNextPrevChild(bool next)
  bool focusNextPrevChild(bool next) override {
    if (taken[46]) {
      int cuteHandled = 0;
      CuteQPrintDialogCall46 cuteCall = reinterpret_cast<CuteQPrintDialogCall46>(taken[46]);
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
      CuteQPrintDialogCall47 cuteCall = reinterpret_cast<CuteQPrintDialogCall47>(taken[47]);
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
      CuteQPrintDialogCall48 cuteCall = reinterpret_cast<CuteQPrintDialogCall48>(taken[48]);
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
      CuteQPrintDialogCall49 cuteCall = reinterpret_cast<CuteQPrintDialogCall49>(taken[49]);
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
      CuteQPrintDialogCall50 cuteCall = reinterpret_cast<CuteQPrintDialogCall50>(taken[50]);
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
      CuteQPrintDialogCall51 cuteCall = reinterpret_cast<CuteQPrintDialogCall51>(taken[51]);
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
    return cuteClassMeta ? cuteClassMeta : QPrintDialog::metaObject();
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
    return QPrintDialog::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QPrintDialog::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK12QPrintDialog10metaObjectEv(
    const QPrintDialog *self) {
  return self->metaObject();
}

//  void *QPrintDialog::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN12QPrintDialog11qt_metacastEPKc(
    QPrintDialog *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QPrintDialog::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN12QPrintDialog11qt_metacallEN11QMetaObject4CallEiPPv(
    QPrintDialog *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QPrintDialog::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN12QPrintDialog2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QPrintDialog::tr(s, c, n));
}

//  QPrintDialogPrivate *QPrintDialog::d_func()
extern "C" Q_DECL_EXPORT
QPrintDialogPrivate *ritual_ZN12QPrintDialog6d_funcEv(QPrintDialog *self) {
  return self->d_func();
}

//  const QPrintDialogPrivate *QPrintDialog::d_func() const
extern "C" Q_DECL_EXPORT
const QPrintDialogPrivate *ritual_ZNK12QPrintDialog6d_funcEv(
    const QPrintDialog *self) {
  return self->d_func();
}

//  QPrintDialog::QPrintDialog(QPrinter *printer, QWidget *parent)
extern "C" Q_DECL_EXPORT
QPrintDialog *ritual_ZN12QPrintDialogC1EP8QPrinterP7QWidget(
    QPrinter *printer,
    QWidget *parent) {
  return new CuteQPrintDialog(printer, parent);
}

//  QPrintDialog::QPrintDialog(QWidget *parent)
extern "C" Q_DECL_EXPORT
QPrintDialog *ritual_ZN12QPrintDialogC1EP7QWidget(QWidget *parent) {
  return new CuteQPrintDialog(parent);
}

//  QPrintDialog::~QPrintDialog()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QPrintDialogD1Ev(QPrintDialog *self) {
  delete self;
}

//  int QPrintDialog::exec()
extern "C" Q_DECL_EXPORT
int ritual_ZN12QPrintDialog4execEv(QPrintDialog *self) {
  return self->exec();
}

#if defined(Q_OS_UNIX) && !defined(Q_OS_MACOS)
//  void QPrintDialog::accept()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QPrintDialog6acceptEv(QPrintDialog *self) {
  self->accept();
}
#endif  // defined(Q_OS_UNIX) && !defined(Q_OS_MACOS)

//  void QPrintDialog::done(int result)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QPrintDialog4doneEi(QPrintDialog *self, int result) {
  self->done(result);
}

//  void QPrintDialog::setOption(PrintDialogOption option, bool on)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QPrintDialog9setOptionEN20QAbstractPrintDialog17PrintDialogOptionEb(
    QPrintDialog *self,
    QAbstractPrintDialog::PrintDialogOption option,
    bool on) {
  self->setOption(option, on);
}

//  bool QPrintDialog::testOption(PrintDialogOption option) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QPrintDialog10testOptionEN20QAbstractPrintDialog17PrintDialogOptionE(
    const QPrintDialog *self,
    QAbstractPrintDialog::PrintDialogOption option) {
  return self->testOption(option);
}

//  void QPrintDialog::setOptions(PrintDialogOptions options)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QPrintDialog10setOptionsE6QFlagsIN20QAbstractPrintDialog17PrintDialogOptionEE(
    QPrintDialog *self,
    int options) {
  self->setOptions(
      QFlags<QAbstractPrintDialog::PrintDialogOption>::fromInt(options));
}

//  PrintDialogOptions QPrintDialog::options() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QPrintDialog7optionsEv(const QPrintDialog *self) {
  return static_cast<int>(self->options().toInt());
}

#if defined(Q_OS_UNIX) || defined(Q_OS_WIN)
//  void QPrintDialog::setVisible(bool visible)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QPrintDialog10setVisibleEb(
    QPrintDialog *self,
    bool visible) {
  self->setVisible(visible);
}
#endif  // defined(Q_OS_UNIX) || defined(Q_OS_WIN)

//  void QPrintDialog::open(QObject *receiver, const char *member)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QPrintDialog4openEP7QObjectPKc(
    QPrintDialog *self,
    QObject *receiver,
    const char *member) {
  self->open(receiver, member);
}

//  void QPrintDialog::accepted(QPrinter *printer)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QPrintDialog8acceptedEP8QPrinter(
    QPrintDialog *self,
    QPrinter *printer) {
  self->accepted(printer);
}

//  a Python function taken by a CuteQPrintDialog, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QPrintDialog(
    QPrintDialog *self,
    const char *key,
    void *call) {
  return static_cast<CuteQPrintDialog *>(self)->take(key, call);
}

//  the method list moc wrote for QPrintDialog, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QPrintDialog() {
  return &QPrintDialog::staticMetaObject;
}

//  int QPrintDialog::exec()
extern "C" Q_DECL_EXPORT
int ritual_own_ZN12QPrintDialog4execEv(QPrintDialog *self) {
  return self->QPrintDialog::exec();
}

#if defined(Q_OS_UNIX) && !defined(Q_OS_MACOS)
//  void QPrintDialog::accept()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN12QPrintDialog6acceptEv(QPrintDialog *self) {
  self->QPrintDialog::accept();
}
#endif  // defined(Q_OS_UNIX) && !defined(Q_OS_MACOS)

//  void QPrintDialog::done(int result)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN12QPrintDialog4doneEi(QPrintDialog *self, int result) {
  self->QPrintDialog::done(result);
}

#if defined(Q_OS_UNIX) || defined(Q_OS_WIN)
//  void QPrintDialog::setVisible(bool visible)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN12QPrintDialog10setVisibleEb(
    QPrintDialog *self,
    bool visible) {
  self->QPrintDialog::setVisible(visible);
}
#endif  // defined(Q_OS_UNIX) || defined(Q_OS_WIN)

#endif  // QT_CONFIG(printdialog)
#endif  // QT_CONFIG(printdialog)
