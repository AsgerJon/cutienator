//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qfiledialog.h, Qt 6.12.0. Changes made here are lost, save
//  ritual_cute_file_dialog_get_open_file_content, written by hand on
//  2026-12-06 and kept by hand; see bin/dev_tooling/by_hand.txt. Edited by
//  hand on 2026-12-13 (the ledger's P61): the line reading Qt's private
//  header <QtWidgets/private/qfiledialog_p.h> taken out, as nothing here
//  needs it: the file compiles and links without it. Kept as it is when the
//  generator runs again. Edited by hand on 2026-12-24 (the ledger's P272):
//  'cuteBeforeRemoval', 'setProxyModel'.
#include <QtCore/qglobal.h>
#include <QtGui/qtguiglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(filedialog)
#if QT_CONFIG(filedialog)
#include <QtWidgets/qfiledialog.h>
#include <QtCore/qstring.h>
#include <QtCore/qdir.h>
#include <QtCore/qurl.h>
#include <QtCore/qbytearray.h>
#include <memory>
#if QT_CONFIG(filedialog)
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#endif
#include <QtCore/qsize.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  Only a class built on QFileDialog may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQFileDialog : QFileDialog {
  using QFileDialog::done;
  using QFileDialog::accept;
  using QFileDialog::changeEvent;
};

