//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qwizard.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(wizard)
#if QT_CONFIG(wizard)
#include <QtWidgets/QtWidgets>
#include <QtWidgets/qwizard.h>
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtGui/qpixmap.h>
#include <QtCore/qsize.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtCore/QList>

//  Only a class built on QWizard may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQWizard : QWizard {
  using QWizard::event;
  using QWizard::resizeEvent;
  using QWizard::paintEvent;
  using QWizard::done;
  using QWizard::initializePage;
  using QWizard::cleanupPage;
};

//  A QWizard that Python can take functions over in. Every QWizard
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(wizard)
typedef bool (*CuteQWizardCall0)(const void *, int *);
#endif  // QT_CONFIG(wizard)
#if QT_CONFIG(wizard)
typedef int (*CuteQWizardCall1)(const void *, int *);
#endif  // QT_CONFIG(wizard)
#if QT_CONFIG(wizard)
typedef void (*CuteQWizardCall2)(const void *, bool, int *);
#endif  // QT_CONFIG(wizard)
#if QT_CONFIG(wizard)
typedef const QSize * (*CuteQWizardCall3)(const void *, int *);
#endif  // QT_CONFIG(wizard)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(wizard)
typedef bool (*CuteQWizardCall4)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(wizard)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(wizard)
typedef void (*CuteQWizardCall5)(const void *, QResizeEvent *, int *);
#endif  // QT_CONFIG(wizard)
#if QT_CONFIG(wizard)
typedef void (*CuteQWizardCall6)(const void *, QPaintEvent *, int *);
#endif  // QT_CONFIG(wizard)
#if QT_CONFIG(dialog)
#if QT_CONFIG(wizard)
typedef void (*CuteQWizardCall7)(const void *, int, int *);
#endif  // QT_CONFIG(wizard)
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(wizard)
typedef void (*CuteQWizardCall8)(const void *, int, int *);
#endif  // QT_CONFIG(wizard)
#if QT_CONFIG(wizard)
typedef void (*CuteQWizardCall9)(const void *, int, int *);
#endif  // QT_CONFIG(wizard)
#if QT_CONFIG(dialog)
typedef const QSize * (*CuteQWizardCall10)(const void *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef void (*CuteQWizardCall11)(const void *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef int (*CuteQWizardCall12)(const void *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef void (*CuteQWizardCall13)(const void *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef void (*CuteQWizardCall14)(const void *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef void (*CuteQWizardCall15)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef void (*CuteQWizardCall16)(const void *, QCloseEvent *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef void (*CuteQWizardCall17)(const void *, QShowEvent *, int *);
#endif  // QT_CONFIG(dialog)
#if !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(dialog)
typedef void (*CuteQWizardCall18)(const void *, QContextMenuEvent *, int *);
#endif  // QT_CONFIG(dialog)
#endif  // !defined(QT_NO_CONTEXTMENU)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(dialog)
typedef bool (*CuteQWizardCall19)(const void *, QObject *, QEvent *, int *);
#endif  // QT_CONFIG(dialog)
#endif  // !defined(QT_NO_QOBJECT)
typedef int (*CuteQWizardCall20)(const void *, int *);
typedef int (*CuteQWizardCall21)(const void *, int, int *);
typedef bool (*CuteQWizardCall22)(const void *, int *);
typedef void * (*CuteQWizardCall23)(const void *, int *);
typedef void (*CuteQWizardCall24)(const void *, QMouseEvent *, int *);
typedef void (*CuteQWizardCall25)(const void *, QMouseEvent *, int *);
typedef void (*CuteQWizardCall26)(const void *, QMouseEvent *, int *);
typedef void (*CuteQWizardCall27)(const void *, QMouseEvent *, int *);
#if QT_CONFIG(wheelevent)
typedef void (*CuteQWizardCall28)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(wheelevent)
typedef void (*CuteQWizardCall29)(const void *, QKeyEvent *, int *);
typedef void (*CuteQWizardCall30)(const void *, QFocusEvent *, int *);
typedef void (*CuteQWizardCall31)(const void *, QFocusEvent *, int *);
typedef void (*CuteQWizardCall32)(const void *, QEnterEvent *, int *);
typedef void (*CuteQWizardCall33)(const void *, QEvent *, int *);
typedef void (*CuteQWizardCall34)(const void *, QMoveEvent *, int *);
#if QT_CONFIG(tabletevent)
typedef void (*CuteQWizardCall35)(const void *, QTabletEvent *, int *);
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
typedef void (*CuteQWizardCall36)(const void *, QActionEvent *, int *);
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQWizardCall37)(const void *, QDragEnterEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQWizardCall38)(const void *, QDragMoveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQWizardCall39)(const void *, QDragLeaveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQWizardCall40)(const void *, QDropEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
typedef void (*CuteQWizardCall41)(const void *, QHideEvent *, int *);
typedef bool (*CuteQWizardCall42)(const void *, const QByteArray *, void *, qintptr *, int *);
typedef void (*CuteQWizardCall43)(const void *, QEvent *, int *);
typedef int (*CuteQWizardCall44)(const void *, int, int *);
typedef void (*CuteQWizardCall45)(const void *, QPainter *, int *);
typedef void * (*CuteQWizardCall46)(const void *, QPoint *, int *);
typedef void * (*CuteQWizardCall47)(const void *, int *);
typedef void (*CuteQWizardCall48)(const void *, QInputMethodEvent *, int *);
typedef const QVariant * (*CuteQWizardCall49)(const void *, int, int *);
typedef bool (*CuteQWizardCall50)(const void *, bool, int *);
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWizardCall51)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWizardCall52)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWizardCall53)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWizardCall54)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWizardCall55)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQWizard : public QWizard {
public:
  using QWizard::QWizard;
  void *taken[56] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(wizard)
    if (!std::strcmp(key, "_ZN7QWizard19validateCurrentPageEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(wizard)
#if QT_CONFIG(wizard)
    if (!std::strcmp(key, "_ZNK7QWizard6nextIdEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(wizard)
#if QT_CONFIG(wizard)
    if (!std::strcmp(key, "_ZN7QWidget10setVisibleEb")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(wizard)
#if QT_CONFIG(wizard)
    if (!std::strcmp(key, "_ZNK7QWidget8sizeHintEv")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(wizard)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(wizard)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(wizard)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(wizard)
    if (!std::strcmp(key, "_ZN7QWidget11resizeEventEP12QResizeEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(wizard)
#if QT_CONFIG(wizard)
    if (!std::strcmp(key, "_ZN7QWidget10paintEventEP11QPaintEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(wizard)
#if QT_CONFIG(dialog)
#if QT_CONFIG(wizard)
    if (!std::strcmp(key, "_ZN7QDialog4doneEi")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(wizard)
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(wizard)
    if (!std::strcmp(key, "_ZN7QWizard14initializePageEi")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(wizard)
#if QT_CONFIG(wizard)
    if (!std::strcmp(key, "_ZN7QWizard11cleanupPageEi")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(wizard)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZNK7QWidget15minimumSizeHintEv")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZN7QDialog4openEv")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZN7QDialog4execEv")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZN7QDialog6acceptEv")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZN7QDialog6rejectEv")) {
      taken[14] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZN7QWidget13keyPressEventEP9QKeyEvent")) {
      taken[15] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZN7QWidget10closeEventEP11QCloseEvent")) {
      taken[16] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZN7QWidget9showEventEP10QShowEvent")) {
      taken[17] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
#if !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZN7QWidget16contextMenuEventEP17QContextMenuEvent")) {
      taken[18] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
#endif  // !defined(QT_NO_CONTEXTMENU)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[19] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
#endif  // !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZNK12QPaintDevice7devTypeEv")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget14heightForWidthEi")) {
      taken[21] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget17hasHeightForWidthEv")) {
      taken[22] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11paintEngineEv")) {
      taken[23] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget15mousePressEventEP11QMouseEvent")) {
      taken[24] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget17mouseReleaseEventEP11QMouseEvent")) {
      taken[25] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget21mouseDoubleClickEventEP11QMouseEvent")) {
      taken[26] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget14mouseMoveEventEP11QMouseEvent")) {
      taken[27] = call;
      return true;
    }
#if QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWidget10wheelEventEP11QWheelEvent")) {
      taken[28] = call;
      return true;
    }
#endif  // QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWidget15keyReleaseEventEP9QKeyEvent")) {
      taken[29] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget12focusInEventEP11QFocusEvent")) {
      taken[30] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget13focusOutEventEP11QFocusEvent")) {
      taken[31] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10enterEventEP11QEnterEvent")) {
      taken[32] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10leaveEventEP6QEvent")) {
      taken[33] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget9moveEventEP10QMoveEvent")) {
      taken[34] = call;
      return true;
    }
#if QT_CONFIG(tabletevent)
    if (!std::strcmp(key, "_ZN7QWidget11tabletEventEP12QTabletEvent")) {
      taken[35] = call;
      return true;
    }
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
    if (!std::strcmp(key, "_ZN7QWidget11actionEventEP12QActionEvent")) {
      taken[36] = call;
      return true;
    }
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget14dragEnterEventEP15QDragEnterEvent")) {
      taken[37] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget13dragMoveEventEP14QDragMoveEvent")) {
      taken[38] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget14dragLeaveEventEP15QDragLeaveEvent")) {
      taken[39] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget9dropEventEP10QDropEvent")) {
      taken[40] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget9hideEventEP10QHideEvent")) {
      taken[41] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget11nativeEventERK10QByteArrayPvPx")) {
      taken[42] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget11changeEventEP6QEvent")) {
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
    if (!std::strcmp(key, "_ZNK7QWidget16inputMethodQueryEN2Qt16InputMethodQueryE")) {
      taken[49] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget18focusNextPrevChildEb")) {
      taken[50] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[51] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[52] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[53] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[54] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[55] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if QT_CONFIG(wizard)
  //  bool QWizard::validateCurrentPage()
  bool validateCurrentPage() override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQWizardCall0 cuteCall = reinterpret_cast<CuteQWizardCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWizard::validateCurrentPage();
  }
#endif  // QT_CONFIG(wizard)

#if QT_CONFIG(wizard)
  //  int QWizard::nextId() const
  int nextId() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQWizardCall1 cuteCall = reinterpret_cast<CuteQWizardCall1>(taken[1]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWizard::nextId();
  }
#endif  // QT_CONFIG(wizard)

#if QT_CONFIG(wizard)
  //  void QWizard::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQWizardCall2 cuteCall = reinterpret_cast<CuteQWizardCall2>(taken[2]);
      cuteCall(this, visible, &cuteHandled);
      if (cuteHandled) return;
    }
    QWizard::setVisible(visible);
  }
#endif  // QT_CONFIG(wizard)

#if QT_CONFIG(wizard)
  //  QSize QWizard::sizeHint() const
  QSize sizeHint() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQWizardCall3 cuteCall = reinterpret_cast<CuteQWizardCall3>(taken[3]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWizard::sizeHint();
  }
#endif  // QT_CONFIG(wizard)

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(wizard)
  //  bool QWizard::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQWizardCall4 cuteCall = reinterpret_cast<CuteQWizardCall4>(taken[4]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWizard::event(event);
  }
#endif  // QT_CONFIG(wizard)
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(wizard)
  //  void QWizard::resizeEvent(QResizeEvent *event)
  void resizeEvent(QResizeEvent *event) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQWizardCall5 cuteCall = reinterpret_cast<CuteQWizardCall5>(taken[5]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWizard::resizeEvent(event);
  }
#endif  // QT_CONFIG(wizard)

#if QT_CONFIG(wizard)
  //  void QWizard::paintEvent(QPaintEvent *event)
  void paintEvent(QPaintEvent *event) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQWizardCall6 cuteCall = reinterpret_cast<CuteQWizardCall6>(taken[6]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWizard::paintEvent(event);
  }
#endif  // QT_CONFIG(wizard)

#if QT_CONFIG(dialog)
#if QT_CONFIG(wizard)
  //  void QWizard::done(int result)
  void done(int result) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQWizardCall7 cuteCall = reinterpret_cast<CuteQWizardCall7>(taken[7]);
      cuteCall(this, result, &cuteHandled);
      if (cuteHandled) return;
    }
    QWizard::done(result);
  }
#endif  // QT_CONFIG(wizard)
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(wizard)
  //  void QWizard::initializePage(int id)
  void initializePage(int id) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQWizardCall8 cuteCall = reinterpret_cast<CuteQWizardCall8>(taken[8]);
      cuteCall(this, id, &cuteHandled);
      if (cuteHandled) return;
    }
    QWizard::initializePage(id);
  }
#endif  // QT_CONFIG(wizard)

#if QT_CONFIG(wizard)
  //  void QWizard::cleanupPage(int id)
  void cleanupPage(int id) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQWizardCall9 cuteCall = reinterpret_cast<CuteQWizardCall9>(taken[9]);
      cuteCall(this, id, &cuteHandled);
      if (cuteHandled) return;
    }
    QWizard::cleanupPage(id);
  }
#endif  // QT_CONFIG(wizard)

#if QT_CONFIG(dialog)
  //  QSize QDialog::minimumSizeHint() const
  QSize minimumSizeHint() const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQWizardCall10 cuteCall = reinterpret_cast<CuteQWizardCall10>(taken[10]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QDialog::minimumSizeHint();
  }
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
  //  void QDialog::open()
  void open() override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQWizardCall11 cuteCall = reinterpret_cast<CuteQWizardCall11>(taken[11]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QDialog::open();
  }
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
  //  int QDialog::exec()
  int exec() override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQWizardCall12 cuteCall = reinterpret_cast<CuteQWizardCall12>(taken[12]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QDialog::exec();
  }
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
  //  void QDialog::accept()
  void accept() override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQWizardCall13 cuteCall = reinterpret_cast<CuteQWizardCall13>(taken[13]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QDialog::accept();
  }
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
  //  void QDialog::reject()
  void reject() override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQWizardCall14 cuteCall = reinterpret_cast<CuteQWizardCall14>(taken[14]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QDialog::reject();
  }
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
  //  void QDialog::keyPressEvent(QKeyEvent *a0)
  void keyPressEvent(QKeyEvent *a0) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQWizardCall15 cuteCall = reinterpret_cast<CuteQWizardCall15>(taken[15]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QDialog::keyPressEvent(a0);
  }
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
  //  void QDialog::closeEvent(QCloseEvent *a0)
  void closeEvent(QCloseEvent *a0) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQWizardCall16 cuteCall = reinterpret_cast<CuteQWizardCall16>(taken[16]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QDialog::closeEvent(a0);
  }
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
  //  void QDialog::showEvent(QShowEvent *a0)
  void showEvent(QShowEvent *a0) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQWizardCall17 cuteCall = reinterpret_cast<CuteQWizardCall17>(taken[17]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QDialog::showEvent(a0);
  }
#endif  // QT_CONFIG(dialog)

#if !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(dialog)
  //  void QDialog::contextMenuEvent(QContextMenuEvent *a0)
  void contextMenuEvent(QContextMenuEvent *a0) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQWizardCall18 cuteCall = reinterpret_cast<CuteQWizardCall18>(taken[18]);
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
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQWizardCall19 cuteCall = reinterpret_cast<CuteQWizardCall19>(taken[19]);
      bool cuteGiven = cuteCall(this, a0, a1, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QDialog::eventFilter(a0, a1);
  }
#endif  // QT_CONFIG(dialog)
#endif  // !defined(QT_NO_QOBJECT)

  //  int QWidget::devType() const
  int devType() const override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQWizardCall20 cuteCall = reinterpret_cast<CuteQWizardCall20>(taken[20]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::devType();
  }

  //  int QWidget::heightForWidth(int a0) const
  int heightForWidth(int a0) const override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQWizardCall21 cuteCall = reinterpret_cast<CuteQWizardCall21>(taken[21]);
      int cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::heightForWidth(a0);
  }

  //  bool QWidget::hasHeightForWidth() const
  bool hasHeightForWidth() const override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQWizardCall22 cuteCall = reinterpret_cast<CuteQWizardCall22>(taken[22]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::hasHeightForWidth();
  }

  //  QPaintEngine *QWidget::paintEngine() const
  QPaintEngine *paintEngine() const override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQWizardCall23 cuteCall = reinterpret_cast<CuteQWizardCall23>(taken[23]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintEngine *>(cuteGiven);
    }
    return QWidget::paintEngine();
  }

  //  void QWidget::mousePressEvent(QMouseEvent *event)
  void mousePressEvent(QMouseEvent *event) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQWizardCall24 cuteCall = reinterpret_cast<CuteQWizardCall24>(taken[24]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mousePressEvent(event);
  }

  //  void QWidget::mouseReleaseEvent(QMouseEvent *event)
  void mouseReleaseEvent(QMouseEvent *event) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQWizardCall25 cuteCall = reinterpret_cast<CuteQWizardCall25>(taken[25]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseReleaseEvent(event);
  }

  //  void QWidget::mouseDoubleClickEvent(QMouseEvent *event)
  void mouseDoubleClickEvent(QMouseEvent *event) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQWizardCall26 cuteCall = reinterpret_cast<CuteQWizardCall26>(taken[26]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseDoubleClickEvent(event);
  }

  //  void QWidget::mouseMoveEvent(QMouseEvent *event)
  void mouseMoveEvent(QMouseEvent *event) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQWizardCall27 cuteCall = reinterpret_cast<CuteQWizardCall27>(taken[27]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseMoveEvent(event);
  }

