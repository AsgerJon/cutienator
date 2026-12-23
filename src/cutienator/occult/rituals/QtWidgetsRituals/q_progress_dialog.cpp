//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qprogressdialog.h, Qt 6.12.0. Changes made here are lost, save
//  what 'setLabel', 'setBar' and 'setCancelButton' do after Qt's own,
//  written by hand on 2026-12-23, and kept by hand; see
//  bin/dev_tooling/by_hand.txt.
#include <QtGui/qtguiglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(progressdialog)
#if QT_CONFIG(progressdialog)
#include <QtWidgets/qprogressdialog.h>
#include <QtCore/qstring.h>
#include <QtCore/qsize.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <functional>
#include <QtCore/qcoreevent.h>
#include <QtCore/qpointer.h>
#include <QtWidgets/qlabel.h>
#include <QtWidgets/qprogressbar.h>
#include <QtWidgets/qpushbutton.h>

//  By hand on 2026-12-23 (the ledger's P251): runs 'work' in the place of a
//  removal a program asked for by 'deleteLater', where Qt removes the object
//  itself as it is given another, and would remove one again that is gone.
//  'work' has it removed.
namespace {
struct CuteInPlaceOfRemoval final : QObject {
  std::function<bool()> work;

  CuteInPlaceOfRemoval(QObject *watched, std::function<bool()> given)
      : work(std::move(given)) {
    //  Qt takes a filter of the same thread alone.
    if (watched->thread() == thread())
      watched->installEventFilter(this);
    QObject::connect(watched, &QObject::destroyed, this,
                     &QObject::deleteLater, Qt::DirectConnection);
  }

  bool eventFilter(QObject *, QEvent *event) override {
    return event->type() == QEvent::DeferredDelete && work();
  }
};
}  // namespace

//  Only a class built on QProgressDialog may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQProgressDialog : QProgressDialog {
  using QProgressDialog::resizeEvent;
  using QProgressDialog::closeEvent;
  using QProgressDialog::changeEvent;
  using QProgressDialog::showEvent;
};