//  A QFileDialog that Python can take functions over in. Every QFileDialog
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(filedialog)
typedef void (*CuteQFileDialogCall0)(const void *, bool, int *);
#endif  // QT_CONFIG(filedialog)
#if QT_CONFIG(dialog)
#if QT_CONFIG(filedialog)
typedef void (*CuteQFileDialogCall1)(const void *, int, int *);
#endif  // QT_CONFIG(filedialog)
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
#if QT_CONFIG(filedialog)
typedef void (*CuteQFileDialogCall2)(const void *, int *);
#endif  // QT_CONFIG(filedialog)
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(filedialog)
typedef void (*CuteQFileDialogCall3)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(filedialog)
#if QT_CONFIG(dialog)
typedef const QSize * (*CuteQFileDialogCall4)(const void *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef const QSize * (*CuteQFileDialogCall5)(const void *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef void (*CuteQFileDialogCall6)(const void *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef int (*CuteQFileDialogCall7)(const void *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef void (*CuteQFileDialogCall8)(const void *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef void (*CuteQFileDialogCall9)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef void (*CuteQFileDialogCall10)(const void *, QCloseEvent *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef void (*CuteQFileDialogCall11)(const void *, QShowEvent *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef void (*CuteQFileDialogCall12)(const void *, QResizeEvent *, int *);
#endif  // QT_CONFIG(dialog)
#if !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(dialog)
typedef void (*CuteQFileDialogCall13)(const void *, QContextMenuEvent *, int *);
#endif  // QT_CONFIG(dialog)
#endif  // !defined(QT_NO_CONTEXTMENU)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(dialog)
typedef bool (*CuteQFileDialogCall14)(const void *, QObject *, QEvent *, int *);
#endif  // QT_CONFIG(dialog)
#endif  // !defined(QT_NO_QOBJECT)
typedef int (*CuteQFileDialogCall15)(const void *, int *);
typedef int (*CuteQFileDialogCall16)(const void *, int, int *);
typedef bool (*CuteQFileDialogCall17)(const void *, int *);
typedef void * (*CuteQFileDialogCall18)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQFileDialogCall19)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
typedef void (*CuteQFileDialogCall20)(const void *, QMouseEvent *, int *);
typedef void (*CuteQFileDialogCall21)(const void *, QMouseEvent *, int *);
typedef void (*CuteQFileDialogCall22)(const void *, QMouseEvent *, int *);
typedef void (*CuteQFileDialogCall23)(const void *, QMouseEvent *, int *);
#if QT_CONFIG(wheelevent)
typedef void (*CuteQFileDialogCall24)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(wheelevent)
typedef void (*CuteQFileDialogCall25)(const void *, QKeyEvent *, int *);
typedef void (*CuteQFileDialogCall26)(const void *, QFocusEvent *, int *);
typedef void (*CuteQFileDialogCall27)(const void *, QFocusEvent *, int *);
typedef void (*CuteQFileDialogCall28)(const void *, QEnterEvent *, int *);
typedef void (*CuteQFileDialogCall29)(const void *, QEvent *, int *);
typedef void (*CuteQFileDialogCall30)(const void *, QPaintEvent *, int *);
typedef void (*CuteQFileDialogCall31)(const void *, QMoveEvent *, int *);
#if QT_CONFIG(tabletevent)
typedef void (*CuteQFileDialogCall32)(const void *, QTabletEvent *, int *);
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
typedef void (*CuteQFileDialogCall33)(const void *, QActionEvent *, int *);
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQFileDialogCall34)(const void *, QDragEnterEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQFileDialogCall35)(const void *, QDragMoveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQFileDialogCall36)(const void *, QDragLeaveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQFileDialogCall37)(const void *, QDropEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
typedef void (*CuteQFileDialogCall38)(const void *, QHideEvent *, int *);
typedef bool (*CuteQFileDialogCall39)(const void *, const QByteArray *, void *, qintptr *, int *);
typedef int (*CuteQFileDialogCall40)(const void *, int, int *);
typedef void (*CuteQFileDialogCall41)(const void *, QPainter *, int *);
typedef void * (*CuteQFileDialogCall42)(const void *, QPoint *, int *);
typedef void * (*CuteQFileDialogCall43)(const void *, int *);
typedef void (*CuteQFileDialogCall44)(const void *, QInputMethodEvent *, int *);
typedef const QVariant * (*CuteQFileDialogCall45)(const void *, int, int *);
typedef bool (*CuteQFileDialogCall46)(const void *, bool, int *);
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQFileDialogCall47)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQFileDialogCall48)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQFileDialogCall49)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQFileDialogCall50)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQFileDialogCall51)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQFileDialog : public QFileDialog {
public:
  using QFileDialog::QFileDialog;
  void *taken[52] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(filedialog)
    if (!std::strcmp(key, "_ZN7QWidget10setVisibleEb")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(filedialog)
#if QT_CONFIG(dialog)
#if QT_CONFIG(filedialog)
    if (!std::strcmp(key, "_ZN7QDialog4doneEi")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(filedialog)
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
#if QT_CONFIG(filedialog)
    if (!std::strcmp(key, "_ZN7QDialog6acceptEv")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(filedialog)
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(filedialog)
    if (!std::strcmp(key, "_ZN7QWidget11changeEventEP6QEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(filedialog)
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
    if (!std::strcmp(key, "_ZN7QDialog4execEv")) {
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

#if QT_CONFIG(filedialog)
  //  void QFileDialog::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQFileDialogCall0 cuteCall = reinterpret_cast<CuteQFileDialogCall0>(taken[0]);
      cuteCall(this, visible, &cuteHandled);
      if (cuteHandled) return;
    }
    QFileDialog::setVisible(visible);
  }
#endif  // QT_CONFIG(filedialog)

#if QT_CONFIG(dialog)
#if QT_CONFIG(filedialog)
  //  void QFileDialog::done(int result)
  void done(int result) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQFileDialogCall1 cuteCall = reinterpret_cast<CuteQFileDialogCall1>(taken[1]);
      cuteCall(this, result, &cuteHandled);
      if (cuteHandled) return;
    }
    QFileDialog::done(result);
  }
#endif  // QT_CONFIG(filedialog)
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
#if QT_CONFIG(filedialog)
  //  void QFileDialog::accept()
  void accept() override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQFileDialogCall2 cuteCall = reinterpret_cast<CuteQFileDialogCall2>(taken[2]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QFileDialog::accept();
  }
#endif  // QT_CONFIG(filedialog)
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(filedialog)
  //  void QFileDialog::changeEvent(QEvent *e)
  void changeEvent(QEvent *e) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQFileDialogCall3 cuteCall = reinterpret_cast<CuteQFileDialogCall3>(taken[3]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QFileDialog::changeEvent(e);
  }
#endif  // QT_CONFIG(filedialog)

#if QT_CONFIG(dialog)
  //  QSize QDialog::sizeHint() const
  QSize sizeHint() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQFileDialogCall4 cuteCall = reinterpret_cast<CuteQFileDialogCall4>(taken[4]);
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
      CuteQFileDialogCall5 cuteCall = reinterpret_cast<CuteQFileDialogCall5>(taken[5]);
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
      CuteQFileDialogCall6 cuteCall = reinterpret_cast<CuteQFileDialogCall6>(taken[6]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QDialog::open();
  }
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
  //  int QDialog::exec()
  int exec() override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQFileDialogCall7 cuteCall = reinterpret_cast<CuteQFileDialogCall7>(taken[7]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QDialog::exec();
  }
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
  //  void QDialog::reject()
  void reject() override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQFileDialogCall8 cuteCall = reinterpret_cast<CuteQFileDialogCall8>(taken[8]);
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
      CuteQFileDialogCall9 cuteCall = reinterpret_cast<CuteQFileDialogCall9>(taken[9]);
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
      CuteQFileDialogCall10 cuteCall = reinterpret_cast<CuteQFileDialogCall10>(taken[10]);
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
      CuteQFileDialogCall11 cuteCall = reinterpret_cast<CuteQFileDialogCall11>(taken[11]);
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
      CuteQFileDialogCall12 cuteCall = reinterpret_cast<CuteQFileDialogCall12>(taken[12]);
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
      CuteQFileDialogCall13 cuteCall = reinterpret_cast<CuteQFileDialogCall13>(taken[13]);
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
      CuteQFileDialogCall14 cuteCall = reinterpret_cast<CuteQFileDialogCall14>(taken[14]);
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
      CuteQFileDialogCall15 cuteCall = reinterpret_cast<CuteQFileDialogCall15>(taken[15]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::devType();
  }

  //  int QWidget::heightForWidth(int a0) const
  int heightForWidth(int a0) const override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQFileDialogCall16 cuteCall = reinterpret_cast<CuteQFileDialogCall16>(taken[16]);
      int cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::heightForWidth(a0);
  }

  //  bool QWidget::hasHeightForWidth() const
  bool hasHeightForWidth() const override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQFileDialogCall17 cuteCall = reinterpret_cast<CuteQFileDialogCall17>(taken[17]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::hasHeightForWidth();
  }

  //  QPaintEngine *QWidget::paintEngine() const
  QPaintEngine *paintEngine() const override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQFileDialogCall18 cuteCall = reinterpret_cast<CuteQFileDialogCall18>(taken[18]);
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
      CuteQFileDialogCall19 cuteCall = reinterpret_cast<CuteQFileDialogCall19>(taken[19]);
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
      CuteQFileDialogCall20 cuteCall = reinterpret_cast<CuteQFileDialogCall20>(taken[20]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mousePressEvent(event);
  }

  //  void QWidget::mouseReleaseEvent(QMouseEvent *event)
  void mouseReleaseEvent(QMouseEvent *event) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQFileDialogCall21 cuteCall = reinterpret_cast<CuteQFileDialogCall21>(taken[21]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseReleaseEvent(event);
  }

  //  void QWidget::mouseDoubleClickEvent(QMouseEvent *event)
  void mouseDoubleClickEvent(QMouseEvent *event) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQFileDialogCall22 cuteCall = reinterpret_cast<CuteQFileDialogCall22>(taken[22]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseDoubleClickEvent(event);
  }

  //  void QWidget::mouseMoveEvent(QMouseEvent *event)
  void mouseMoveEvent(QMouseEvent *event) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQFileDialogCall23 cuteCall = reinterpret_cast<CuteQFileDialogCall23>(taken[23]);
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
      CuteQFileDialogCall24 cuteCall = reinterpret_cast<CuteQFileDialogCall24>(taken[24]);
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
      CuteQFileDialogCall25 cuteCall = reinterpret_cast<CuteQFileDialogCall25>(taken[25]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::keyReleaseEvent(event);
  }

  //  void QWidget::focusInEvent(QFocusEvent *event)
  void focusInEvent(QFocusEvent *event) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQFileDialogCall26 cuteCall = reinterpret_cast<CuteQFileDialogCall26>(taken[26]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusInEvent(event);
  }

  //  void QWidget::focusOutEvent(QFocusEvent *event)
  void focusOutEvent(QFocusEvent *event) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQFileDialogCall27 cuteCall = reinterpret_cast<CuteQFileDialogCall27>(taken[27]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusOutEvent(event);
  }

  //  void QWidget::enterEvent(QEnterEvent *event)
  void enterEvent(QEnterEvent *event) override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQFileDialogCall28 cuteCall = reinterpret_cast<CuteQFileDialogCall28>(taken[28]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::enterEvent(event);
  }

  //  void QWidget::leaveEvent(QEvent *event)
  void leaveEvent(QEvent *event) override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQFileDialogCall29 cuteCall = reinterpret_cast<CuteQFileDialogCall29>(taken[29]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::leaveEvent(event);
  }

  //  void QWidget::paintEvent(QPaintEvent *event)
  void paintEvent(QPaintEvent *event) override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQFileDialogCall30 cuteCall = reinterpret_cast<CuteQFileDialogCall30>(taken[30]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::paintEvent(event);
  }

  //  void QWidget::moveEvent(QMoveEvent *event)
  void moveEvent(QMoveEvent *event) override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQFileDialogCall31 cuteCall = reinterpret_cast<CuteQFileDialogCall31>(taken[31]);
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
      CuteQFileDialogCall32 cuteCall = reinterpret_cast<CuteQFileDialogCall32>(taken[32]);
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
      CuteQFileDialogCall33 cuteCall = reinterpret_cast<CuteQFileDialogCall33>(taken[33]);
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
      CuteQFileDialogCall34 cuteCall = reinterpret_cast<CuteQFileDialogCall34>(taken[34]);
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
      CuteQFileDialogCall35 cuteCall = reinterpret_cast<CuteQFileDialogCall35>(taken[35]);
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
      CuteQFileDialogCall36 cuteCall = reinterpret_cast<CuteQFileDialogCall36>(taken[36]);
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
      CuteQFileDialogCall37 cuteCall = reinterpret_cast<CuteQFileDialogCall37>(taken[37]);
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
      CuteQFileDialogCall38 cuteCall = reinterpret_cast<CuteQFileDialogCall38>(taken[38]);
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
      CuteQFileDialogCall39 cuteCall = reinterpret_cast<CuteQFileDialogCall39>(taken[39]);
      bool cuteGiven = cuteCall(this, &eventType, message, result, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::nativeEvent(eventType, message, result);
  }

  //  int QWidget::metric(PaintDeviceMetric a0) const
  int metric(QPaintDevice::PaintDeviceMetric a0) const override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQFileDialogCall40 cuteCall = reinterpret_cast<CuteQFileDialogCall40>(taken[40]);
      int cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::metric(a0);
  }

  //  void QWidget::initPainter(QPainter *painter) const
  void initPainter(QPainter *painter) const override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQFileDialogCall41 cuteCall = reinterpret_cast<CuteQFileDialogCall41>(taken[41]);
      cuteCall(this, painter, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::initPainter(painter);
  }

  //  QPaintDevice *QWidget::redirected(QPoint *offset) const
  QPaintDevice *redirected(QPoint *offset) const override {
    if (taken[42]) {
      int cuteHandled = 0;
      CuteQFileDialogCall42 cuteCall = reinterpret_cast<CuteQFileDialogCall42>(taken[42]);
      void * cuteGiven = cuteCall(this, offset, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintDevice *>(cuteGiven);
    }
    return QWidget::redirected(offset);
  }

  //  QPainter *QWidget::sharedPainter() const
  QPainter *sharedPainter() const override {
    if (taken[43]) {
      int cuteHandled = 0;
      CuteQFileDialogCall43 cuteCall = reinterpret_cast<CuteQFileDialogCall43>(taken[43]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPainter *>(cuteGiven);
    }
    return QWidget::sharedPainter();
  }

  //  void QWidget::inputMethodEvent(QInputMethodEvent *a0)
  void inputMethodEvent(QInputMethodEvent *a0) override {
    if (taken[44]) {
      int cuteHandled = 0;
      CuteQFileDialogCall44 cuteCall = reinterpret_cast<CuteQFileDialogCall44>(taken[44]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::inputMethodEvent(a0);
  }

  //  QVariant QWidget::inputMethodQuery(Qt::InputMethodQuery a0) const
  QVariant inputMethodQuery(Qt::InputMethodQuery a0) const override {
    if (taken[45]) {
      int cuteHandled = 0;
      CuteQFileDialogCall45 cuteCall = reinterpret_cast<CuteQFileDialogCall45>(taken[45]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::inputMethodQuery(a0);
  }

  //  bool QWidget::focusNextPrevChild(bool next)
  bool focusNextPrevChild(bool next) override {
    if (taken[46]) {
      int cuteHandled = 0;
      CuteQFileDialogCall46 cuteCall = reinterpret_cast<CuteQFileDialogCall46>(taken[46]);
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
      CuteQFileDialogCall47 cuteCall = reinterpret_cast<CuteQFileDialogCall47>(taken[47]);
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
      CuteQFileDialogCall48 cuteCall = reinterpret_cast<CuteQFileDialogCall48>(taken[48]);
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
      CuteQFileDialogCall49 cuteCall = reinterpret_cast<CuteQFileDialogCall49>(taken[49]);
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
      CuteQFileDialogCall50 cuteCall = reinterpret_cast<CuteQFileDialogCall50>(taken[50]);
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
      CuteQFileDialogCall51 cuteCall = reinterpret_cast<CuteQFileDialogCall51>(taken[51]);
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
    return cuteClassMeta ? cuteClassMeta : QFileDialog::metaObject();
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
    return QFileDialog::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QFileDialog::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK11QFileDialog10metaObjectEv(
    const QFileDialog *self) {
  return self->metaObject();
}

//  void *QFileDialog::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN11QFileDialog11qt_metacastEPKc(
    QFileDialog *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QFileDialog::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN11QFileDialog11qt_metacallEN11QMetaObject4CallEiPPv(
    QFileDialog *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QFileDialog::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN11QFileDialog2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QFileDialog::tr(s, c, n));
}

//  QFileDialog::QFileDialog(QWidget *parent, Qt::WindowFlags f)
extern "C" Q_DECL_EXPORT
QFileDialog *ritual_ZN11QFileDialogC1EP7QWidget6QFlagsIN2Qt10WindowTypeEE(
    QWidget *parent,
    int f) {
  return new CuteQFileDialog(parent, QFlags<Qt::WindowType>::fromInt(f));
}

//  QFileDialog::QFileDialog(QWidget *parent, const QString &caption, const
//      QString &directory, const QString &filter)
extern "C" Q_DECL_EXPORT
QFileDialog *ritual_ZN11QFileDialogC1EP7QWidgetRK7QStringS4_S4_(
    QWidget *parent,
    const QString *caption,
    const QString *directory,
    const QString *filter) {
  return new CuteQFileDialog(parent, *caption, *directory, *filter);
}

//  QFileDialog::~QFileDialog()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFileDialogD1Ev(QFileDialog *self) {
  delete self;
}

//  void QFileDialog::setDirectory(const QString &directory)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFileDialog12setDirectoryERK7QString(
    QFileDialog *self,
    const QString *directory) {
  self->setDirectory(*directory);
}

//  void QFileDialog::setDirectory(const QDir &directory)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFileDialog12setDirectoryERK4QDir(
    QFileDialog *self,
    const QDir *directory) {
  self->setDirectory(*directory);
}

//  QDir QFileDialog::directory() const
extern "C" Q_DECL_EXPORT
QDir *ritual_ZNK11QFileDialog9directoryEv(const QFileDialog *self) {
  return new QDir(self->directory());
}

//  void QFileDialog::setDirectoryUrl(const QUrl &directory)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFileDialog15setDirectoryUrlERK4QUrl(
    QFileDialog *self,
    const QUrl *directory) {
  self->setDirectoryUrl(*directory);
}

//  QUrl QFileDialog::directoryUrl() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK11QFileDialog12directoryUrlEv(const QFileDialog *self) {
  return new QUrl(self->directoryUrl());
}

//  void QFileDialog::selectFile(const QString &filename)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFileDialog10selectFileERK7QString(
    QFileDialog *self,
    const QString *filename) {
  self->selectFile(*filename);
}

//  QStringList QFileDialog::selectedFiles() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK11QFileDialog13selectedFilesEv(
    const QFileDialog *self) {
  return new QList<QString>(self->selectedFiles());
}

//  void QFileDialog::selectUrl(const QUrl &url)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFileDialog9selectUrlERK4QUrl(
    QFileDialog *self,
    const QUrl *url) {
  self->selectUrl(*url);
}

//  QList<QUrl> QFileDialog::selectedUrls() const
extern "C" Q_DECL_EXPORT
QList<QUrl> *ritual_ZNK11QFileDialog12selectedUrlsEv(
    const QFileDialog *self) {
  return new QList<QUrl>(self->selectedUrls());
}

//  void QFileDialog::setNameFilter(const QString &filter)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFileDialog13setNameFilterERK7QString(
    QFileDialog *self,
    const QString *filter) {
  self->setNameFilter(*filter);
}