#if QT_CONFIG(wheelevent)
  //  void QWidget::wheelEvent(QWheelEvent *event)
  void wheelEvent(QWheelEvent *event) override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQWizardCall28 cuteCall = reinterpret_cast<CuteQWizardCall28>(taken[28]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::wheelEvent(event);
  }
#endif  // QT_CONFIG(wheelevent)

  //  void QWidget::keyReleaseEvent(QKeyEvent *event)
  void keyReleaseEvent(QKeyEvent *event) override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQWizardCall29 cuteCall = reinterpret_cast<CuteQWizardCall29>(taken[29]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::keyReleaseEvent(event);
  }

  //  void QWidget::focusInEvent(QFocusEvent *event)
  void focusInEvent(QFocusEvent *event) override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQWizardCall30 cuteCall = reinterpret_cast<CuteQWizardCall30>(taken[30]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusInEvent(event);
  }

  //  void QWidget::focusOutEvent(QFocusEvent *event)
  void focusOutEvent(QFocusEvent *event) override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQWizardCall31 cuteCall = reinterpret_cast<CuteQWizardCall31>(taken[31]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusOutEvent(event);
  }

  //  void QWidget::enterEvent(QEnterEvent *event)
  void enterEvent(QEnterEvent *event) override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQWizardCall32 cuteCall = reinterpret_cast<CuteQWizardCall32>(taken[32]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::enterEvent(event);
  }

  //  void QWidget::leaveEvent(QEvent *event)
  void leaveEvent(QEvent *event) override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQWizardCall33 cuteCall = reinterpret_cast<CuteQWizardCall33>(taken[33]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::leaveEvent(event);
  }

  //  void QWidget::moveEvent(QMoveEvent *event)
  void moveEvent(QMoveEvent *event) override {
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQWizardCall34 cuteCall = reinterpret_cast<CuteQWizardCall34>(taken[34]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::moveEvent(event);
  }

#if QT_CONFIG(tabletevent)
  //  void QWidget::tabletEvent(QTabletEvent *event)
  void tabletEvent(QTabletEvent *event) override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQWizardCall35 cuteCall = reinterpret_cast<CuteQWizardCall35>(taken[35]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::tabletEvent(event);
  }
#endif  // QT_CONFIG(tabletevent)

#if !defined(QT_NO_ACTION)
  //  void QWidget::actionEvent(QActionEvent *event)
  void actionEvent(QActionEvent *event) override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQWizardCall36 cuteCall = reinterpret_cast<CuteQWizardCall36>(taken[36]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::actionEvent(event);
  }
#endif  // !defined(QT_NO_ACTION)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragEnterEvent(QDragEnterEvent *event)
  void dragEnterEvent(QDragEnterEvent *event) override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQWizardCall37 cuteCall = reinterpret_cast<CuteQWizardCall37>(taken[37]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragEnterEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragMoveEvent(QDragMoveEvent *event)
  void dragMoveEvent(QDragMoveEvent *event) override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQWizardCall38 cuteCall = reinterpret_cast<CuteQWizardCall38>(taken[38]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragMoveEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragLeaveEvent(QDragLeaveEvent *event)
  void dragLeaveEvent(QDragLeaveEvent *event) override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQWizardCall39 cuteCall = reinterpret_cast<CuteQWizardCall39>(taken[39]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragLeaveEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dropEvent(QDropEvent *event)
  void dropEvent(QDropEvent *event) override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQWizardCall40 cuteCall = reinterpret_cast<CuteQWizardCall40>(taken[40]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dropEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

  //  void QWidget::hideEvent(QHideEvent *event)
  void hideEvent(QHideEvent *event) override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQWizardCall41 cuteCall = reinterpret_cast<CuteQWizardCall41>(taken[41]);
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
    if (taken[42]) {
      int cuteHandled = 0;
      CuteQWizardCall42 cuteCall = reinterpret_cast<CuteQWizardCall42>(taken[42]);
      bool cuteGiven = cuteCall(this, &eventType, message, result, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::nativeEvent(eventType, message, result);
  }

  //  void QWidget::changeEvent(QEvent *a0)
  void changeEvent(QEvent *a0) override {
    if (taken[43]) {
      int cuteHandled = 0;
      CuteQWizardCall43 cuteCall = reinterpret_cast<CuteQWizardCall43>(taken[43]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::changeEvent(a0);
  }

  //  int QWidget::metric(PaintDeviceMetric a0) const
  int metric(QPaintDevice::PaintDeviceMetric a0) const override {
    if (taken[44]) {
      int cuteHandled = 0;
      CuteQWizardCall44 cuteCall = reinterpret_cast<CuteQWizardCall44>(taken[44]);
      int cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::metric(a0);
  }

  //  void QWidget::initPainter(QPainter *painter) const
  void initPainter(QPainter *painter) const override {
    if (taken[45]) {
      int cuteHandled = 0;
      CuteQWizardCall45 cuteCall = reinterpret_cast<CuteQWizardCall45>(taken[45]);
      cuteCall(this, painter, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::initPainter(painter);
  }

  //  QPaintDevice *QWidget::redirected(QPoint *offset) const
  QPaintDevice *redirected(QPoint *offset) const override {
    if (taken[46]) {
      int cuteHandled = 0;
      CuteQWizardCall46 cuteCall = reinterpret_cast<CuteQWizardCall46>(taken[46]);
      void * cuteGiven = cuteCall(this, offset, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintDevice *>(cuteGiven);
    }
    return QWidget::redirected(offset);
  }

  //  QPainter *QWidget::sharedPainter() const
  QPainter *sharedPainter() const override {
    if (taken[47]) {
      int cuteHandled = 0;
      CuteQWizardCall47 cuteCall = reinterpret_cast<CuteQWizardCall47>(taken[47]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPainter *>(cuteGiven);
    }
    return QWidget::sharedPainter();
  }

  //  void QWidget::inputMethodEvent(QInputMethodEvent *a0)
  void inputMethodEvent(QInputMethodEvent *a0) override {
    if (taken[48]) {
      int cuteHandled = 0;
      CuteQWizardCall48 cuteCall = reinterpret_cast<CuteQWizardCall48>(taken[48]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::inputMethodEvent(a0);
  }

  //  QVariant QWidget::inputMethodQuery(Qt::InputMethodQuery a0) const
  QVariant inputMethodQuery(Qt::InputMethodQuery a0) const override {
    if (taken[49]) {
      int cuteHandled = 0;
      CuteQWizardCall49 cuteCall = reinterpret_cast<CuteQWizardCall49>(taken[49]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::inputMethodQuery(a0);
  }

  //  bool QWidget::focusNextPrevChild(bool next)
  bool focusNextPrevChild(bool next) override {
    if (taken[50]) {
      int cuteHandled = 0;
      CuteQWizardCall50 cuteCall = reinterpret_cast<CuteQWizardCall50>(taken[50]);
      bool cuteGiven = cuteCall(this, next, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::focusNextPrevChild(next);
  }

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[51]) {
      int cuteHandled = 0;
      CuteQWizardCall51 cuteCall = reinterpret_cast<CuteQWizardCall51>(taken[51]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[52]) {
      int cuteHandled = 0;
      CuteQWizardCall52 cuteCall = reinterpret_cast<CuteQWizardCall52>(taken[52]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[53]) {
      int cuteHandled = 0;
      CuteQWizardCall53 cuteCall = reinterpret_cast<CuteQWizardCall53>(taken[53]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[54]) {
      int cuteHandled = 0;
      CuteQWizardCall54 cuteCall = reinterpret_cast<CuteQWizardCall54>(taken[54]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[55]) {
      int cuteHandled = 0;
      CuteQWizardCall55 cuteCall = reinterpret_cast<CuteQWizardCall55>(taken[55]);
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
    return cuteClassMeta ? cuteClassMeta : QWizard::metaObject();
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
    return QWizard::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QWizard::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK7QWizard10metaObjectEv(const QWizard *self) {
  return self->metaObject();
}

//  void *QWizard::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN7QWizard11qt_metacastEPKc(QWizard *self, const char *a0) {
  return self->qt_metacast(a0);
}

//  int QWizard::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN7QWizard11qt_metacallEN11QMetaObject4CallEiPPv(
    QWizard *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QWizard::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN7QWizard2trEPKcS1_i(const char *s, const char *c, int n) {
  return new QString(QWizard::tr(s, c, n));
}

//  QWizard::QWizard(QWidget *parent, Qt::WindowFlags flags)
extern "C" Q_DECL_EXPORT
QWizard *ritual_ZN7QWizardC1EP7QWidget6QFlagsIN2Qt10WindowTypeEE(
    QWidget *parent,
    int flags) {
  return new CuteQWizard(parent, QFlags<Qt::WindowType>::fromInt(flags));
}

//  QWizard::~QWizard()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWizardD1Ev(QWizard *self) {
  delete self;
}

//  By hand on 2026-12-23 (the ledger's P245): a
//  page, a button and the widget at the side are let go of before they go.
#include <functional>
void cuteBeforeRemoval(
    QObject *object, QObject *user, std::function<bool()> call);

static void cutePageHears(QWizard *wizard, QWizardPage *page) {
  cuteBeforeRemoval(page, wizard, [wizard, page] {
    const QList<int> ids = wizard->pageIds();
    for (const int id : ids)
      if (wizard->page(id) == page)
        wizard->removePage(id);
    return false;
  });
}

//  int QWizard::addPage(QWizardPage *page)
extern "C" Q_DECL_EXPORT
int ritual_ZN7QWizard7addPageEP11QWizardPage(
    QWizard *self,
    QWizardPage *page) {
  const int id = self->addPage(page);
  cutePageHears(self, page);
  return id;
}

//  void QWizard::setPage(int id, QWizardPage *page)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWizard7setPageEiP11QWizardPage(
    QWizard *self,
    int id,
    QWizardPage *page) {
  self->setPage(id, page);
  cutePageHears(self, page);
}

//  void QWizard::removePage(int id)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWizard10removePageEi(QWizard *self, int id) {
  self->removePage(id);
}

//  QWizardPage *QWizard::page(int id) const
extern "C" Q_DECL_EXPORT
QWizardPage *ritual_ZNK7QWizard4pageEi(const QWizard *self, int id) {
  return self->page(id);
}

//  bool QWizard::hasVisitedPage(int id) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7QWizard14hasVisitedPageEi(const QWizard *self, int id) {
  return self->hasVisitedPage(id);
}

//  QList<int> QWizard::visitedIds() const
extern "C" Q_DECL_EXPORT
QList<int> *ritual_ZNK7QWizard10visitedIdsEv(const QWizard *self) {
  return new QList<int>(self->visitedIds());
}

//  QList<int> QWizard::pageIds() const
extern "C" Q_DECL_EXPORT
QList<int> *ritual_ZNK7QWizard7pageIdsEv(const QWizard *self) {
  return new QList<int>(self->pageIds());
}

//  void QWizard::setStartId(int id)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWizard10setStartIdEi(QWizard *self, int id) {
  self->setStartId(id);
}

//  int QWizard::startId() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK7QWizard7startIdEv(const QWizard *self) {
  return self->startId();
}

//  QWizardPage *QWizard::currentPage() const
extern "C" Q_DECL_EXPORT
QWizardPage *ritual_ZNK7QWizard11currentPageEv(const QWizard *self) {
  return self->currentPage();
}

//  int QWizard::currentId() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK7QWizard9currentIdEv(const QWizard *self) {
  return self->currentId();
}

//  bool QWizard::validateCurrentPage()
extern "C" Q_DECL_EXPORT
bool ritual_ZN7QWizard19validateCurrentPageEv(QWizard *self) {
  return self->validateCurrentPage();
}

//  int QWizard::nextId() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK7QWizard6nextIdEv(const QWizard *self) {
  return self->nextId();
}

//  void QWizard::setField(const QString &name, const QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWizard8setFieldERK7QStringRK8QVariant(
    QWizard *self,
    const QString *name,
    const QVariant *value) {
  self->setField(*name, *value);
}

//  QVariant QWizard::field(const QString &name) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK7QWizard5fieldERK7QString(
    const QWizard *self,
    const QString *name) {
  return new QVariant(self->field(*name));
}

//  void QWizard::setWizardStyle(WizardStyle style)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWizard14setWizardStyleENS_11WizardStyleE(
    QWizard *self,
    QWizard::WizardStyle style) {
  self->setWizardStyle(style);
}

//  WizardStyle QWizard::wizardStyle() const
extern "C" Q_DECL_EXPORT
QWizard::WizardStyle ritual_ZNK7QWizard11wizardStyleEv(const QWizard *self) {
  return self->wizardStyle();
}

//  void QWizard::setOption(WizardOption option, bool on)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWizard9setOptionENS_12WizardOptionEb(
    QWizard *self,
    QWizard::WizardOption option,
    bool on) {
  self->setOption(option, on);
}

//  bool QWizard::testOption(WizardOption option) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7QWizard10testOptionENS_12WizardOptionE(
    const QWizard *self,
    QWizard::WizardOption option) {
  return self->testOption(option);
}

//  void QWizard::setOptions(WizardOptions options)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWizard10setOptionsE6QFlagsINS_12WizardOptionEE(
    QWizard *self,
    int options) {
  self->setOptions(QFlags<QWizard::WizardOption>::fromInt(options));
}

//  WizardOptions QWizard::options() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK7QWizard7optionsEv(const QWizard *self) {
  return static_cast<int>(self->options().toInt());
}

//  void QWizard::setButtonText(WizardButton which, const QString &text)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWizard13setButtonTextENS_12WizardButtonERK7QString(
    QWizard *self,
    QWizard::WizardButton which,
    const QString *text) {
  self->setButtonText(which, *text);
}

//  QString QWizard::buttonText(WizardButton which) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QWizard10buttonTextENS_12WizardButtonE(
    const QWizard *self,
    QWizard::WizardButton which) {
  return new QString(self->buttonText(which));
}

//  void QWizard::setButtonLayout(const QList<WizardButton> &layout)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWizard15setButtonLayoutERK5QListINS_12WizardButtonEE(
    QWizard *self,
    const QList<QWizard::WizardButton> *layout) {
  self->setButtonLayout(*layout);
}

//  void QWizard::setButton(WizardButton which, QAbstractButton *button)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWizard9setButtonENS_12WizardButtonEP15QAbstractButton(
    QWizard *self,
    QWizard::WizardButton which,
    QAbstractButton *button) {
  self->setButton(which, button);
  //  Qt removes the one before itself, and makes one of its own.
  cuteBeforeRemoval(button, self, [self, which, button] {
    if (self->button(which) != button)
      return false;
    self->setButton(which, nullptr);
    return true;
  });
}

//  QAbstractButton *QWizard::button(WizardButton which) const
extern "C" Q_DECL_EXPORT
QAbstractButton *ritual_ZNK7QWizard6buttonENS_12WizardButtonE(
    const QWizard *self,
    QWizard::WizardButton which) {
  return self->button(which);
}

//  void QWizard::setTitleFormat(Qt::TextFormat format)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWizard14setTitleFormatEN2Qt10TextFormatE(
    QWizard *self,
    Qt::TextFormat format) {
  self->setTitleFormat(format);
}

//  Qt::TextFormat QWizard::titleFormat() const
extern "C" Q_DECL_EXPORT
Qt::TextFormat ritual_ZNK7QWizard11titleFormatEv(const QWizard *self) {
  return self->titleFormat();
}

//  void QWizard::setSubTitleFormat(Qt::TextFormat format)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWizard17setSubTitleFormatEN2Qt10TextFormatE(
    QWizard *self,
    Qt::TextFormat format) {
  self->setSubTitleFormat(format);
}

//  Qt::TextFormat QWizard::subTitleFormat() const
extern "C" Q_DECL_EXPORT
Qt::TextFormat ritual_ZNK7QWizard14subTitleFormatEv(const QWizard *self) {
  return self->subTitleFormat();
}

//  void QWizard::setPixmap(WizardPixmap which, const QPixmap &pixmap)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWizard9setPixmapENS_12WizardPixmapERK7QPixmap(
    QWizard *self,
    QWizard::WizardPixmap which,
    const QPixmap *pixmap) {
  self->setPixmap(which, *pixmap);
}