//  A QProgressDialog that Python can take functions over in. Every QProgressDialog
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(progressdialog)
typedef const QSize * (*CuteQProgressDialogCall0)(const void *, int *);
#endif  // QT_CONFIG(progressdialog)
#if QT_CONFIG(progressdialog)
typedef void (*CuteQProgressDialogCall1)(const void *, QResizeEvent *, int *);
#endif  // QT_CONFIG(progressdialog)
#if QT_CONFIG(progressdialog)
typedef void (*CuteQProgressDialogCall2)(const void *, QCloseEvent *, int *);
#endif  // QT_CONFIG(progressdialog)
#if QT_CONFIG(progressdialog)
typedef void (*CuteQProgressDialogCall3)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(progressdialog)
#if QT_CONFIG(progressdialog)
typedef void (*CuteQProgressDialogCall4)(const void *, QShowEvent *, int *);
#endif  // QT_CONFIG(progressdialog)
#if QT_CONFIG(dialog)
typedef void (*CuteQProgressDialogCall5)(const void *, bool, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef const QSize * (*CuteQProgressDialogCall6)(const void *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef void (*CuteQProgressDialogCall7)(const void *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef int (*CuteQProgressDialogCall8)(const void *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef void (*CuteQProgressDialogCall9)(const void *, int, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef void (*CuteQProgressDialogCall10)(const void *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef void (*CuteQProgressDialogCall11)(const void *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef void (*CuteQProgressDialogCall12)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(dialog)
#if !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(dialog)
typedef void (*CuteQProgressDialogCall13)(const void *, QContextMenuEvent *, int *);
#endif  // QT_CONFIG(dialog)
#endif  // !defined(QT_NO_CONTEXTMENU)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(dialog)
typedef bool (*CuteQProgressDialogCall14)(const void *, QObject *, QEvent *, int *);
#endif  // QT_CONFIG(dialog)
#endif  // !defined(QT_NO_QOBJECT)
typedef int (*CuteQProgressDialogCall15)(const void *, int *);
typedef int (*CuteQProgressDialogCall16)(const void *, int, int *);
typedef bool (*CuteQProgressDialogCall17)(const void *, int *);
typedef void * (*CuteQProgressDialogCall18)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQProgressDialogCall19)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
typedef void (*CuteQProgressDialogCall20)(const void *, QMouseEvent *, int *);
typedef void (*CuteQProgressDialogCall21)(const void *, QMouseEvent *, int *);
typedef void (*CuteQProgressDialogCall22)(const void *, QMouseEvent *, int *);
typedef void (*CuteQProgressDialogCall23)(const void *, QMouseEvent *, int *);
#if QT_CONFIG(wheelevent)
typedef void (*CuteQProgressDialogCall24)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(wheelevent)
typedef void (*CuteQProgressDialogCall25)(const void *, QKeyEvent *, int *);
typedef void (*CuteQProgressDialogCall26)(const void *, QFocusEvent *, int *);
typedef void (*CuteQProgressDialogCall27)(const void *, QFocusEvent *, int *);
typedef void (*CuteQProgressDialogCall28)(const void *, QEnterEvent *, int *);
typedef void (*CuteQProgressDialogCall29)(const void *, QEvent *, int *);
typedef void (*CuteQProgressDialogCall30)(const void *, QPaintEvent *, int *);
typedef void (*CuteQProgressDialogCall31)(const void *, QMoveEvent *, int *);
#if QT_CONFIG(tabletevent)
typedef void (*CuteQProgressDialogCall32)(const void *, QTabletEvent *, int *);
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
typedef void (*CuteQProgressDialogCall33)(const void *, QActionEvent *, int *);
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQProgressDialogCall34)(const void *, QDragEnterEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQProgressDialogCall35)(const void *, QDragMoveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQProgressDialogCall36)(const void *, QDragLeaveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQProgressDialogCall37)(const void *, QDropEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
typedef void (*CuteQProgressDialogCall38)(const void *, QHideEvent *, int *);
typedef bool (*CuteQProgressDialogCall39)(const void *, const QByteArray *, void *, qintptr *, int *);
typedef int (*CuteQProgressDialogCall40)(const void *, int, int *);
typedef void (*CuteQProgressDialogCall41)(const void *, QPainter *, int *);
typedef void * (*CuteQProgressDialogCall42)(const void *, QPoint *, int *);
typedef void * (*CuteQProgressDialogCall43)(const void *, int *);
typedef void (*CuteQProgressDialogCall44)(const void *, QInputMethodEvent *, int *);
typedef const QVariant * (*CuteQProgressDialogCall45)(const void *, int, int *);
typedef bool (*CuteQProgressDialogCall46)(const void *, bool, int *);
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQProgressDialogCall47)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQProgressDialogCall48)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQProgressDialogCall49)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQProgressDialogCall50)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQProgressDialogCall51)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQProgressDialog : public QProgressDialog {
public:
  using QProgressDialog::QProgressDialog;
  void *taken[52] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(progressdialog)
    if (!std::strcmp(key, "_ZNK7QWidget8sizeHintEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(progressdialog)
#if QT_CONFIG(progressdialog)
    if (!std::strcmp(key, "_ZN7QWidget11resizeEventEP12QResizeEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(progressdialog)
#if QT_CONFIG(progressdialog)
    if (!std::strcmp(key, "_ZN7QWidget10closeEventEP11QCloseEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(progressdialog)
#if QT_CONFIG(progressdialog)
    if (!std::strcmp(key, "_ZN7QWidget11changeEventEP6QEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(progressdialog)
#if QT_CONFIG(progressdialog)
    if (!std::strcmp(key, "_ZN7QWidget9showEventEP10QShowEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(progressdialog)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZN7QWidget10setVisibleEb")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZNK7QWidget15minimumSizeHintEv")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZN7QDialog4openEv")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZN7QDialog4execEv")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZN7QDialog4doneEi")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZN7QDialog6acceptEv")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZN7QDialog6rejectEv")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZN7QWidget13keyPressEventEP9QKeyEvent")) {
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

#if QT_CONFIG(progressdialog)
  //  QSize QProgressDialog::sizeHint() const
  QSize sizeHint() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQProgressDialogCall0 cuteCall = reinterpret_cast<CuteQProgressDialogCall0>(taken[0]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QProgressDialog::sizeHint();
  }
#endif  // QT_CONFIG(progressdialog)

#if QT_CONFIG(progressdialog)
  //  void QProgressDialog::resizeEvent(QResizeEvent *event)
  void resizeEvent(QResizeEvent *event) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQProgressDialogCall1 cuteCall = reinterpret_cast<CuteQProgressDialogCall1>(taken[1]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QProgressDialog::resizeEvent(event);
  }
#endif  // QT_CONFIG(progressdialog)

#if QT_CONFIG(progressdialog)
  //  void QProgressDialog::closeEvent(QCloseEvent *event)
  void closeEvent(QCloseEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQProgressDialogCall2 cuteCall = reinterpret_cast<CuteQProgressDialogCall2>(taken[2]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QProgressDialog::closeEvent(event);
  }
#endif  // QT_CONFIG(progressdialog)

#if QT_CONFIG(progressdialog)
  //  void QProgressDialog::changeEvent(QEvent *event)
  void changeEvent(QEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQProgressDialogCall3 cuteCall = reinterpret_cast<CuteQProgressDialogCall3>(taken[3]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QProgressDialog::changeEvent(event);
  }
#endif  // QT_CONFIG(progressdialog)

#if QT_CONFIG(progressdialog)
  //  void QProgressDialog::showEvent(QShowEvent *event)
  void showEvent(QShowEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQProgressDialogCall4 cuteCall = reinterpret_cast<CuteQProgressDialogCall4>(taken[4]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QProgressDialog::showEvent(event);
  }
#endif  // QT_CONFIG(progressdialog)

#if QT_CONFIG(dialog)
  //  void QDialog::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQProgressDialogCall5 cuteCall = reinterpret_cast<CuteQProgressDialogCall5>(taken[5]);
      cuteCall(this, visible, &cuteHandled);
      if (cuteHandled) return;
    }
    QDialog::setVisible(visible);
  }
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
  //  QSize QDialog::minimumSizeHint() const
  QSize minimumSizeHint() const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQProgressDialogCall6 cuteCall = reinterpret_cast<CuteQProgressDialogCall6>(taken[6]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QDialog::minimumSizeHint();
  }
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
  //  void QDialog::open()
  void open() override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQProgressDialogCall7 cuteCall = reinterpret_cast<CuteQProgressDialogCall7>(taken[7]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QDialog::open();
  }
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
  //  int QDialog::exec()
  int exec() override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQProgressDialogCall8 cuteCall = reinterpret_cast<CuteQProgressDialogCall8>(taken[8]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QDialog::exec();
  }
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
  //  void QDialog::done(int a0)
  void done(int a0) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQProgressDialogCall9 cuteCall = reinterpret_cast<CuteQProgressDialogCall9>(taken[9]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QDialog::done(a0);
  }
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
  //  void QDialog::accept()
  void accept() override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQProgressDialogCall10 cuteCall = reinterpret_cast<CuteQProgressDialogCall10>(taken[10]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QDialog::accept();
  }
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
  //  void QDialog::reject()
  void reject() override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQProgressDialogCall11 cuteCall = reinterpret_cast<CuteQProgressDialogCall11>(taken[11]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QDialog::reject();
  }
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
  //  void QDialog::keyPressEvent(QKeyEvent *a0)
  void keyPressEvent(QKeyEvent *a0) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQProgressDialogCall12 cuteCall = reinterpret_cast<CuteQProgressDialogCall12>(taken[12]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QDialog::keyPressEvent(a0);
  }
#endif  // QT_CONFIG(dialog)

#if !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(dialog)
  //  void QDialog::contextMenuEvent(QContextMenuEvent *a0)
  void contextMenuEvent(QContextMenuEvent *a0) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQProgressDialogCall13 cuteCall = reinterpret_cast<CuteQProgressDialogCall13>(taken[13]);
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
      CuteQProgressDialogCall14 cuteCall = reinterpret_cast<CuteQProgressDialogCall14>(taken[14]);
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
      CuteQProgressDialogCall15 cuteCall = reinterpret_cast<CuteQProgressDialogCall15>(taken[15]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::devType();
  }

  //  int QWidget::heightForWidth(int a0) const
  int heightForWidth(int a0) const override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQProgressDialogCall16 cuteCall = reinterpret_cast<CuteQProgressDialogCall16>(taken[16]);
      int cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::heightForWidth(a0);
  }

  //  bool QWidget::hasHeightForWidth() const
  bool hasHeightForWidth() const override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQProgressDialogCall17 cuteCall = reinterpret_cast<CuteQProgressDialogCall17>(taken[17]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::hasHeightForWidth();
  }

  //  QPaintEngine *QWidget::paintEngine() const
  QPaintEngine *paintEngine() const override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQProgressDialogCall18 cuteCall = reinterpret_cast<CuteQProgressDialogCall18>(taken[18]);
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
      CuteQProgressDialogCall19 cuteCall = reinterpret_cast<CuteQProgressDialogCall19>(taken[19]);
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
      CuteQProgressDialogCall20 cuteCall = reinterpret_cast<CuteQProgressDialogCall20>(taken[20]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mousePressEvent(event);
  }

  //  void QWidget::mouseReleaseEvent(QMouseEvent *event)
  void mouseReleaseEvent(QMouseEvent *event) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQProgressDialogCall21 cuteCall = reinterpret_cast<CuteQProgressDialogCall21>(taken[21]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseReleaseEvent(event);
  }

  //  void QWidget::mouseDoubleClickEvent(QMouseEvent *event)
  void mouseDoubleClickEvent(QMouseEvent *event) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQProgressDialogCall22 cuteCall = reinterpret_cast<CuteQProgressDialogCall22>(taken[22]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseDoubleClickEvent(event);
  }

  //  void QWidget::mouseMoveEvent(QMouseEvent *event)
  void mouseMoveEvent(QMouseEvent *event) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQProgressDialogCall23 cuteCall = reinterpret_cast<CuteQProgressDialogCall23>(taken[23]);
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
      CuteQProgressDialogCall24 cuteCall = reinterpret_cast<CuteQProgressDialogCall24>(taken[24]);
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
      CuteQProgressDialogCall25 cuteCall = reinterpret_cast<CuteQProgressDialogCall25>(taken[25]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::keyReleaseEvent(event);
  }

  //  void QWidget::focusInEvent(QFocusEvent *event)
  void focusInEvent(QFocusEvent *event) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQProgressDialogCall26 cuteCall = reinterpret_cast<CuteQProgressDialogCall26>(taken[26]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusInEvent(event);
  }

  //  void QWidget::focusOutEvent(QFocusEvent *event)
  void focusOutEvent(QFocusEvent *event) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQProgressDialogCall27 cuteCall = reinterpret_cast<CuteQProgressDialogCall27>(taken[27]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusOutEvent(event);
  }

  //  void QWidget::enterEvent(QEnterEvent *event)
  void enterEvent(QEnterEvent *event) override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQProgressDialogCall28 cuteCall = reinterpret_cast<CuteQProgressDialogCall28>(taken[28]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::enterEvent(event);
  }

  //  void QWidget::leaveEvent(QEvent *event)
  void leaveEvent(QEvent *event) override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQProgressDialogCall29 cuteCall = reinterpret_cast<CuteQProgressDialogCall29>(taken[29]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::leaveEvent(event);
  }

  //  void QWidget::paintEvent(QPaintEvent *event)
  void paintEvent(QPaintEvent *event) override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQProgressDialogCall30 cuteCall = reinterpret_cast<CuteQProgressDialogCall30>(taken[30]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::paintEvent(event);
  }

  //  void QWidget::moveEvent(QMoveEvent *event)
  void moveEvent(QMoveEvent *event) override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQProgressDialogCall31 cuteCall = reinterpret_cast<CuteQProgressDialogCall31>(taken[31]);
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
      CuteQProgressDialogCall32 cuteCall = reinterpret_cast<CuteQProgressDialogCall32>(taken[32]);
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
      CuteQProgressDialogCall33 cuteCall = reinterpret_cast<CuteQProgressDialogCall33>(taken[33]);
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
      CuteQProgressDialogCall34 cuteCall = reinterpret_cast<CuteQProgressDialogCall34>(taken[34]);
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
      CuteQProgressDialogCall35 cuteCall = reinterpret_cast<CuteQProgressDialogCall35>(taken[35]);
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
      CuteQProgressDialogCall36 cuteCall = reinterpret_cast<CuteQProgressDialogCall36>(taken[36]);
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
      CuteQProgressDialogCall37 cuteCall = reinterpret_cast<CuteQProgressDialogCall37>(taken[37]);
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
      CuteQProgressDialogCall38 cuteCall = reinterpret_cast<CuteQProgressDialogCall38>(taken[38]);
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
      CuteQProgressDialogCall39 cuteCall = reinterpret_cast<CuteQProgressDialogCall39>(taken[39]);
      bool cuteGiven = cuteCall(this, &eventType, message, result, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::nativeEvent(eventType, message, result);
  }

  //  int QWidget::metric(PaintDeviceMetric a0) const
  int metric(QPaintDevice::PaintDeviceMetric a0) const override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQProgressDialogCall40 cuteCall = reinterpret_cast<CuteQProgressDialogCall40>(taken[40]);
      int cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::metric(a0);
  }

  //  void QWidget::initPainter(QPainter *painter) const
  void initPainter(QPainter *painter) const override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQProgressDialogCall41 cuteCall = reinterpret_cast<CuteQProgressDialogCall41>(taken[41]);
      cuteCall(this, painter, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::initPainter(painter);
  }

  //  QPaintDevice *QWidget::redirected(QPoint *offset) const
  QPaintDevice *redirected(QPoint *offset) const override {
    if (taken[42]) {
      int cuteHandled = 0;
      CuteQProgressDialogCall42 cuteCall = reinterpret_cast<CuteQProgressDialogCall42>(taken[42]);
      void * cuteGiven = cuteCall(this, offset, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintDevice *>(cuteGiven);
    }
    return QWidget::redirected(offset);
  }

  //  QPainter *QWidget::sharedPainter() const
  QPainter *sharedPainter() const override {
    if (taken[43]) {
      int cuteHandled = 0;
      CuteQProgressDialogCall43 cuteCall = reinterpret_cast<CuteQProgressDialogCall43>(taken[43]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPainter *>(cuteGiven);
    }
    return QWidget::sharedPainter();
  }

  //  void QWidget::inputMethodEvent(QInputMethodEvent *a0)
  void inputMethodEvent(QInputMethodEvent *a0) override {
    if (taken[44]) {
      int cuteHandled = 0;
      CuteQProgressDialogCall44 cuteCall = reinterpret_cast<CuteQProgressDialogCall44>(taken[44]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::inputMethodEvent(a0);
  }

  //  QVariant QWidget::inputMethodQuery(Qt::InputMethodQuery a0) const
  QVariant inputMethodQuery(Qt::InputMethodQuery a0) const override {
    if (taken[45]) {
      int cuteHandled = 0;
      CuteQProgressDialogCall45 cuteCall = reinterpret_cast<CuteQProgressDialogCall45>(taken[45]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::inputMethodQuery(a0);
  }

  //  bool QWidget::focusNextPrevChild(bool next)
  bool focusNextPrevChild(bool next) override {
    if (taken[46]) {
      int cuteHandled = 0;
      CuteQProgressDialogCall46 cuteCall = reinterpret_cast<CuteQProgressDialogCall46>(taken[46]);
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
      CuteQProgressDialogCall47 cuteCall = reinterpret_cast<CuteQProgressDialogCall47>(taken[47]);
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
      CuteQProgressDialogCall48 cuteCall = reinterpret_cast<CuteQProgressDialogCall48>(taken[48]);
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
      CuteQProgressDialogCall49 cuteCall = reinterpret_cast<CuteQProgressDialogCall49>(taken[49]);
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
      CuteQProgressDialogCall50 cuteCall = reinterpret_cast<CuteQProgressDialogCall50>(taken[50]);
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
      CuteQProgressDialogCall51 cuteCall = reinterpret_cast<CuteQProgressDialogCall51>(taken[51]);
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
    return cuteClassMeta ? cuteClassMeta : QProgressDialog::metaObject();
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
    return QProgressDialog::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QProgressDialog::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK15QProgressDialog10metaObjectEv(
    const QProgressDialog *self) {
  return self->metaObject();
}

//  void *QProgressDialog::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN15QProgressDialog11qt_metacastEPKc(
    QProgressDialog *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QProgressDialog::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN15QProgressDialog11qt_metacallEN11QMetaObject4CallEiPPv(
    QProgressDialog *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QProgressDialog::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN15QProgressDialog2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QProgressDialog::tr(s, c, n));
}

//  QProgressDialog::QProgressDialog(QWidget *parent, Qt::WindowFlags flags)
extern "C" Q_DECL_EXPORT
QProgressDialog *ritual_ZN15QProgressDialogC1EP7QWidget6QFlagsIN2Qt10WindowTypeEE(
    QWidget *parent,
    int flags) {
  return new CuteQProgressDialog(
      parent,
      QFlags<Qt::WindowType>::fromInt(flags));
}

//  QProgressDialog::QProgressDialog(const QString &labelText, const QString
//      &cancelButtonText, int minimum, int maximum, QWidget *parent,
//      Qt::WindowFlags flags)
extern "C" Q_DECL_EXPORT
QProgressDialog *ritual_ZN15QProgressDialogC1ERK7QStringS2_iiP7QWidget6QFlagsIN2Qt10WindowTypeEE(
    const QString *labelText,
    const QString *cancelButtonText,
    int minimum,
    int maximum,
    QWidget *parent,
    int flags) {
  return new CuteQProgressDialog(
      *labelText,
      *cancelButtonText,
      minimum,
      maximum,
      parent,
      QFlags<Qt::WindowType>::fromInt(flags));
}

//  QProgressDialog::~QProgressDialog()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QProgressDialogD1Ev(QProgressDialog *self) {
  delete self;
}

//  void QProgressDialog::setLabel(QLabel *label)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QProgressDialog8setLabelEP6QLabel(
    QProgressDialog *self,
    QLabel *label) {
  self->setLabel(label);
  if (label)
    new CuteInPlaceOfRemoval(label, [dialog = QPointer(self)] {
      if (dialog)
        dialog->setLabel(nullptr);
      return !dialog.isNull();
    });
}

//  void QProgressDialog::setCancelButton(QPushButton *button)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QProgressDialog15setCancelButtonEP11QPushButton(
    QProgressDialog *self,
    QPushButton *button) {
  self->setCancelButton(button);
  if (button)
    new CuteInPlaceOfRemoval(button, [dialog = QPointer(self)] {
      if (dialog)
        dialog->setCancelButton(nullptr);
      return !dialog.isNull();
    });
}

//  void QProgressDialog::setBar(QProgressBar *bar)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QProgressDialog6setBarEP12QProgressBar(
    QProgressDialog *self,
    QProgressBar *bar) {
  self->setBar(bar);
  if (bar)
    new CuteInPlaceOfRemoval(bar, [dialog = QPointer(self), bar] {
      if (!dialog)
        return false;
      //  A QProgressDialog always has one, and asks it for its numbers.
      auto *const other = new QProgressBar(dialog);
      other->setRange(bar->minimum(), bar->maximum());
      other->setValue(bar->value());
      dialog->setBar(other);
      return true;
    });
}

//  bool QProgressDialog::wasCanceled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QProgressDialog11wasCanceledEv(
    const QProgressDialog *self) {
  return self->wasCanceled();
}

//  int QProgressDialog::minimum() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QProgressDialog7minimumEv(const QProgressDialog *self) {
  return self->minimum();
}

//  int QProgressDialog::maximum() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QProgressDialog7maximumEv(const QProgressDialog *self) {
  return self->maximum();
}

//  int QProgressDialog::value() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QProgressDialog5valueEv(const QProgressDialog *self) {
  return self->value();
}

//  QSize QProgressDialog::sizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK15QProgressDialog8sizeHintEv(const QProgressDialog *self) {
  return new QSize(self->sizeHint());
}

//  QString QProgressDialog::labelText() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15QProgressDialog9labelTextEv(
    const QProgressDialog *self) {
  return new QString(self->labelText());
}

//  int QProgressDialog::minimumDuration() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QProgressDialog15minimumDurationEv(
    const QProgressDialog *self) {
  return self->minimumDuration();
}

//  void QProgressDialog::setAutoReset(bool reset)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QProgressDialog12setAutoResetEb(
    QProgressDialog *self,
    bool reset) {
  self->setAutoReset(reset);
}

//  bool QProgressDialog::autoReset() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QProgressDialog9autoResetEv(const QProgressDialog *self) {
  return self->autoReset();
}

//  void QProgressDialog::setAutoClose(bool close)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QProgressDialog12setAutoCloseEb(
    QProgressDialog *self,
    bool close) {
  self->setAutoClose(close);
}