//  void QFileDialog::setNameFilters(const QStringList &filters)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFileDialog14setNameFiltersERK5QListI7QStringE(
    QFileDialog *self,
    const QList<QString> *filters) {
  self->setNameFilters(*filters);
}

//  QStringList QFileDialog::nameFilters() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK11QFileDialog11nameFiltersEv(
    const QFileDialog *self) {
  return new QList<QString>(self->nameFilters());
}

//  void QFileDialog::selectNameFilter(const QString &filter)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFileDialog16selectNameFilterERK7QString(
    QFileDialog *self,
    const QString *filter) {
  self->selectNameFilter(*filter);
}

//  QString QFileDialog::selectedMimeTypeFilter() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK11QFileDialog22selectedMimeTypeFilterEv(
    const QFileDialog *self) {
  return new QString(self->selectedMimeTypeFilter());
}

//  QString QFileDialog::selectedNameFilter() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK11QFileDialog18selectedNameFilterEv(
    const QFileDialog *self) {
  return new QString(self->selectedNameFilter());
}

#if QT_CONFIG(mimetype)
//  void QFileDialog::setMimeTypeFilters(const QStringList &filters)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFileDialog18setMimeTypeFiltersERK5QListI7QStringE(
    QFileDialog *self,
    const QList<QString> *filters) {
  self->setMimeTypeFilters(*filters);
}
#endif  // QT_CONFIG(mimetype)