//  QPixmap QWizard::pixmap(WizardPixmap which) const
extern "C" Q_DECL_EXPORT
QPixmap *ritual_ZNK7QWizard6pixmapENS_12WizardPixmapE(
    const QWizard *self,
    QWizard::WizardPixmap which) {
  return new QPixmap(self->pixmap(which));
}

//  void QWizard::setSideWidget(QWidget *widget)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWizard13setSideWidgetEP7QWidget(
    QWizard *self,
    QWidget *widget) {
  self->setSideWidget(widget);
  cuteBeforeRemoval(widget, self, [self, widget] {
    if (self->sideWidget() == widget)
      self->setSideWidget(nullptr);
    return false;
  });
}

//  QWidget *QWizard::sideWidget() const
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZNK7QWizard10sideWidgetEv(const QWizard *self) {
  return self->sideWidget();
}

//  void QWizard::setDefaultProperty(const char *className, const char
//      *property, const char *changedSignal)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWizard18setDefaultPropertyEPKcS1_S1_(
    QWizard *self,
    const char *className,
    const char *property,
    const char *changedSignal) {
  self->setDefaultProperty(className, property, changedSignal);
}

//  void QWizard::setVisible(bool visible)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWizard10setVisibleEb(QWizard *self, bool visible) {
  self->setVisible(visible);
}

