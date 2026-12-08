//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/stylesheeteditor_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtGui/qtguiglobal.h>
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/stylesheeteditor_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qpoint.h>
#include <QtCore/qsize.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on qdesigner_internal::StyleSheetEditorDialog may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct Ownqdesigner_internal_StyleSheetEditorDialog : qdesigner_internal::StyleSheetEditorDialog {
  using qdesigner_internal::StyleSheetEditorDialog::keyPressEvent;
};

//  A qdesigner_internal::StyleSheetEditorDialog that Python can take functions over in. Every qdesigner_internal::StyleSheetEditorDialog
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*Cuteqdesigner_internal_StyleSheetEditorDialogCall0)(const void *, QKeyEvent *, int *);
#if QT_CONFIG(dialog)
typedef void (*Cuteqdesigner_internal_StyleSheetEditorDialogCall1)(const void *, bool, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef const QSize * (*Cuteqdesigner_internal_StyleSheetEditorDialogCall2)(const void *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef const QSize * (*Cuteqdesigner_internal_StyleSheetEditorDialogCall3)(const void *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef void (*Cuteqdesigner_internal_StyleSheetEditorDialogCall4)(const void *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef int (*Cuteqdesigner_internal_StyleSheetEditorDialogCall5)(const void *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef void (*Cuteqdesigner_internal_StyleSheetEditorDialogCall6)(const void *, int, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef void (*Cuteqdesigner_internal_StyleSheetEditorDialogCall7)(const void *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef void (*Cuteqdesigner_internal_StyleSheetEditorDialogCall8)(const void *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef void (*Cuteqdesigner_internal_StyleSheetEditorDialogCall9)(const void *, QCloseEvent *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef void (*Cuteqdesigner_internal_StyleSheetEditorDialogCall10)(const void *, QShowEvent *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef void (*Cuteqdesigner_internal_StyleSheetEditorDialogCall11)(const void *, QResizeEvent *, int *);
#endif  // QT_CONFIG(dialog)
#if !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(dialog)
typedef void (*Cuteqdesigner_internal_StyleSheetEditorDialogCall12)(const void *, QContextMenuEvent *, int *);
#endif  // QT_CONFIG(dialog)
#endif  // !defined(QT_NO_CONTEXTMENU)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(dialog)
typedef bool (*Cuteqdesigner_internal_StyleSheetEditorDialogCall13)(const void *, QObject *, QEvent *, int *);
#endif  // QT_CONFIG(dialog)
#endif  // !defined(QT_NO_QOBJECT)
typedef int (*Cuteqdesigner_internal_StyleSheetEditorDialogCall14)(const void *, int *);
typedef int (*Cuteqdesigner_internal_StyleSheetEditorDialogCall15)(const void *, int, int *);
typedef bool (*Cuteqdesigner_internal_StyleSheetEditorDialogCall16)(const void *, int *);
typedef void * (*Cuteqdesigner_internal_StyleSheetEditorDialogCall17)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*Cuteqdesigner_internal_StyleSheetEditorDialogCall18)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_StyleSheetEditorDialogCall19)(const void *, QMouseEvent *, int *);
typedef void (*Cuteqdesigner_internal_StyleSheetEditorDialogCall20)(const void *, QMouseEvent *, int *);
typedef void (*Cuteqdesigner_internal_StyleSheetEditorDialogCall21)(const void *, QMouseEvent *, int *);
typedef void (*Cuteqdesigner_internal_StyleSheetEditorDialogCall22)(const void *, QMouseEvent *, int *);
#if QT_CONFIG(wheelevent)
typedef void (*Cuteqdesigner_internal_StyleSheetEditorDialogCall23)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(wheelevent)
typedef void (*Cuteqdesigner_internal_StyleSheetEditorDialogCall24)(const void *, QKeyEvent *, int *);
typedef void (*Cuteqdesigner_internal_StyleSheetEditorDialogCall25)(const void *, QFocusEvent *, int *);
typedef void (*Cuteqdesigner_internal_StyleSheetEditorDialogCall26)(const void *, QFocusEvent *, int *);
typedef void (*Cuteqdesigner_internal_StyleSheetEditorDialogCall27)(const void *, QEnterEvent *, int *);
typedef void (*Cuteqdesigner_internal_StyleSheetEditorDialogCall28)(const void *, QEvent *, int *);
typedef void (*Cuteqdesigner_internal_StyleSheetEditorDialogCall29)(const void *, QPaintEvent *, int *);
typedef void (*Cuteqdesigner_internal_StyleSheetEditorDialogCall30)(const void *, QMoveEvent *, int *);
#if QT_CONFIG(tabletevent)
typedef void (*Cuteqdesigner_internal_StyleSheetEditorDialogCall31)(const void *, QTabletEvent *, int *);
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
typedef void (*Cuteqdesigner_internal_StyleSheetEditorDialogCall32)(const void *, QActionEvent *, int *);
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
typedef void (*Cuteqdesigner_internal_StyleSheetEditorDialogCall33)(const void *, QDragEnterEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*Cuteqdesigner_internal_StyleSheetEditorDialogCall34)(const void *, QDragMoveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*Cuteqdesigner_internal_StyleSheetEditorDialogCall35)(const void *, QDragLeaveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*Cuteqdesigner_internal_StyleSheetEditorDialogCall36)(const void *, QDropEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
typedef void (*Cuteqdesigner_internal_StyleSheetEditorDialogCall37)(const void *, QHideEvent *, int *);
typedef bool (*Cuteqdesigner_internal_StyleSheetEditorDialogCall38)(const void *, const QByteArray *, void *, qintptr *, int *);
typedef void (*Cuteqdesigner_internal_StyleSheetEditorDialogCall39)(const void *, QEvent *, int *);
typedef int (*Cuteqdesigner_internal_StyleSheetEditorDialogCall40)(const void *, int, int *);
typedef void (*Cuteqdesigner_internal_StyleSheetEditorDialogCall41)(const void *, QPainter *, int *);
typedef void * (*Cuteqdesigner_internal_StyleSheetEditorDialogCall42)(const void *, QPoint *, int *);
typedef void * (*Cuteqdesigner_internal_StyleSheetEditorDialogCall43)(const void *, int *);
typedef void (*Cuteqdesigner_internal_StyleSheetEditorDialogCall44)(const void *, QInputMethodEvent *, int *);
typedef const QVariant * (*Cuteqdesigner_internal_StyleSheetEditorDialogCall45)(const void *, int, int *);
typedef bool (*Cuteqdesigner_internal_StyleSheetEditorDialogCall46)(const void *, bool, int *);
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_StyleSheetEditorDialogCall47)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_StyleSheetEditorDialogCall48)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_StyleSheetEditorDialogCall49)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_StyleSheetEditorDialogCall50)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_StyleSheetEditorDialogCall51)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class Cuteqdesigner_internal_StyleSheetEditorDialog : public qdesigner_internal::StyleSheetEditorDialog {
public:
  using qdesigner_internal::StyleSheetEditorDialog::StyleSheetEditorDialog;
  void *taken[52] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN7QWidget13keyPressEventEP9QKeyEvent")) {
      taken[0] = call;
      return true;
    }
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZN7QWidget10setVisibleEb")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZNK7QWidget8sizeHintEv")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZNK7QWidget15minimumSizeHintEv")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZN7QDialog4openEv")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZN7QDialog4execEv")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZN7QDialog4doneEi")) {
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

  //  void
  //      qdesigner_internal::StyleSheetEditorDialog::keyPressEvent(QKeyEve
  //      nt *a0)
  void keyPressEvent(QKeyEvent *a0) override {
    if (taken[0]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_StyleSheetEditorDialogCall0 cuteCall = reinterpret_cast<Cuteqdesigner_internal_StyleSheetEditorDialogCall0>(taken[0]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    qdesigner_internal::StyleSheetEditorDialog::keyPressEvent(a0);
  }

#if QT_CONFIG(dialog)
  //  void QDialog::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[1]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_StyleSheetEditorDialogCall1 cuteCall = reinterpret_cast<Cuteqdesigner_internal_StyleSheetEditorDialogCall1>(taken[1]);
      cuteCall(this, visible, &cuteHandled);
      if (cuteHandled) return;
    }
    QDialog::setVisible(visible);
  }
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
  //  QSize QDialog::sizeHint() const
  QSize sizeHint() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_StyleSheetEditorDialogCall2 cuteCall = reinterpret_cast<Cuteqdesigner_internal_StyleSheetEditorDialogCall2>(taken[2]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QDialog::sizeHint();
  }
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
  //  QSize QDialog::minimumSizeHint() const
  QSize minimumSizeHint() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_StyleSheetEditorDialogCall3 cuteCall = reinterpret_cast<Cuteqdesigner_internal_StyleSheetEditorDialogCall3>(taken[3]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QDialog::minimumSizeHint();
  }
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
  //  void QDialog::open()
  void open() override {
    if (taken[4]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_StyleSheetEditorDialogCall4 cuteCall = reinterpret_cast<Cuteqdesigner_internal_StyleSheetEditorDialogCall4>(taken[4]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QDialog::open();
  }
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
  //  int QDialog::exec()
  int exec() override {
    if (taken[5]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_StyleSheetEditorDialogCall5 cuteCall = reinterpret_cast<Cuteqdesigner_internal_StyleSheetEditorDialogCall5>(taken[5]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QDialog::exec();
  }
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
  //  void QDialog::done(int a0)
  void done(int a0) override {
    if (taken[6]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_StyleSheetEditorDialogCall6 cuteCall = reinterpret_cast<Cuteqdesigner_internal_StyleSheetEditorDialogCall6>(taken[6]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QDialog::done(a0);
  }
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
  //  void QDialog::accept()
  void accept() override {
    if (taken[7]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_StyleSheetEditorDialogCall7 cuteCall = reinterpret_cast<Cuteqdesigner_internal_StyleSheetEditorDialogCall7>(taken[7]);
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
      Cuteqdesigner_internal_StyleSheetEditorDialogCall8 cuteCall = reinterpret_cast<Cuteqdesigner_internal_StyleSheetEditorDialogCall8>(taken[8]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QDialog::reject();
  }
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
  //  void QDialog::closeEvent(QCloseEvent *a0)
  void closeEvent(QCloseEvent *a0) override {
    if (taken[9]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_StyleSheetEditorDialogCall9 cuteCall = reinterpret_cast<Cuteqdesigner_internal_StyleSheetEditorDialogCall9>(taken[9]);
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
      Cuteqdesigner_internal_StyleSheetEditorDialogCall10 cuteCall = reinterpret_cast<Cuteqdesigner_internal_StyleSheetEditorDialogCall10>(taken[10]);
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
      Cuteqdesigner_internal_StyleSheetEditorDialogCall11 cuteCall = reinterpret_cast<Cuteqdesigner_internal_StyleSheetEditorDialogCall11>(taken[11]);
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
      Cuteqdesigner_internal_StyleSheetEditorDialogCall12 cuteCall = reinterpret_cast<Cuteqdesigner_internal_StyleSheetEditorDialogCall12>(taken[12]);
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
      Cuteqdesigner_internal_StyleSheetEditorDialogCall13 cuteCall = reinterpret_cast<Cuteqdesigner_internal_StyleSheetEditorDialogCall13>(taken[13]);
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
      Cuteqdesigner_internal_StyleSheetEditorDialogCall14 cuteCall = reinterpret_cast<Cuteqdesigner_internal_StyleSheetEditorDialogCall14>(taken[14]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::devType();
  }

  //  int QWidget::heightForWidth(int a0) const
  int heightForWidth(int a0) const override {
    if (taken[15]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_StyleSheetEditorDialogCall15 cuteCall = reinterpret_cast<Cuteqdesigner_internal_StyleSheetEditorDialogCall15>(taken[15]);
      int cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::heightForWidth(a0);
  }

  //  bool QWidget::hasHeightForWidth() const
  bool hasHeightForWidth() const override {
    if (taken[16]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_StyleSheetEditorDialogCall16 cuteCall = reinterpret_cast<Cuteqdesigner_internal_StyleSheetEditorDialogCall16>(taken[16]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::hasHeightForWidth();
  }

  //  QPaintEngine *QWidget::paintEngine() const
  QPaintEngine *paintEngine() const override {
    if (taken[17]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_StyleSheetEditorDialogCall17 cuteCall = reinterpret_cast<Cuteqdesigner_internal_StyleSheetEditorDialogCall17>(taken[17]);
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
      Cuteqdesigner_internal_StyleSheetEditorDialogCall18 cuteCall = reinterpret_cast<Cuteqdesigner_internal_StyleSheetEditorDialogCall18>(taken[18]);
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
      Cuteqdesigner_internal_StyleSheetEditorDialogCall19 cuteCall = reinterpret_cast<Cuteqdesigner_internal_StyleSheetEditorDialogCall19>(taken[19]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mousePressEvent(event);
  }

  //  void QWidget::mouseReleaseEvent(QMouseEvent *event)
  void mouseReleaseEvent(QMouseEvent *event) override {
    if (taken[20]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_StyleSheetEditorDialogCall20 cuteCall = reinterpret_cast<Cuteqdesigner_internal_StyleSheetEditorDialogCall20>(taken[20]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseReleaseEvent(event);
  }

  //  void QWidget::mouseDoubleClickEvent(QMouseEvent *event)
  void mouseDoubleClickEvent(QMouseEvent *event) override {
    if (taken[21]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_StyleSheetEditorDialogCall21 cuteCall = reinterpret_cast<Cuteqdesigner_internal_StyleSheetEditorDialogCall21>(taken[21]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseDoubleClickEvent(event);
  }

  //  void QWidget::mouseMoveEvent(QMouseEvent *event)
  void mouseMoveEvent(QMouseEvent *event) override {
    if (taken[22]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_StyleSheetEditorDialogCall22 cuteCall = reinterpret_cast<Cuteqdesigner_internal_StyleSheetEditorDialogCall22>(taken[22]);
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
      Cuteqdesigner_internal_StyleSheetEditorDialogCall23 cuteCall = reinterpret_cast<Cuteqdesigner_internal_StyleSheetEditorDialogCall23>(taken[23]);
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
      Cuteqdesigner_internal_StyleSheetEditorDialogCall24 cuteCall = reinterpret_cast<Cuteqdesigner_internal_StyleSheetEditorDialogCall24>(taken[24]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::keyReleaseEvent(event);
  }

  //  void QWidget::focusInEvent(QFocusEvent *event)
  void focusInEvent(QFocusEvent *event) override {
    if (taken[25]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_StyleSheetEditorDialogCall25 cuteCall = reinterpret_cast<Cuteqdesigner_internal_StyleSheetEditorDialogCall25>(taken[25]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusInEvent(event);
  }

  //  void QWidget::focusOutEvent(QFocusEvent *event)
  void focusOutEvent(QFocusEvent *event) override {
    if (taken[26]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_StyleSheetEditorDialogCall26 cuteCall = reinterpret_cast<Cuteqdesigner_internal_StyleSheetEditorDialogCall26>(taken[26]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusOutEvent(event);
  }

  //  void QWidget::enterEvent(QEnterEvent *event)
  void enterEvent(QEnterEvent *event) override {
    if (taken[27]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_StyleSheetEditorDialogCall27 cuteCall = reinterpret_cast<Cuteqdesigner_internal_StyleSheetEditorDialogCall27>(taken[27]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::enterEvent(event);
  }

  //  void QWidget::leaveEvent(QEvent *event)
  void leaveEvent(QEvent *event) override {
    if (taken[28]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_StyleSheetEditorDialogCall28 cuteCall = reinterpret_cast<Cuteqdesigner_internal_StyleSheetEditorDialogCall28>(taken[28]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::leaveEvent(event);
  }

  //  void QWidget::paintEvent(QPaintEvent *event)
  void paintEvent(QPaintEvent *event) override {
    if (taken[29]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_StyleSheetEditorDialogCall29 cuteCall = reinterpret_cast<Cuteqdesigner_internal_StyleSheetEditorDialogCall29>(taken[29]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::paintEvent(event);
  }

  //  void QWidget::moveEvent(QMoveEvent *event)
  void moveEvent(QMoveEvent *event) override {
    if (taken[30]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_StyleSheetEditorDialogCall30 cuteCall = reinterpret_cast<Cuteqdesigner_internal_StyleSheetEditorDialogCall30>(taken[30]);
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
      Cuteqdesigner_internal_StyleSheetEditorDialogCall31 cuteCall = reinterpret_cast<Cuteqdesigner_internal_StyleSheetEditorDialogCall31>(taken[31]);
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
      Cuteqdesigner_internal_StyleSheetEditorDialogCall32 cuteCall = reinterpret_cast<Cuteqdesigner_internal_StyleSheetEditorDialogCall32>(taken[32]);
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
      Cuteqdesigner_internal_StyleSheetEditorDialogCall33 cuteCall = reinterpret_cast<Cuteqdesigner_internal_StyleSheetEditorDialogCall33>(taken[33]);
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
      Cuteqdesigner_internal_StyleSheetEditorDialogCall34 cuteCall = reinterpret_cast<Cuteqdesigner_internal_StyleSheetEditorDialogCall34>(taken[34]);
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
      Cuteqdesigner_internal_StyleSheetEditorDialogCall35 cuteCall = reinterpret_cast<Cuteqdesigner_internal_StyleSheetEditorDialogCall35>(taken[35]);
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
      Cuteqdesigner_internal_StyleSheetEditorDialogCall36 cuteCall = reinterpret_cast<Cuteqdesigner_internal_StyleSheetEditorDialogCall36>(taken[36]);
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
      Cuteqdesigner_internal_StyleSheetEditorDialogCall37 cuteCall = reinterpret_cast<Cuteqdesigner_internal_StyleSheetEditorDialogCall37>(taken[37]);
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
      Cuteqdesigner_internal_StyleSheetEditorDialogCall38 cuteCall = reinterpret_cast<Cuteqdesigner_internal_StyleSheetEditorDialogCall38>(taken[38]);
      bool cuteGiven = cuteCall(this, &eventType, message, result, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::nativeEvent(eventType, message, result);
  }

  //  void QWidget::changeEvent(QEvent *a0)
  void changeEvent(QEvent *a0) override {
    if (taken[39]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_StyleSheetEditorDialogCall39 cuteCall = reinterpret_cast<Cuteqdesigner_internal_StyleSheetEditorDialogCall39>(taken[39]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::changeEvent(a0);
  }

  //  int QWidget::metric(PaintDeviceMetric a0) const
  int metric(QPaintDevice::PaintDeviceMetric a0) const override {
    if (taken[40]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_StyleSheetEditorDialogCall40 cuteCall = reinterpret_cast<Cuteqdesigner_internal_StyleSheetEditorDialogCall40>(taken[40]);
      int cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::metric(a0);
  }

  //  void QWidget::initPainter(QPainter *painter) const
  void initPainter(QPainter *painter) const override {
    if (taken[41]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_StyleSheetEditorDialogCall41 cuteCall = reinterpret_cast<Cuteqdesigner_internal_StyleSheetEditorDialogCall41>(taken[41]);
      cuteCall(this, painter, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::initPainter(painter);
  }

  //  QPaintDevice *QWidget::redirected(QPoint *offset) const
  QPaintDevice *redirected(QPoint *offset) const override {
    if (taken[42]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_StyleSheetEditorDialogCall42 cuteCall = reinterpret_cast<Cuteqdesigner_internal_StyleSheetEditorDialogCall42>(taken[42]);
      void * cuteGiven = cuteCall(this, offset, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintDevice *>(cuteGiven);
    }
    return QWidget::redirected(offset);
  }

  //  QPainter *QWidget::sharedPainter() const
  QPainter *sharedPainter() const override {
    if (taken[43]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_StyleSheetEditorDialogCall43 cuteCall = reinterpret_cast<Cuteqdesigner_internal_StyleSheetEditorDialogCall43>(taken[43]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPainter *>(cuteGiven);
    }
    return QWidget::sharedPainter();
  }

  //  void QWidget::inputMethodEvent(QInputMethodEvent *a0)
  void inputMethodEvent(QInputMethodEvent *a0) override {
    if (taken[44]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_StyleSheetEditorDialogCall44 cuteCall = reinterpret_cast<Cuteqdesigner_internal_StyleSheetEditorDialogCall44>(taken[44]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::inputMethodEvent(a0);
  }

  //  QVariant QWidget::inputMethodQuery(Qt::InputMethodQuery a0) const
  QVariant inputMethodQuery(Qt::InputMethodQuery a0) const override {
    if (taken[45]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_StyleSheetEditorDialogCall45 cuteCall = reinterpret_cast<Cuteqdesigner_internal_StyleSheetEditorDialogCall45>(taken[45]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::inputMethodQuery(a0);
  }

  //  bool QWidget::focusNextPrevChild(bool next)
  bool focusNextPrevChild(bool next) override {
    if (taken[46]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_StyleSheetEditorDialogCall46 cuteCall = reinterpret_cast<Cuteqdesigner_internal_StyleSheetEditorDialogCall46>(taken[46]);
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
      Cuteqdesigner_internal_StyleSheetEditorDialogCall47 cuteCall = reinterpret_cast<Cuteqdesigner_internal_StyleSheetEditorDialogCall47>(taken[47]);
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
      Cuteqdesigner_internal_StyleSheetEditorDialogCall48 cuteCall = reinterpret_cast<Cuteqdesigner_internal_StyleSheetEditorDialogCall48>(taken[48]);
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
      Cuteqdesigner_internal_StyleSheetEditorDialogCall49 cuteCall = reinterpret_cast<Cuteqdesigner_internal_StyleSheetEditorDialogCall49>(taken[49]);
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
      Cuteqdesigner_internal_StyleSheetEditorDialogCall50 cuteCall = reinterpret_cast<Cuteqdesigner_internal_StyleSheetEditorDialogCall50>(taken[50]);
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
      Cuteqdesigner_internal_StyleSheetEditorDialogCall51 cuteCall = reinterpret_cast<Cuteqdesigner_internal_StyleSheetEditorDialogCall51>(taken[51]);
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
    return cuteClassMeta ? cuteClassMeta : qdesigner_internal::StyleSheetEditorDialog::metaObject();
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
    return qdesigner_internal::StyleSheetEditorDialog::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject
//      *qdesigner_internal::StyleSheetEditorDialog::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK18qdesigner_internal22StyleSheetEditorDialog10metaObjectEv(
    const qdesigner_internal::StyleSheetEditorDialog *self) {
  return self->metaObject();
}

//  void *qdesigner_internal::StyleSheetEditorDialog::qt_metacast(const char
//      *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN18qdesigner_internal22StyleSheetEditorDialog11qt_metacastEPKc(
    qdesigner_internal::StyleSheetEditorDialog *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int
//      qdesigner_internal::StyleSheetEditorDialog::qt_metacall(QMetaObject::
//      Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN18qdesigner_internal22StyleSheetEditorDialog11qt_metacallEN11QMetaObject4CallEiPPv(
    qdesigner_internal::StyleSheetEditorDialog *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString qdesigner_internal::StyleSheetEditorDialog::tr(const char *s,
//      const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18qdesigner_internal22StyleSheetEditorDialog2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(
      qdesigner_internal::StyleSheetEditorDialog::tr(
          s,
          c,
          n));
}

//  qdesigner_internal::StyleSheetEditorDialog::StyleSheetEditorDialog(QDesig
//      nerFormEditorInterface *core, QWidget *parent, Mode mode)
extern "C" Q_DECL_EXPORT
qdesigner_internal::StyleSheetEditorDialog *ritual_ZN18qdesigner_internal22StyleSheetEditorDialogC1EP28QDesignerFormEditorInterfaceP7QWidgetNS0_4ModeE(
    QDesignerFormEditorInterface *core,
    QWidget *parent,
    qdesigner_internal::StyleSheetEditorDialog::Mode mode) {
  return new Cuteqdesigner_internal_StyleSheetEditorDialog(
      core,
      parent,
      mode);
}

//  qdesigner_internal::StyleSheetEditorDialog::~StyleSheetEditorDialog()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal22StyleSheetEditorDialogD1Ev(
    qdesigner_internal::StyleSheetEditorDialog *self) {
  delete self;
}

//  QString qdesigner_internal::StyleSheetEditorDialog::text() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18qdesigner_internal22StyleSheetEditorDialog4textEv(
    const qdesigner_internal::StyleSheetEditorDialog *self) {
  return new QString(self->text());
}

//  void qdesigner_internal::StyleSheetEditorDialog::setText(const QString
//      &t)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal22StyleSheetEditorDialog7setTextERK7QString(
    qdesigner_internal::StyleSheetEditorDialog *self,
    const QString *t) {
  self->setText(*t);
}

//  bool qdesigner_internal::StyleSheetEditorDialog::isStyleSheetValid(const
//      QString &styleSheet)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18qdesigner_internal22StyleSheetEditorDialog17isStyleSheetValidERK7QString(
    const QString *styleSheet) {
  return qdesigner_internal::StyleSheetEditorDialog::isStyleSheetValid(
      *styleSheet);
}

//  void qdesigner_internal::StyleSheetEditorDialog::validateStyleSheet()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal22StyleSheetEditorDialog18validateStyleSheetEv(
    qdesigner_internal::StyleSheetEditorDialog *self) {
  self->validateStyleSheet();
}

//  void qdesigner_internal::StyleSheetEditorDialog::slotContextMenuRequested
//      (const QPoint &pos)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal22StyleSheetEditorDialog24slotContextMenuRequestedERK6QPoint(
    qdesigner_internal::StyleSheetEditorDialog *self,
    const QPoint *pos) {
  self->slotContextMenuRequested(*pos);
}

//  void qdesigner_internal::StyleSheetEditorDialog::slotAddResource(const
//      QString &property)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal22StyleSheetEditorDialog15slotAddResourceERK7QString(
    qdesigner_internal::StyleSheetEditorDialog *self,
    const QString *property) {
  self->slotAddResource(*property);
}

//  void qdesigner_internal::StyleSheetEditorDialog::slotAddGradient(const
//      QString &property)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal22StyleSheetEditorDialog15slotAddGradientERK7QString(
    qdesigner_internal::StyleSheetEditorDialog *self,
    const QString *property) {
  self->slotAddGradient(*property);
}

//  void qdesigner_internal::StyleSheetEditorDialog::slotAddColor(const
//      QString &property)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal22StyleSheetEditorDialog12slotAddColorERK7QString(
    qdesigner_internal::StyleSheetEditorDialog *self,
    const QString *property) {
  self->slotAddColor(*property);
}

//  void qdesigner_internal::StyleSheetEditorDialog::slotAddFont()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal22StyleSheetEditorDialog11slotAddFontEv(
    qdesigner_internal::StyleSheetEditorDialog *self) {
  self->slotAddFont();
}

//  void qdesigner_internal::StyleSheetEditorDialog::slotRequestHelp()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal22StyleSheetEditorDialog15slotRequestHelpEv(
    qdesigner_internal::StyleSheetEditorDialog *self) {
  self->slotRequestHelp();
}

//  void qdesigner_internal::StyleSheetEditorDialog::keyPressEvent(QKeyEvent
//      *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal22StyleSheetEditorDialog13keyPressEventEP9QKeyEvent(
    qdesigner_internal::StyleSheetEditorDialog *self,
    QKeyEvent *a0) {
  self->keyPressEvent(a0);
}

//  QDialogButtonBox *qdesigner_internal::StyleSheetEditorDialog::buttonBox()
//      const
extern "C" Q_DECL_EXPORT
QDialogButtonBox *ritual_ZNK18qdesigner_internal22StyleSheetEditorDialog9buttonBoxEv(
    const qdesigner_internal::StyleSheetEditorDialog *self) {
  return self->buttonBox();
}

//  void qdesigner_internal::StyleSheetEditorDialog::setOkButtonEnabled(bool
//      v)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal22StyleSheetEditorDialog18setOkButtonEnabledEb(
    qdesigner_internal::StyleSheetEditorDialog *self,
    bool v) {
  self->setOkButtonEnabled(v);
}

//  void qdesigner_internal::StyleSheetEditorDialog::insertCssProperty(const
//      QString &name, const QString &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal22StyleSheetEditorDialog17insertCssPropertyERK7QStringS3_(
    qdesigner_internal::StyleSheetEditorDialog *self,
    const QString *name,
    const QString *value) {
  self->insertCssProperty(*name, *value);
}

//  a Python function taken by a
//      Cuteqdesigner_internal_StyleSheetEditorDialog, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_qdesigner_internal_StyleSheetEditorDialog(
    qdesigner_internal::StyleSheetEditorDialog *self,
    const char *key,
    void *call) {
  return static_cast<Cuteqdesigner_internal_StyleSheetEditorDialog *>(self)->take(key, call);
}

//  the method list moc wrote for qdesigner_internal::StyleSheetEditorDialog,
//      for the extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_qdesigner_internal_StyleSheetEditorDialog() {
  return &qdesigner_internal::StyleSheetEditorDialog::staticMetaObject;
}

//  void qdesigner_internal::StyleSheetEditorDialog::keyPressEvent(QKeyEvent
//      *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal22StyleSheetEditorDialog13keyPressEventEP9QKeyEvent(
    qdesigner_internal::StyleSheetEditorDialog *self,
    QKeyEvent *a0) {
  static_cast<Ownqdesigner_internal_StyleSheetEditorDialog *>(self)->Ownqdesigner_internal_StyleSheetEditorDialog::keyPressEvent(
      a0);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QDialogButtonBox *
//      qdesigner_internal::StyleSheetEditorDialog::m_buttonBox
extern "C" Q_DECL_EXPORT
QDialogButtonBox *ritual_get_18qdesigner_internal22StyleSheetEditorDialog11m_buttonBox(
    qdesigner_internal::StyleSheetEditorDialog *self) {
  return self->m_buttonBox;
}

//  writes the data member QDialogButtonBox *
//      qdesigner_internal::StyleSheetEditorDialog::m_buttonBox
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal22StyleSheetEditorDialog11m_buttonBox(
    qdesigner_internal::StyleSheetEditorDialog *self,
    QDialogButtonBox *value) {
  self->m_buttonBox = value;
}

//  reads the data member StyleSheetEditor *
//      qdesigner_internal::StyleSheetEditorDialog::m_editor
extern "C" Q_DECL_EXPORT
qdesigner_internal::StyleSheetEditor *ritual_get_18qdesigner_internal22StyleSheetEditorDialog8m_editor(
    qdesigner_internal::StyleSheetEditorDialog *self) {
  return self->m_editor;
}

//  writes the data member StyleSheetEditor *
//      qdesigner_internal::StyleSheetEditorDialog::m_editor
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal22StyleSheetEditorDialog8m_editor(
    qdesigner_internal::StyleSheetEditorDialog *self,
    qdesigner_internal::StyleSheetEditor *value) {
  self->m_editor = value;
}

//  reads the data member TextEditFindWidget *
//      qdesigner_internal::StyleSheetEditorDialog::m_findWidget
extern "C" Q_DECL_EXPORT
TextEditFindWidget *ritual_get_18qdesigner_internal22StyleSheetEditorDialog12m_findWidget(
    qdesigner_internal::StyleSheetEditorDialog *self) {
  return self->m_findWidget;
}

//  writes the data member TextEditFindWidget *
//      qdesigner_internal::StyleSheetEditorDialog::m_findWidget
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal22StyleSheetEditorDialog12m_findWidget(
    qdesigner_internal::StyleSheetEditorDialog *self,
    TextEditFindWidget *value) {
  self->m_findWidget = value;
}

//  reads the data member QLabel *
//      qdesigner_internal::StyleSheetEditorDialog::m_validityLabel
extern "C" Q_DECL_EXPORT
QLabel *ritual_get_18qdesigner_internal22StyleSheetEditorDialog15m_validityLabel(
    qdesigner_internal::StyleSheetEditorDialog *self) {
  return self->m_validityLabel;
}

//  writes the data member QLabel *
//      qdesigner_internal::StyleSheetEditorDialog::m_validityLabel
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal22StyleSheetEditorDialog15m_validityLabel(
    qdesigner_internal::StyleSheetEditorDialog *self,
    QLabel *value) {
  self->m_validityLabel = value;
}

//  reads the data member QDesignerFormEditorInterface *
//      qdesigner_internal::StyleSheetEditorDialog::m_core
extern "C" Q_DECL_EXPORT
QDesignerFormEditorInterface *ritual_get_18qdesigner_internal22StyleSheetEditorDialog6m_core(
    qdesigner_internal::StyleSheetEditorDialog *self) {
  return self->m_core;
}

//  writes the data member QDesignerFormEditorInterface *
//      qdesigner_internal::StyleSheetEditorDialog::m_core
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal22StyleSheetEditorDialog6m_core(
    qdesigner_internal::StyleSheetEditorDialog *self,
    QDesignerFormEditorInterface *value) {
  self->m_core = value;
}

//  reads the data member QAction *
//      qdesigner_internal::StyleSheetEditorDialog::m_addResourceAction
extern "C" Q_DECL_EXPORT
QAction *ritual_get_18qdesigner_internal22StyleSheetEditorDialog19m_addResourceAction(
    qdesigner_internal::StyleSheetEditorDialog *self) {
  return self->m_addResourceAction;
}

//  writes the data member QAction *
//      qdesigner_internal::StyleSheetEditorDialog::m_addResourceAction
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal22StyleSheetEditorDialog19m_addResourceAction(
    qdesigner_internal::StyleSheetEditorDialog *self,
    QAction *value) {
  self->m_addResourceAction = value;
}

//  reads the data member QAction *
//      qdesigner_internal::StyleSheetEditorDialog::m_addGradientAction
extern "C" Q_DECL_EXPORT
QAction *ritual_get_18qdesigner_internal22StyleSheetEditorDialog19m_addGradientAction(
    qdesigner_internal::StyleSheetEditorDialog *self) {
  return self->m_addGradientAction;
}

//  writes the data member QAction *
//      qdesigner_internal::StyleSheetEditorDialog::m_addGradientAction
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal22StyleSheetEditorDialog19m_addGradientAction(
    qdesigner_internal::StyleSheetEditorDialog *self,
    QAction *value) {
  self->m_addGradientAction = value;
}

//  reads the data member QAction *
//      qdesigner_internal::StyleSheetEditorDialog::m_addColorAction
extern "C" Q_DECL_EXPORT
QAction *ritual_get_18qdesigner_internal22StyleSheetEditorDialog16m_addColorAction(
    qdesigner_internal::StyleSheetEditorDialog *self) {
  return self->m_addColorAction;
}

//  writes the data member QAction *
//      qdesigner_internal::StyleSheetEditorDialog::m_addColorAction
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal22StyleSheetEditorDialog16m_addColorAction(
    qdesigner_internal::StyleSheetEditorDialog *self,
    QAction *value) {
  self->m_addColorAction = value;
}

//  reads the data member QAction *
//      qdesigner_internal::StyleSheetEditorDialog::m_addFontAction
extern "C" Q_DECL_EXPORT
QAction *ritual_get_18qdesigner_internal22StyleSheetEditorDialog15m_addFontAction(
    qdesigner_internal::StyleSheetEditorDialog *self) {
  return self->m_addFontAction;
}

//  writes the data member QAction *
//      qdesigner_internal::StyleSheetEditorDialog::m_addFontAction
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal22StyleSheetEditorDialog15m_addFontAction(
    qdesigner_internal::StyleSheetEditorDialog *self,
    QAction *value) {
  self->m_addFontAction = value;
}

//  reads the data member QAction *
//      qdesigner_internal::StyleSheetEditorDialog::m_findAction
extern "C" Q_DECL_EXPORT
QAction *ritual_get_18qdesigner_internal22StyleSheetEditorDialog12m_findAction(
    qdesigner_internal::StyleSheetEditorDialog *self) {
  return self->m_findAction;
}

//  writes the data member QAction *
//      qdesigner_internal::StyleSheetEditorDialog::m_findAction
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal22StyleSheetEditorDialog12m_findAction(
    qdesigner_internal::StyleSheetEditorDialog *self,
    QAction *value) {
  self->m_findAction = value;
}