#if QT_CONFIG(mimetype)
//  QStringList QFileDialog::mimeTypeFilters() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK11QFileDialog15mimeTypeFiltersEv(
    const QFileDialog *self) {
  return new QList<QString>(self->mimeTypeFilters());
}
#endif  // QT_CONFIG(mimetype)

#if QT_CONFIG(mimetype)
//  void QFileDialog::selectMimeTypeFilter(const QString &filter)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFileDialog20selectMimeTypeFilterERK7QString(
    QFileDialog *self,
    const QString *filter) {
  self->selectMimeTypeFilter(*filter);
}
#endif  // QT_CONFIG(mimetype)

//  QDir::Filters QFileDialog::filter() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QFileDialog6filterEv(const QFileDialog *self) {
  return static_cast<int>(self->filter().toInt());
}

//  void QFileDialog::setFilter(QDir::Filters filters)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFileDialog9setFilterE6QFlagsIN4QDir6FilterEE(
    QFileDialog *self,
    int filters) {
  self->setFilter(QFlags<QDir::Filter>::fromInt(filters));
}

//  void QFileDialog::setViewMode(ViewMode mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFileDialog11setViewModeENS_8ViewModeE(
    QFileDialog *self,
    QFileDialog::ViewMode mode) {
  self->setViewMode(mode);
}