//  QSize QWizard::sizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK7QWizard8sizeHintEv(const QWizard *self) {
  return new QSize(self->sizeHint());
}

//  void QWizard::currentIdChanged(int id)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWizard16currentIdChangedEi(QWizard *self, int id) {
  self->currentIdChanged(id);
}

//  void QWizard::helpRequested()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWizard13helpRequestedEv(QWizard *self) {
  self->helpRequested();
}

//  void QWizard::customButtonClicked(int which)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWizard19customButtonClickedEi(QWizard *self, int which) {
  self->customButtonClicked(which);
}

//  void QWizard::pageAdded(int id)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWizard9pageAddedEi(QWizard *self, int id) {
  self->pageAdded(id);
}

//  void QWizard::pageRemoved(int id)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWizard11pageRemovedEi(QWizard *self, int id) {
  self->pageRemoved(id);
}

//  void QWizard::back()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWizard4backEv(QWizard *self) {
  self->back();
}

//  void QWizard::next()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWizard4nextEv(QWizard *self) {
  self->next();
}

//  void QWizard::setCurrentId(int id)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWizard12setCurrentIdEi(QWizard *self, int id) {
  self->setCurrentId(id);
}

//  void QWizard::restart()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWizard7restartEv(QWizard *self) {
  self->restart();
}