//  bool QProgressDialog::autoClose() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QProgressDialog9autoCloseEv(const QProgressDialog *self) {
  return self->autoClose();
}

//  void QProgressDialog::open(QObject *receiver, const char *member)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QProgressDialog4openEP7QObjectPKc(
    QProgressDialog *self,
    QObject *receiver,
    const char *member) {
  self->open(receiver, member);
}

//  void QProgressDialog::cancel()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QProgressDialog6cancelEv(QProgressDialog *self) {
  self->cancel();
}

//  void QProgressDialog::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QProgressDialog5resetEv(QProgressDialog *self) {
  self->reset();
}

//  void QProgressDialog::setMaximum(int maximum)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QProgressDialog10setMaximumEi(
    QProgressDialog *self,
    int maximum) {
  self->setMaximum(maximum);
}

//  void QProgressDialog::setMinimum(int minimum)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QProgressDialog10setMinimumEi(
    QProgressDialog *self,
    int minimum) {
  self->setMinimum(minimum);
}

//  void QProgressDialog::setRange(int minimum, int maximum)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QProgressDialog8setRangeEii(
    QProgressDialog *self,
    int minimum,
    int maximum) {
  self->setRange(minimum, maximum);
}

//  void QProgressDialog::setValue(int progress)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QProgressDialog8setValueEi(
    QProgressDialog *self,
    int progress) {
  self->setValue(progress);
}