//  ViewMode QFileDialog::viewMode() const
extern "C" Q_DECL_EXPORT
QFileDialog::ViewMode ritual_ZNK11QFileDialog8viewModeEv(
    const QFileDialog *self) {
  return self->viewMode();
}

//  void QFileDialog::setFileMode(FileMode mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFileDialog11setFileModeENS_8FileModeE(
    QFileDialog *self,
    QFileDialog::FileMode mode) {
  self->setFileMode(mode);
}

//  FileMode QFileDialog::fileMode() const
extern "C" Q_DECL_EXPORT
QFileDialog::FileMode ritual_ZNK11QFileDialog8fileModeEv(
    const QFileDialog *self) {
  return self->fileMode();
}

//  void QFileDialog::setAcceptMode(AcceptMode mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFileDialog13setAcceptModeENS_10AcceptModeE(
    QFileDialog *self,
    QFileDialog::AcceptMode mode) {
  self->setAcceptMode(mode);
}

//  AcceptMode QFileDialog::acceptMode() const
extern "C" Q_DECL_EXPORT
QFileDialog::AcceptMode ritual_ZNK11QFileDialog10acceptModeEv(
    const QFileDialog *self) {
  return self->acceptMode();
}

//  void QFileDialog::setSidebarUrls(const QList<QUrl> &urls)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFileDialog14setSidebarUrlsERK5QListI4QUrlE(
    QFileDialog *self,
    const QList<QUrl> *urls) {
  self->setSidebarUrls(*urls);
}

//  QList<QUrl> QFileDialog::sidebarUrls() const
extern "C" Q_DECL_EXPORT
QList<QUrl> *ritual_ZNK11QFileDialog11sidebarUrlsEv(
    const QFileDialog *self) {
  return new QList<QUrl>(self->sidebarUrls());
}

//  QByteArray QFileDialog::saveState() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK11QFileDialog9saveStateEv(const QFileDialog *self) {
  return new QByteArray(self->saveState());
}

//  bool QFileDialog::restoreState(const QByteArray &state)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QFileDialog12restoreStateERK10QByteArray(
    QFileDialog *self,
    const QByteArray *state) {
  return self->restoreState(*state);
}

//  void QFileDialog::setDefaultSuffix(const QString &suffix)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFileDialog16setDefaultSuffixERK7QString(
    QFileDialog *self,
    const QString *suffix) {
  self->setDefaultSuffix(*suffix);
}

//  QString QFileDialog::defaultSuffix() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK11QFileDialog13defaultSuffixEv(const QFileDialog *self) {
  return new QString(self->defaultSuffix());
}

//  void QFileDialog::setHistory(const QStringList &paths)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFileDialog10setHistoryERK5QListI7QStringE(
    QFileDialog *self,
    const QList<QString> *paths) {
  self->setHistory(*paths);
}