//  bool QWizard::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN7QWizard5eventEP6QEvent(QWizard *self, QEvent *event) {
  return self->event(event);
}

//  void QWizard::resizeEvent(QResizeEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWizard11resizeEventEP12QResizeEvent(
    QWizard *self,
    QResizeEvent *event) {
  self->resizeEvent(event);
}

//  void QWizard::paintEvent(QPaintEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWizard10paintEventEP11QPaintEvent(
    QWizard *self,
    QPaintEvent *event) {
  self->paintEvent(event);
}

//  void QWizard::done(int result)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWizard4doneEi(QWizard *self, int result) {
  self->done(result);
}

//  void QWizard::initializePage(int id)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWizard14initializePageEi(QWizard *self, int id) {
  self->initializePage(id);
}

//  void QWizard::cleanupPage(int id)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QWizard11cleanupPageEi(QWizard *self, int id) {
  self->cleanupPage(id);
}



//  a Python function taken by a CuteQWizard, for the function named by the
//      key
extern "C" Q_DECL_EXPORT
bool ritual_take_QWizard(QWizard *self, const char *key, void *call) {
  return static_cast<CuteQWizard *>(self)->take(key, call);
}

//  the method list moc wrote for QWizard, for the extra method lists of the
//      classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QWizard() {
  return &QWizard::staticMetaObject;
}

