//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/richtexteditor_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtGui/qtguiglobal.h>
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/richtexteditor_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtGui/qfont.h>
#include <QtCore/qsize.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A qdesigner_internal::RichTextEditorDialog that Python can take functions over in. Every qdesigner_internal::RichTextEditorDialog
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(dialog)
typedef void (*Cuteqdesigner_internal_RichTextEditorDialogCall0)(const void *, bool, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef const QSize * (*Cuteqdesigner_internal_RichTextEditorDialogCall1)(const void *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef const QSize * (*Cuteqdesigner_internal_RichTextEditorDialogCall2)(const void *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef void (*Cuteqdesigner_internal_RichTextEditorDialogCall3)(const void *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef int (*Cuteqdesigner_internal_RichTextEditorDialogCall4)(const void *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef void (*Cuteqdesigner_internal_RichTextEditorDialogCall5)(const void *, int, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef void (*Cuteqdesigner_internal_RichTextEditorDialogCall6)(const void *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef void (*Cuteqdesigner_internal_RichTextEditorDialogCall7)(const void *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef void (*Cuteqdesigner_internal_RichTextEditorDialogCall8)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef void (*Cuteqdesigner_internal_RichTextEditorDialogCall9)(const void *, QCloseEvent *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef void (*Cuteqdesigner_internal_RichTextEditorDialogCall10)(const void *, QShowEvent *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef void (*Cuteqdesigner_internal_RichTextEditorDialogCall11)(const void *, QResizeEvent *, int *);
#endif  // QT_CONFIG(dialog)
#if !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(dialog)
typedef void (*Cuteqdesigner_internal_RichTextEditorDialogCall12)(const void *, QContextMenuEvent *, int *);
#endif  // QT_CONFIG(dialog)
#endif  // !defined(QT_NO_CONTEXTMENU)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(dialog)
typedef bool (*Cuteqdesigner_internal_RichTextEditorDialogCall13)(const void *, QObject *, QEvent *, int *);
#endif  // QT_CONFIG(dialog)
#endif  // !defined(QT_NO_QOBJECT)
typedef int (*Cuteqdesigner_internal_RichTextEditorDialogCall14)(const void *, int *);
typedef int (*Cuteqdesigner_internal_RichTextEditorDialogCall15)(const void *, int, int *);
typedef bool (*Cuteqdesigner_internal_RichTextEditorDialogCall16)(const void *, int *);
typedef void * (*Cuteqdesigner_internal_RichTextEditorDialogCall17)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*Cuteqdesigner_internal_RichTextEditorDialogCall18)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_RichTextEditorDialogCall19)(const void *, QMouseEvent *, int *);
typedef void (*Cuteqdesigner_internal_RichTextEditorDialogCall20)(const void *, QMouseEvent *, int *);
typedef void (*Cuteqdesigner_internal_RichTextEditorDialogCall21)(const void *, QMouseEvent *, int *);
typedef void (*Cuteqdesigner_internal_RichTextEditorDialogCall22)(const void *, QMouseEvent *, int *);
#if QT_CONFIG(wheelevent)
typedef void (*Cuteqdesigner_internal_RichTextEditorDialogCall23)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(wheelevent)
typedef void (*Cuteqdesigner_internal_RichTextEditorDialogCall24)(const void *, QKeyEvent *, int *);
typedef void (*Cuteqdesigner_internal_RichTextEditorDialogCall25)(const void *, QFocusEvent *, int *);
typedef void (*Cuteqdesigner_internal_RichTextEditorDialogCall26)(const void *, QFocusEvent *, int *);
typedef void (*Cuteqdesigner_internal_RichTextEditorDialogCall27)(const void *, QEnterEvent *, int *);
typedef void (*Cuteqdesigner_internal_RichTextEditorDialogCall28)(const void *, QEvent *, int *);
typedef void (*Cuteqdesigner_internal_RichTextEditorDialogCall29)(const void *, QPaintEvent *, int *);
typedef void (*Cuteqdesigner_internal_RichTextEditorDialogCall30)(const void *, QMoveEvent *, int *);
#if QT_CONFIG(tabletevent)
typedef void (*Cuteqdesigner_internal_RichTextEditorDialogCall31)(const void *, QTabletEvent *, int *);
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
typedef void (*Cuteqdesigner_internal_RichTextEditorDialogCall32)(const void *, QActionEvent *, int *);
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
typedef void (*Cuteqdesigner_internal_RichTextEditorDialogCall33)(const void *, QDragEnterEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*Cuteqdesigner_internal_RichTextEditorDialogCall34)(const void *, QDragMoveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*Cuteqdesigner_internal_RichTextEditorDialogCall35)(const void *, QDragLeaveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*Cuteqdesigner_internal_RichTextEditorDialogCall36)(const void *, QDropEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
typedef void (*Cuteqdesigner_internal_RichTextEditorDialogCall37)(const void *, QHideEvent *, int *);
typedef bool (*Cuteqdesigner_internal_RichTextEditorDialogCall38)(const void *, const QByteArray *, void *, qintptr *, int *);
typedef void (*Cuteqdesigner_internal_RichTextEditorDialogCall39)(const void *, QEvent *, int *);
typedef int (*Cuteqdesigner_internal_RichTextEditorDialogCall40)(const void *, int, int *);
typedef void (*Cuteqdesigner_internal_RichTextEditorDialogCall41)(const void *, QPainter *, int *);
typedef void * (*Cuteqdesigner_internal_RichTextEditorDialogCall42)(const void *, QPoint *, int *);
typedef void * (*Cuteqdesigner_internal_RichTextEditorDialogCall43)(const void *, int *);
typedef void (*Cuteqdesigner_internal_RichTextEditorDialogCall44)(const void *, QInputMethodEvent *, int *);
typedef const QVariant * (*Cuteqdesigner_internal_RichTextEditorDialogCall45)(const void *, int, int *);
typedef bool (*Cuteqdesigner_internal_RichTextEditorDialogCall46)(const void *, bool, int *);
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_RichTextEditorDialogCall47)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_RichTextEditorDialogCall48)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_RichTextEditorDialogCall49)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_RichTextEditorDialogCall50)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_RichTextEditorDialogCall51)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class Cuteqdesigner_internal_RichTextEditorDialog : public qdesigner_internal::RichTextEditorDialog {
public:
  using qdesigner_internal::RichTextEditorDialog::RichTextEditorDialog;
  void *taken[52] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZN7QWidget10setVisibleEb")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZNK7QWidget8sizeHintEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZNK7QWidget15minimumSizeHintEv")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZN7QDialog4openEv")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZN7QDialog4execEv")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZN7QDialog4doneEi")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZN7QDialog6acceptEv")) {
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
  //  void QDialog::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[0]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_RichTextEditorDialogCall0 cuteCall = reinterpret_cast<Cuteqdesigner_internal_RichTextEditorDialogCall0>(taken[0]);
      cuteCall(this, visible, &cuteHandled);
      if (cuteHandled) return;
    }
    QDialog::setVisible(visible);
  }
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
  //  QSize QDialog::sizeHint() const
  QSize sizeHint() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_RichTextEditorDialogCall1 cuteCall = reinterpret_cast<Cuteqdesigner_internal_RichTextEditorDialogCall1>(taken[1]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QDialog::sizeHint();
  }
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
  //  QSize QDialog::minimumSizeHint() const
  QSize minimumSizeHint() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_RichTextEditorDialogCall2 cuteCall = reinterpret_cast<Cuteqdesigner_internal_RichTextEditorDialogCall2>(taken[2]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QDialog::minimumSizeHint();
  }
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
  //  void QDialog::open()
  void open() override {
    if (taken[3]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_RichTextEditorDialogCall3 cuteCall = reinterpret_cast<Cuteqdesigner_internal_RichTextEditorDialogCall3>(taken[3]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QDialog::open();
  }
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
  //  int QDialog::exec()
  int exec() override {
    if (taken[4]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_RichTextEditorDialogCall4 cuteCall = reinterpret_cast<Cuteqdesigner_internal_RichTextEditorDialogCall4>(taken[4]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QDialog::exec();
  }
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
  //  void QDialog::done(int a0)
  void done(int a0) override {
    if (taken[5]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_RichTextEditorDialogCall5 cuteCall = reinterpret_cast<Cuteqdesigner_internal_RichTextEditorDialogCall5>(taken[5]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QDialog::done(a0);
  }
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
  //  void QDialog::accept()
  void accept() override {
    if (taken[6]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_RichTextEditorDialogCall6 cuteCall = reinterpret_cast<Cuteqdesigner_internal_RichTextEditorDialogCall6>(taken[6]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QDialog::accept();
  }
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
  //  void QDialog::reject()
  void reject() override {
    if (taken[7]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_RichTextEditorDialogCall7 cuteCall = reinterpret_cast<Cuteqdesigner_internal_RichTextEditorDialogCall7>(taken[7]);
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
      Cuteqdesigner_internal_RichTextEditorDialogCall8 cuteCall = reinterpret_cast<Cuteqdesigner_internal_RichTextEditorDialogCall8>(taken[8]);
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
      Cuteqdesigner_internal_RichTextEditorDialogCall9 cuteCall = reinterpret_cast<Cuteqdesigner_internal_RichTextEditorDialogCall9>(taken[9]);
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
      Cuteqdesigner_internal_RichTextEditorDialogCall10 cuteCall = reinterpret_cast<Cuteqdesigner_internal_RichTextEditorDialogCall10>(taken[10]);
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
      Cuteqdesigner_internal_RichTextEditorDialogCall11 cuteCall = reinterpret_cast<Cuteqdesigner_internal_RichTextEditorDialogCall11>(taken[11]);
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
      Cuteqdesigner_internal_RichTextEditorDialogCall12 cuteCall = reinterpret_cast<Cuteqdesigner_internal_RichTextEditorDialogCall12>(taken[12]);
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
      Cuteqdesigner_internal_RichTextEditorDialogCall13 cuteCall = reinterpret_cast<Cuteqdesigner_internal_RichTextEditorDialogCall13>(taken[13]);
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
      Cuteqdesigner_internal_RichTextEditorDialogCall14 cuteCall = reinterpret_cast<Cuteqdesigner_internal_RichTextEditorDialogCall14>(taken[14]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::devType();
  }

  //  int QWidget::heightForWidth(int a0) const
  int heightForWidth(int a0) const override {
    if (taken[15]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_RichTextEditorDialogCall15 cuteCall = reinterpret_cast<Cuteqdesigner_internal_RichTextEditorDialogCall15>(taken[15]);
      int cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::heightForWidth(a0);
  }

  //  bool QWidget::hasHeightForWidth() const
  bool hasHeightForWidth() const override {
    if (taken[16]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_RichTextEditorDialogCall16 cuteCall = reinterpret_cast<Cuteqdesigner_internal_RichTextEditorDialogCall16>(taken[16]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::hasHeightForWidth();
  }

  //  QPaintEngine *QWidget::paintEngine() const
  QPaintEngine *paintEngine() const override {
    if (taken[17]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_RichTextEditorDialogCall17 cuteCall = reinterpret_cast<Cuteqdesigner_internal_RichTextEditorDialogCall17>(taken[17]);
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
      Cuteqdesigner_internal_RichTextEditorDialogCall18 cuteCall = reinterpret_cast<Cuteqdesigner_internal_RichTextEditorDialogCall18>(taken[18]);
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
      Cuteqdesigner_internal_RichTextEditorDialogCall19 cuteCall = reinterpret_cast<Cuteqdesigner_internal_RichTextEditorDialogCall19>(taken[19]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mousePressEvent(event);
  }

  //  void QWidget::mouseReleaseEvent(QMouseEvent *event)
  void mouseReleaseEvent(QMouseEvent *event) override {
    if (taken[20]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_RichTextEditorDialogCall20 cuteCall = reinterpret_cast<Cuteqdesigner_internal_RichTextEditorDialogCall20>(taken[20]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseReleaseEvent(event);
  }

  //  void QWidget::mouseDoubleClickEvent(QMouseEvent *event)
  void mouseDoubleClickEvent(QMouseEvent *event) override {
    if (taken[21]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_RichTextEditorDialogCall21 cuteCall = reinterpret_cast<Cuteqdesigner_internal_RichTextEditorDialogCall21>(taken[21]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseDoubleClickEvent(event);
  }

  //  void QWidget::mouseMoveEvent(QMouseEvent *event)
  void mouseMoveEvent(QMouseEvent *event) override {
    if (taken[22]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_RichTextEditorDialogCall22 cuteCall = reinterpret_cast<Cuteqdesigner_internal_RichTextEditorDialogCall22>(taken[22]);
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
      Cuteqdesigner_internal_RichTextEditorDialogCall23 cuteCall = reinterpret_cast<Cuteqdesigner_internal_RichTextEditorDialogCall23>(taken[23]);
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
      Cuteqdesigner_internal_RichTextEditorDialogCall24 cuteCall = reinterpret_cast<Cuteqdesigner_internal_RichTextEditorDialogCall24>(taken[24]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::keyReleaseEvent(event);
  }

  //  void QWidget::focusInEvent(QFocusEvent *event)
  void focusInEvent(QFocusEvent *event) override {
    if (taken[25]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_RichTextEditorDialogCall25 cuteCall = reinterpret_cast<Cuteqdesigner_internal_RichTextEditorDialogCall25>(taken[25]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusInEvent(event);
  }

  //  void QWidget::focusOutEvent(QFocusEvent *event)
  void focusOutEvent(QFocusEvent *event) override {
    if (taken[26]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_RichTextEditorDialogCall26 cuteCall = reinterpret_cast<Cuteqdesigner_internal_RichTextEditorDialogCall26>(taken[26]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusOutEvent(event);
  }

  //  void QWidget::enterEvent(QEnterEvent *event)
  void enterEvent(QEnterEvent *event) override {
    if (taken[27]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_RichTextEditorDialogCall27 cuteCall = reinterpret_cast<Cuteqdesigner_internal_RichTextEditorDialogCall27>(taken[27]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::enterEvent(event);
  }

  //  void QWidget::leaveEvent(QEvent *event)
  void leaveEvent(QEvent *event) override {
    if (taken[28]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_RichTextEditorDialogCall28 cuteCall = reinterpret_cast<Cuteqdesigner_internal_RichTextEditorDialogCall28>(taken[28]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::leaveEvent(event);
  }

  //  void QWidget::paintEvent(QPaintEvent *event)
  void paintEvent(QPaintEvent *event) override {
    if (taken[29]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_RichTextEditorDialogCall29 cuteCall = reinterpret_cast<Cuteqdesigner_internal_RichTextEditorDialogCall29>(taken[29]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::paintEvent(event);
  }

  //  void QWidget::moveEvent(QMoveEvent *event)
  void moveEvent(QMoveEvent *event) override {
    if (taken[30]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_RichTextEditorDialogCall30 cuteCall = reinterpret_cast<Cuteqdesigner_internal_RichTextEditorDialogCall30>(taken[30]);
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
      Cuteqdesigner_internal_RichTextEditorDialogCall31 cuteCall = reinterpret_cast<Cuteqdesigner_internal_RichTextEditorDialogCall31>(taken[31]);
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
      Cuteqdesigner_internal_RichTextEditorDialogCall32 cuteCall = reinterpret_cast<Cuteqdesigner_internal_RichTextEditorDialogCall32>(taken[32]);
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
      Cuteqdesigner_internal_RichTextEditorDialogCall33 cuteCall = reinterpret_cast<Cuteqdesigner_internal_RichTextEditorDialogCall33>(taken[33]);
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
      Cuteqdesigner_internal_RichTextEditorDialogCall34 cuteCall = reinterpret_cast<Cuteqdesigner_internal_RichTextEditorDialogCall34>(taken[34]);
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
      Cuteqdesigner_internal_RichTextEditorDialogCall35 cuteCall = reinterpret_cast<Cuteqdesigner_internal_RichTextEditorDialogCall35>(taken[35]);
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
      Cuteqdesigner_internal_RichTextEditorDialogCall36 cuteCall = reinterpret_cast<Cuteqdesigner_internal_RichTextEditorDialogCall36>(taken[36]);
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
      Cuteqdesigner_internal_RichTextEditorDialogCall37 cuteCall = reinterpret_cast<Cuteqdesigner_internal_RichTextEditorDialogCall37>(taken[37]);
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
      Cuteqdesigner_internal_RichTextEditorDialogCall38 cuteCall = reinterpret_cast<Cuteqdesigner_internal_RichTextEditorDialogCall38>(taken[38]);
      bool cuteGiven = cuteCall(this, &eventType, message, result, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::nativeEvent(eventType, message, result);
  }

  //  void QWidget::changeEvent(QEvent *a0)
  void changeEvent(QEvent *a0) override {
    if (taken[39]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_RichTextEditorDialogCall39 cuteCall = reinterpret_cast<Cuteqdesigner_internal_RichTextEditorDialogCall39>(taken[39]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::changeEvent(a0);
  }

  //  int QWidget::metric(PaintDeviceMetric a0) const
  int metric(QPaintDevice::PaintDeviceMetric a0) const override {
    if (taken[40]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_RichTextEditorDialogCall40 cuteCall = reinterpret_cast<Cuteqdesigner_internal_RichTextEditorDialogCall40>(taken[40]);
      int cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::metric(a0);
  }

  //  void QWidget::initPainter(QPainter *painter) const
  void initPainter(QPainter *painter) const override {
    if (taken[41]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_RichTextEditorDialogCall41 cuteCall = reinterpret_cast<Cuteqdesigner_internal_RichTextEditorDialogCall41>(taken[41]);
      cuteCall(this, painter, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::initPainter(painter);
  }

  //  QPaintDevice *QWidget::redirected(QPoint *offset) const
  QPaintDevice *redirected(QPoint *offset) const override {
    if (taken[42]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_RichTextEditorDialogCall42 cuteCall = reinterpret_cast<Cuteqdesigner_internal_RichTextEditorDialogCall42>(taken[42]);
      void * cuteGiven = cuteCall(this, offset, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintDevice *>(cuteGiven);
    }
    return QWidget::redirected(offset);
  }

  //  QPainter *QWidget::sharedPainter() const
  QPainter *sharedPainter() const override {
    if (taken[43]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_RichTextEditorDialogCall43 cuteCall = reinterpret_cast<Cuteqdesigner_internal_RichTextEditorDialogCall43>(taken[43]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPainter *>(cuteGiven);
    }
    return QWidget::sharedPainter();
  }

  //  void QWidget::inputMethodEvent(QInputMethodEvent *a0)
  void inputMethodEvent(QInputMethodEvent *a0) override {
    if (taken[44]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_RichTextEditorDialogCall44 cuteCall = reinterpret_cast<Cuteqdesigner_internal_RichTextEditorDialogCall44>(taken[44]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::inputMethodEvent(a0);
  }

  //  QVariant QWidget::inputMethodQuery(Qt::InputMethodQuery a0) const
  QVariant inputMethodQuery(Qt::InputMethodQuery a0) const override {
    if (taken[45]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_RichTextEditorDialogCall45 cuteCall = reinterpret_cast<Cuteqdesigner_internal_RichTextEditorDialogCall45>(taken[45]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::inputMethodQuery(a0);
  }

  //  bool QWidget::focusNextPrevChild(bool next)
  bool focusNextPrevChild(bool next) override {
    if (taken[46]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_RichTextEditorDialogCall46 cuteCall = reinterpret_cast<Cuteqdesigner_internal_RichTextEditorDialogCall46>(taken[46]);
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
      Cuteqdesigner_internal_RichTextEditorDialogCall47 cuteCall = reinterpret_cast<Cuteqdesigner_internal_RichTextEditorDialogCall47>(taken[47]);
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
      Cuteqdesigner_internal_RichTextEditorDialogCall48 cuteCall = reinterpret_cast<Cuteqdesigner_internal_RichTextEditorDialogCall48>(taken[48]);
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
      Cuteqdesigner_internal_RichTextEditorDialogCall49 cuteCall = reinterpret_cast<Cuteqdesigner_internal_RichTextEditorDialogCall49>(taken[49]);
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
      Cuteqdesigner_internal_RichTextEditorDialogCall50 cuteCall = reinterpret_cast<Cuteqdesigner_internal_RichTextEditorDialogCall50>(taken[50]);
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
      Cuteqdesigner_internal_RichTextEditorDialogCall51 cuteCall = reinterpret_cast<Cuteqdesigner_internal_RichTextEditorDialogCall51>(taken[51]);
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
    return cuteClassMeta ? cuteClassMeta : qdesigner_internal::RichTextEditorDialog::metaObject();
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
    return qdesigner_internal::RichTextEditorDialog::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *qdesigner_internal::RichTextEditorDialog::metaObject()
//      const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK18qdesigner_internal20RichTextEditorDialog10metaObjectEv(
    const qdesigner_internal::RichTextEditorDialog *self) {
  return self->metaObject();
}

//  void *qdesigner_internal::RichTextEditorDialog::qt_metacast(const char
//      *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN18qdesigner_internal20RichTextEditorDialog11qt_metacastEPKc(
    qdesigner_internal::RichTextEditorDialog *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int
//      qdesigner_internal::RichTextEditorDialog::qt_metacall(QMetaObject::Ca
//      ll a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN18qdesigner_internal20RichTextEditorDialog11qt_metacallEN11QMetaObject4CallEiPPv(
    qdesigner_internal::RichTextEditorDialog *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString qdesigner_internal::RichTextEditorDialog::tr(const char *s, const
//      char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18qdesigner_internal20RichTextEditorDialog2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(qdesigner_internal::RichTextEditorDialog::tr(s, c, n));
}

//  qdesigner_internal::RichTextEditorDialog::RichTextEditorDialog(QDesignerF
//      ormEditorInterface *core, QWidget *parent)
extern "C" Q_DECL_EXPORT
qdesigner_internal::RichTextEditorDialog *ritual_ZN18qdesigner_internal20RichTextEditorDialogC1EP28QDesignerFormEditorInterfaceP7QWidget(
    QDesignerFormEditorInterface *core,
    QWidget *parent) {
  return new Cuteqdesigner_internal_RichTextEditorDialog(core, parent);
}

//  qdesigner_internal::RichTextEditorDialog::~RichTextEditorDialog()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal20RichTextEditorDialogD1Ev(
    qdesigner_internal::RichTextEditorDialog *self) {
  delete self;
}

//  int qdesigner_internal::RichTextEditorDialog::showDialog()
extern "C" Q_DECL_EXPORT
int ritual_ZN18qdesigner_internal20RichTextEditorDialog10showDialogEv(
    qdesigner_internal::RichTextEditorDialog *self) {
  return self->showDialog();
}

//  void qdesigner_internal::RichTextEditorDialog::setDefaultFont(const QFont
//      &font)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal20RichTextEditorDialog14setDefaultFontERK5QFont(
    qdesigner_internal::RichTextEditorDialog *self,
    const QFont *font) {
  self->setDefaultFont(*font);
}

//  void qdesigner_internal::RichTextEditorDialog::setText(const QString
//      &text)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal20RichTextEditorDialog7setTextERK7QString(
    qdesigner_internal::RichTextEditorDialog *self,
    const QString *text) {
  self->setText(*text);
}

//  QString qdesigner_internal::RichTextEditorDialog::text(Qt::TextFormat
//      format) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18qdesigner_internal20RichTextEditorDialog4textEN2Qt10TextFormatE(
    const qdesigner_internal::RichTextEditorDialog *self,
    Qt::TextFormat format) {
  return new QString(self->text(format));
}

//  void qdesigner_internal::RichTextEditorDialog::tabIndexChanged(int
//      newIndex)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal20RichTextEditorDialog15tabIndexChangedEi(
    qdesigner_internal::RichTextEditorDialog *self,
    int newIndex) {
  self->tabIndexChanged(newIndex);
}

//  void qdesigner_internal::RichTextEditorDialog::richTextChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal20RichTextEditorDialog15richTextChangedEv(
    qdesigner_internal::RichTextEditorDialog *self) {
  self->richTextChanged();
}

//  void qdesigner_internal::RichTextEditorDialog::sourceChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal20RichTextEditorDialog13sourceChangedEv(
    qdesigner_internal::RichTextEditorDialog *self) {
  self->sourceChanged();
}

//  a Python function taken by a Cuteqdesigner_internal_RichTextEditorDialog,
//      for the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_qdesigner_internal_RichTextEditorDialog(
    qdesigner_internal::RichTextEditorDialog *self,
    const char *key,
    void *call) {
  return static_cast<Cuteqdesigner_internal_RichTextEditorDialog *>(self)->take(key, call);
}

//  the method list moc wrote for qdesigner_internal::RichTextEditorDialog,
//      for the extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_qdesigner_internal_RichTextEditorDialog() {
  return &qdesigner_internal::RichTextEditorDialog::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QTextEdit *
//      qdesigner_internal::RichTextEditorDialog::m_text_edit
extern "C" Q_DECL_EXPORT
QTextEdit *ritual_get_18qdesigner_internal20RichTextEditorDialog11m_text_edit(
    qdesigner_internal::RichTextEditorDialog *self) {
  return self->m_text_edit;
}

//  writes the data member QTextEdit *
//      qdesigner_internal::RichTextEditorDialog::m_text_edit
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal20RichTextEditorDialog11m_text_edit(
    qdesigner_internal::RichTextEditorDialog *self,
    QTextEdit *value) {
  self->m_text_edit = value;
}

//  reads the data member QTabWidget *
//      qdesigner_internal::RichTextEditorDialog::m_tab_widget
extern "C" Q_DECL_EXPORT
QTabWidget *ritual_get_18qdesigner_internal20RichTextEditorDialog12m_tab_widget(
    qdesigner_internal::RichTextEditorDialog *self) {
  return self->m_tab_widget;
}

//  writes the data member QTabWidget *
//      qdesigner_internal::RichTextEditorDialog::m_tab_widget
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal20RichTextEditorDialog12m_tab_widget(
    qdesigner_internal::RichTextEditorDialog *self,
    QTabWidget *value) {
  self->m_tab_widget = value;
}

//  reads the data member State
//      qdesigner_internal::RichTextEditorDialog::m_state
extern "C" Q_DECL_EXPORT
qdesigner_internal::RichTextEditorDialog::State ritual_get_18qdesigner_internal20RichTextEditorDialog7m_state(
    qdesigner_internal::RichTextEditorDialog *self) {
  return self->m_state;
}

//  writes the data member State
//      qdesigner_internal::RichTextEditorDialog::m_state
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal20RichTextEditorDialog7m_state(
    qdesigner_internal::RichTextEditorDialog *self,
    qdesigner_internal::RichTextEditorDialog::State value) {
  self->m_state = value;
}

//  reads the data member QDesignerFormEditorInterface *
//      qdesigner_internal::RichTextEditorDialog::m_core
extern "C" Q_DECL_EXPORT
QDesignerFormEditorInterface *ritual_get_18qdesigner_internal20RichTextEditorDialog6m_core(
    qdesigner_internal::RichTextEditorDialog *self) {
  return self->m_core;
}

//  writes the data member QDesignerFormEditorInterface *
//      qdesigner_internal::RichTextEditorDialog::m_core
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal20RichTextEditorDialog6m_core(
    qdesigner_internal::RichTextEditorDialog *self,
    QDesignerFormEditorInterface *value) {
  self->m_core = value;
}

//  reads the data member int
//      qdesigner_internal::RichTextEditorDialog::m_initialTab
extern "C" Q_DECL_EXPORT
int ritual_get_18qdesigner_internal20RichTextEditorDialog12m_initialTab(
    qdesigner_internal::RichTextEditorDialog *self) {
  return self->m_initialTab;
}

//  writes the data member int
//      qdesigner_internal::RichTextEditorDialog::m_initialTab
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal20RichTextEditorDialog12m_initialTab(
    qdesigner_internal::RichTextEditorDialog *self,
    int value) {
  self->m_initialTab = value;
}