//  QStringList QFileDialog::history() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK11QFileDialog7historyEv(const QFileDialog *self) {
  return new QList<QString>(self->history());
}

//  void QFileDialog::setItemDelegate(QAbstractItemDelegate *delegate)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFileDialog15setItemDelegateEP21QAbstractItemDelegate(
    QFileDialog *self,
    QAbstractItemDelegate *delegate) {
  self->setItemDelegate(delegate);
}

//  QAbstractItemDelegate *QFileDialog::itemDelegate() const
extern "C" Q_DECL_EXPORT
QAbstractItemDelegate *ritual_ZNK11QFileDialog12itemDelegateEv(
    const QFileDialog *self) {
  return self->itemDelegate();
}

//  void QFileDialog::setIconProvider(QAbstractFileIconProvider *provider)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFileDialog15setIconProviderEP25QAbstractFileIconProvider(
    QFileDialog *self,
    QAbstractFileIconProvider *provider) {
  self->setIconProvider(provider);
}

//  QAbstractFileIconProvider *QFileDialog::iconProvider() const
extern "C" Q_DECL_EXPORT
QAbstractFileIconProvider *ritual_ZNK11QFileDialog12iconProviderEv(
    const QFileDialog *self) {
  return self->iconProvider();
}

//  void QFileDialog::setLabelText(DialogLabel label, const QString &text)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFileDialog12setLabelTextENS_11DialogLabelERK7QString(
    QFileDialog *self,
    QFileDialog::DialogLabel label,
    const QString *text) {
  self->setLabelText(label, *text);
}

//  QString QFileDialog::labelText(DialogLabel label) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK11QFileDialog9labelTextENS_11DialogLabelE(
    const QFileDialog *self,
    QFileDialog::DialogLabel label) {
  return new QString(self->labelText(label));
}

//  void QFileDialog::setSupportedSchemes(const QStringList &schemes)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFileDialog19setSupportedSchemesERK5QListI7QStringE(
    QFileDialog *self,
    const QList<QString> *schemes) {
  self->setSupportedSchemes(*schemes);
}

//  QStringList QFileDialog::supportedSchemes() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK11QFileDialog16supportedSchemesEv(
    const QFileDialog *self) {
  return new QList<QString>(self->supportedSchemes());
}

#if QT_CONFIG(proxymodel)
//  By hand on 2026-12-24 (the ledger's P272): the dialog lets go of its
//  proxy before that goes, as its views went on asking it.
#include <functional>
void cuteBeforeRemoval(
    QObject *object, QObject *user, std::function<bool()> call);

//  void QFileDialog::setProxyModel(QAbstractProxyModel *model)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFileDialog13setProxyModelEP19QAbstractProxyModel(
    QFileDialog *self,
    QAbstractProxyModel *model) {
  self->setProxyModel(model);
  cuteBeforeRemoval(model, self, [self, model] {
    if (self->proxyModel() == model)
      self->setProxyModel(nullptr);
    return false;
  });
}
#endif  // QT_CONFIG(proxymodel)

#if QT_CONFIG(proxymodel)
//  QAbstractProxyModel *QFileDialog::proxyModel() const
extern "C" Q_DECL_EXPORT
QAbstractProxyModel *ritual_ZNK11QFileDialog10proxyModelEv(
    const QFileDialog *self) {
  return self->proxyModel();
}
#endif  // QT_CONFIG(proxymodel)

//  void QFileDialog::setOption(Option option, bool on)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFileDialog9setOptionENS_6OptionEb(
    QFileDialog *self,
    QFileDialog::Option option,
    bool on) {
  self->setOption(option, on);
}

//  bool QFileDialog::testOption(Option option) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QFileDialog10testOptionENS_6OptionE(
    const QFileDialog *self,
    QFileDialog::Option option) {
  return self->testOption(option);
}

//  void QFileDialog::setOptions(Options options)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFileDialog10setOptionsE6QFlagsINS_6OptionEE(
    QFileDialog *self,
    int options) {
  self->setOptions(QFlags<QFileDialog::Option>::fromInt(options));
}

//  Options QFileDialog::options() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QFileDialog7optionsEv(const QFileDialog *self) {
  return static_cast<int>(self->options().toInt());
}

//  void QFileDialog::open(QObject *receiver, const char *member)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFileDialog4openEP7QObjectPKc(
    QFileDialog *self,
    QObject *receiver,
    const char *member) {
  self->open(receiver, member);
}

//  void QFileDialog::setVisible(bool visible)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFileDialog10setVisibleEb(QFileDialog *self, bool visible) {
  self->setVisible(visible);
}

//  void QFileDialog::fileSelected(const QString &file)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFileDialog12fileSelectedERK7QString(
    QFileDialog *self,
    const QString *file) {
  self->fileSelected(*file);
}

//  void QFileDialog::filesSelected(const QStringList &files)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFileDialog13filesSelectedERK5QListI7QStringE(
    QFileDialog *self,
    const QList<QString> *files) {
  self->filesSelected(*files);
}

//  void QFileDialog::currentChanged(const QString &path)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFileDialog14currentChangedERK7QString(
    QFileDialog *self,
    const QString *path) {
  self->currentChanged(*path);
}

//  void QFileDialog::directoryEntered(const QString &directory)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFileDialog16directoryEnteredERK7QString(
    QFileDialog *self,
    const QString *directory) {
  self->directoryEntered(*directory);
}