//  bool QWizard::validateCurrentPage()
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN7QWizard19validateCurrentPageEv(QWizard *self) {
  return self->QWizard::validateCurrentPage();
}

//  int QWizard::nextId() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK7QWizard6nextIdEv(const QWizard *self) {
  return self->QWizard::nextId();
}

//  void QWizard::setVisible(bool visible)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN7QWizard10setVisibleEb(QWizard *self, bool visible) {
  self->QWizard::setVisible(visible);
}

//  QSize QWizard::sizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_own_ZNK7QWizard8sizeHintEv(const QWizard *self) {
  return new QSize(self->QWizard::sizeHint());
}

//  bool QWizard::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN7QWizard5eventEP6QEvent(QWizard *self, QEvent *event) {
  return static_cast<OwnQWizard *>(self)->OwnQWizard::event(event);
}

//  void QWizard::resizeEvent(QResizeEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN7QWizard11resizeEventEP12QResizeEvent(
    QWizard *self,
    QResizeEvent *event) {
  static_cast<OwnQWizard *>(self)->OwnQWizard::resizeEvent(event);
}

//  void QWizard::paintEvent(QPaintEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN7QWizard10paintEventEP11QPaintEvent(
    QWizard *self,
    QPaintEvent *event) {
  static_cast<OwnQWizard *>(self)->OwnQWizard::paintEvent(event);
}