//  void QProgressDialog::setLabelText(const QString &text)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QProgressDialog12setLabelTextERK7QString(
    QProgressDialog *self,
    const QString *text) {
  self->setLabelText(*text);
}

//  void QProgressDialog::setCancelButtonText(const QString &text)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QProgressDialog19setCancelButtonTextERK7QString(
    QProgressDialog *self,
    const QString *text) {
  self->setCancelButtonText(*text);
}

//  void QProgressDialog::setMinimumDuration(int ms)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QProgressDialog18setMinimumDurationEi(
    QProgressDialog *self,
    int ms) {
  self->setMinimumDuration(ms);
}

//  void QProgressDialog::canceled()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QProgressDialog8canceledEv(QProgressDialog *self) {
  self->canceled();
}

//  void QProgressDialog::resizeEvent(QResizeEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QProgressDialog11resizeEventEP12QResizeEvent(
    QProgressDialog *self,
    QResizeEvent *event) {
  self->resizeEvent(event);
}

//  void QProgressDialog::closeEvent(QCloseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QProgressDialog10closeEventEP11QCloseEvent(
    QProgressDialog *self,
    QCloseEvent *event) {
  self->closeEvent(event);
}

//  void QProgressDialog::changeEvent(QEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QProgressDialog11changeEventEP6QEvent(
    QProgressDialog *self,
    QEvent *event) {
  self->changeEvent(event);
}