//  void QFileDialog::urlSelected(const QUrl &url)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFileDialog11urlSelectedERK4QUrl(
    QFileDialog *self,
    const QUrl *url) {
  self->urlSelected(*url);
}

//  void QFileDialog::urlsSelected(const QList<QUrl> &urls)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFileDialog12urlsSelectedERK5QListI4QUrlE(
    QFileDialog *self,
    const QList<QUrl> *urls) {
  self->urlsSelected(*urls);
}

//  void QFileDialog::currentUrlChanged(const QUrl &url)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFileDialog17currentUrlChangedERK4QUrl(
    QFileDialog *self,
    const QUrl *url) {
  self->currentUrlChanged(*url);
}

//  void QFileDialog::directoryUrlEntered(const QUrl &directory)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFileDialog19directoryUrlEnteredERK4QUrl(
    QFileDialog *self,
    const QUrl *directory) {
  self->directoryUrlEntered(*directory);
}

//  void QFileDialog::filterSelected(const QString &filter)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFileDialog14filterSelectedERK7QString(
    QFileDialog *self,
    const QString *filter) {
  self->filterSelected(*filter);
}

//  QString QFileDialog::getOpenFileName(QWidget *parent, const QString
//      &caption, const QString &dir, const QString &filter, QString
//      *selectedFilter, Options options)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN11QFileDialog15getOpenFileNameEP7QWidgetRK7QStringS4_S4_PS2_6QFlagsINS_6OptionEE(
    QWidget *parent,
    const QString *caption,
    const QString *dir,
    const QString *filter,
    QString *selectedFilter,
    int options) {
  return new QString(
      QFileDialog::getOpenFileName(
          parent,
          *caption,
          *dir,
          *filter,
          selectedFilter,
          QFlags<QFileDialog::Option>::fromInt(options)));
}

//  QUrl QFileDialog::getOpenFileUrl(QWidget *parent, const QString &caption,
//      const QUrl &dir, const QString &filter, QString *selectedFilter,
//      Options options, const QStringList &supportedSchemes)
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZN11QFileDialog14getOpenFileUrlEP7QWidgetRK7QStringRK4QUrlS4_PS2_6QFlagsINS_6OptionEERK5QListIS2_E(
    QWidget *parent,
    const QString *caption,
    const QUrl *dir,
    const QString *filter,
    QString *selectedFilter,
    int options,
    const QList<QString> *supportedSchemes) {
  return new QUrl(
      QFileDialog::getOpenFileUrl(
          parent,
          *caption,
          *dir,
          *filter,
          selectedFilter,
          QFlags<QFileDialog::Option>::fromInt(options),
          *supportedSchemes));
}

//  QString QFileDialog::getSaveFileName(QWidget *parent, const QString
//      &caption, const QString &dir, const QString &filter, QString
//      *selectedFilter, Options options)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN11QFileDialog15getSaveFileNameEP7QWidgetRK7QStringS4_S4_PS2_6QFlagsINS_6OptionEE(
    QWidget *parent,
    const QString *caption,
    const QString *dir,
    const QString *filter,
    QString *selectedFilter,
    int options) {
  return new QString(
      QFileDialog::getSaveFileName(
          parent,
          *caption,
          *dir,
          *filter,
          selectedFilter,
          QFlags<QFileDialog::Option>::fromInt(options)));
}

//  QUrl QFileDialog::getSaveFileUrl(QWidget *parent, const QString &caption,
//      const QUrl &dir, const QString &filter, QString *selectedFilter,
//      Options options, const QStringList &supportedSchemes)
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZN11QFileDialog14getSaveFileUrlEP7QWidgetRK7QStringRK4QUrlS4_PS2_6QFlagsINS_6OptionEERK5QListIS2_E(
    QWidget *parent,
    const QString *caption,
    const QUrl *dir,
    const QString *filter,
    QString *selectedFilter,
    int options,
    const QList<QString> *supportedSchemes) {
  return new QUrl(
      QFileDialog::getSaveFileUrl(
          parent,
          *caption,
          *dir,
          *filter,
          selectedFilter,
          QFlags<QFileDialog::Option>::fromInt(options),
          *supportedSchemes));
}

//  QString QFileDialog::getExistingDirectory(QWidget *parent, const QString
//      &caption, const QString &dir, Options options)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN11QFileDialog20getExistingDirectoryEP7QWidgetRK7QStringS4_6QFlagsINS_6OptionEE(
    QWidget *parent,
    const QString *caption,
    const QString *dir,
    int options) {
  return new QString(
      QFileDialog::getExistingDirectory(
          parent,
          *caption,
          *dir,
          QFlags<QFileDialog::Option>::fromInt(options)));
}

//  QUrl QFileDialog::getExistingDirectoryUrl(QWidget *parent, const QString
//      &caption, const QUrl &dir, Options options, const QStringList
//      &supportedSchemes)
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZN11QFileDialog23getExistingDirectoryUrlEP7QWidgetRK7QStringRK4QUrl6QFlagsINS_6OptionEERK5QListIS2_E(
    QWidget *parent,
    const QString *caption,
    const QUrl *dir,
    int options,
    const QList<QString> *supportedSchemes) {
  return new QUrl(
      QFileDialog::getExistingDirectoryUrl(
          parent,
          *caption,
          *dir,
          QFlags<QFileDialog::Option>::fromInt(options),
          *supportedSchemes));
}