//  void QWizard::done(int result)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN7QWizard4doneEi(QWizard *self, int result) {
  static_cast<OwnQWizard *>(self)->OwnQWizard::done(result);
}

//  void QWizard::initializePage(int id)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN7QWizard14initializePageEi(QWizard *self, int id) {
  static_cast<OwnQWizard *>(self)->OwnQWizard::initializePage(id);
}

//  void QWizard::cleanupPage(int id)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN7QWizard11cleanupPageEi(QWizard *self, int id) {
  static_cast<OwnQWizard *>(self)->OwnQWizard::cleanupPage(id);
}

//  a QList<int> a ritual of QWizard gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QWizard__QList_int(QList<int> *self) {
  delete self;
}

#endif  // QT_CONFIG(wizard)
#endif  // QT_CONFIG(wizard)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(wizard)
#if QT_CONFIG(wizard)

//  QList<QWizard::WizardButton>::QList()
extern "C" Q_DECL_EXPORT
QList<QWizard::WizardButton> *ritual_list_make_QWizard__WizardButton() {
  return new QList<QWizard::WizardButton>();
}

//  void QList<QWizard::WizardButton>::append(const QWizard::WizardButton
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QWizard__WizardButton(
    QList<QWizard::WizardButton> *self,
    QWizard::WizardButton element) {
  self->append(element);
}

//  qsizetype QList<QWizard::WizardButton>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QWizard__WizardButton(
    const QList<QWizard::WizardButton> *self) {
  return self->size();
}

//  const QWizard::WizardButton &QList<QWizard::WizardButton>::at(qsizetype
//      i) const
extern "C" Q_DECL_EXPORT
QWizard::WizardButton ritual_list_at_QWizard__WizardButton(
    const QList<QWizard::WizardButton> *self,
    long long index) {
  return self->at(index);
}

//  QList<QWizard::WizardButton>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QWizard__WizardButton(
    QList<QWizard::WizardButton> *self) {
  delete self;
}

#endif  // QT_CONFIG(wizard)
#endif  // QT_CONFIG(wizard)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(wizard)
#if QT_CONFIG(wizard)

//  the QMetaType of QList<QWizard::WizardButton>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QWizard__WizardButton() {
  return new QMetaType(QMetaType::fromType<QList<QWizard::WizardButton>>());
}

//  the QMetaSequence of QList<QWizard::WizardButton>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QWizard__WizardButton() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QWizard::WizardButton>>());
}

#endif  // QT_CONFIG(wizard)
#endif  // QT_CONFIG(wizard)