//  void QProgressDialog::showEvent(QShowEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QProgressDialog9showEventEP10QShowEvent(
    QProgressDialog *self,
    QShowEvent *event) {
  self->showEvent(event);
}

//  void QProgressDialog::forceShow()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QProgressDialog9forceShowEv(QProgressDialog *self) {
  self->forceShow();
}

//  a Python function taken by a CuteQProgressDialog, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QProgressDialog(
    QProgressDialog *self,
    const char *key,
    void *call) {
  return static_cast<CuteQProgressDialog *>(self)->take(key, call);
}

//  the method list moc wrote for QProgressDialog, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QProgressDialog() {
  return &QProgressDialog::staticMetaObject;
}

//  QSize QProgressDialog::sizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_own_ZNK15QProgressDialog8sizeHintEv(
    const QProgressDialog *self) {
  return new QSize(self->QProgressDialog::sizeHint());
}

//  void QProgressDialog::resizeEvent(QResizeEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QProgressDialog11resizeEventEP12QResizeEvent(
    QProgressDialog *self,
    QResizeEvent *event) {
  static_cast<OwnQProgressDialog *>(self)->OwnQProgressDialog::resizeEvent(
      event);
}

//  void QProgressDialog::closeEvent(QCloseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QProgressDialog10closeEventEP11QCloseEvent(
    QProgressDialog *self,
    QCloseEvent *event) {
  static_cast<OwnQProgressDialog *>(self)->OwnQProgressDialog::closeEvent(
      event);
}

//  void QProgressDialog::changeEvent(QEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QProgressDialog11changeEventEP6QEvent(
    QProgressDialog *self,
    QEvent *event) {
  static_cast<OwnQProgressDialog *>(self)->OwnQProgressDialog::changeEvent(
      event);
}

//  void QProgressDialog::showEvent(QShowEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QProgressDialog9showEventEP10QShowEvent(
    QProgressDialog *self,
    QShowEvent *event) {
  static_cast<OwnQProgressDialog *>(self)->OwnQProgressDialog::showEvent(
      event);
}

#endif  // QT_CONFIG(progressdialog)
#endif  // QT_CONFIG(progressdialog)