//  QStringList QFileDialog::getOpenFileNames(QWidget *parent, const QString
//      &caption, const QString &dir, const QString &filter, QString
//      *selectedFilter, Options options)
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZN11QFileDialog16getOpenFileNamesEP7QWidgetRK7QStringS4_S4_PS2_6QFlagsINS_6OptionEE(
    QWidget *parent,
    const QString *caption,
    const QString *dir,
    const QString *filter,
    QString *selectedFilter,
    int options) {
  return new QList<QString>(
      QFileDialog::getOpenFileNames(
          parent,
          *caption,
          *dir,
          *filter,
          selectedFilter,
          QFlags<QFileDialog::Option>::fromInt(options)));
}

//  QList<QUrl> QFileDialog::getOpenFileUrls(QWidget *parent, const QString
//      &caption, const QUrl &dir, const QString &filter, QString
//      *selectedFilter, Options options, const QStringList
//      &supportedSchemes)
extern "C" Q_DECL_EXPORT
QList<QUrl> *ritual_ZN11QFileDialog15getOpenFileUrlsEP7QWidgetRK7QStringRK4QUrlS4_PS2_6QFlagsINS_6OptionEERK5QListIS2_E(
    QWidget *parent,
    const QString *caption,
    const QUrl *dir,
    const QString *filter,
    QString *selectedFilter,
    int options,
    const QList<QString> *supportedSchemes) {
  return new QList<QUrl>(
      QFileDialog::getOpenFileUrls(
          parent,
          *caption,
          *dir,
          *filter,
          selectedFilter,
          QFlags<QFileDialog::Option>::fromInt(options),
          *supportedSchemes));
}

//  void QFileDialog::getOpenFileContent(const QString &nameFilter, const
//      std::function<void (const QString &, const QByteArray &)>
//      &fileContentsReady, QWidget *parent)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFileDialog18getOpenFileContentERK7QStringRKSt8functionIFvS2_RK10QByteArrayEEP7QWidget(
    const QString *nameFilter,
    const std::function<void (const QString &, const QByteArray &)> *fileContentsReady,
    QWidget *parent) {
  QFileDialog::getOpenFileContent(*nameFilter, *fileContentsReady, parent);
}

//  Written by hand on 2026-12-06, for QFileDialog.getOpenFileContent: Qt's
//  function with a functor of C++ around two functions of C that Python
//  hands over. Qt calls the functor with the name of the file chosen and its
//  content; it calls 'call' with 'key', the address of the name, which
//  Python reads and leaves, and that of the content, which Python copies for
//  its function and leaves; while Python keeps an exception, it calls no
//  function and makes no copy. Qt keeps the functor with the dialog it
//  opens, which it removes as it closes, and Python its function as long:
//  'drop' is called with 'key' when the last copy of the functor goes; the
//  shared pointer counts the copies, as C++ copies the functor on its way
//  in.
extern "C" Q_DECL_EXPORT
void ritual_cute_file_dialog_get_open_file_content(
    const QString *nameFilter,
    void (*call)(void *, const QString *, const QByteArray *),
    void (*drop)(void *),
    void *key,
    QWidget *parent) {
  std::shared_ptr<void> held(key, drop);
  QFileDialog::getOpenFileContent(
      *nameFilter,
      [call, held](const QString &fileName, const QByteArray &content) {
        call(held.get(), &fileName, &content);
      },
      parent);
}

//  void QFileDialog::saveFileContent(const QByteArray &fileContent, const
//      QString &fileNameHint, QWidget *parent)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFileDialog15saveFileContentERK10QByteArrayRK7QStringP7QWidget(
    const QByteArray *fileContent,
    const QString *fileNameHint,
    QWidget *parent) {
  QFileDialog::saveFileContent(*fileContent, *fileNameHint, parent);
}


//  void QFileDialog::done(int result)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFileDialog4doneEi(QFileDialog *self, int result) {
  self->done(result);
}

//  void QFileDialog::accept()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFileDialog6acceptEv(QFileDialog *self) {
  self->accept();
}

//  void QFileDialog::changeEvent(QEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFileDialog11changeEventEP6QEvent(
    QFileDialog *self,
    QEvent *e) {
  self->changeEvent(e);
}



//  a Python function taken by a CuteQFileDialog, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QFileDialog(
    QFileDialog *self,
    const char *key,
    void *call) {
  return static_cast<CuteQFileDialog *>(self)->take(key, call);
}

//  the method list moc wrote for QFileDialog, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QFileDialog() {
  return &QFileDialog::staticMetaObject;
}

//  void QFileDialog::setVisible(bool visible)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN11QFileDialog10setVisibleEb(
    QFileDialog *self,
    bool visible) {
  self->QFileDialog::setVisible(visible);
}

//  void QFileDialog::done(int result)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN11QFileDialog4doneEi(QFileDialog *self, int result) {
  static_cast<OwnQFileDialog *>(self)->OwnQFileDialog::done(result);
}

//  void QFileDialog::accept()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN11QFileDialog6acceptEv(QFileDialog *self) {
  static_cast<OwnQFileDialog *>(self)->OwnQFileDialog::accept();
}

//  void QFileDialog::changeEvent(QEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN11QFileDialog11changeEventEP6QEvent(
    QFileDialog *self,
    QEvent *e) {
  static_cast<OwnQFileDialog *>(self)->OwnQFileDialog::changeEvent(e);
}

#endif  // QT_CONFIG(filedialog)
#endif  // QT_CONFIG(filedialog)
