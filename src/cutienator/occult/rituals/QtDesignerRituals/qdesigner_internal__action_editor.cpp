//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/actioneditor_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/actioneditor_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#if QT_CONFIG(itemmodel)
#include <QtCore/qitemselectionmodel.h>
#endif
#if QT_CONFIG(action)
#include <QtGui/qaction.h>
#endif
#include <QtCore/qsize.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A qdesigner_internal::ActionEditor that Python can take functions over in. Every qdesigner_internal::ActionEditor
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*Cuteqdesigner_internal_ActionEditorCall0)(const void *, QDesignerFormWindowInterface *, int *);
typedef void * (*Cuteqdesigner_internal_ActionEditorCall1)(const void *, int *);
typedef void (*Cuteqdesigner_internal_ActionEditorCall2)(const void *, QAction *, int *);
typedef void (*Cuteqdesigner_internal_ActionEditorCall3)(const void *, QAction *, int *);
typedef int (*Cuteqdesigner_internal_ActionEditorCall4)(const void *, int *);
typedef void (*Cuteqdesigner_internal_ActionEditorCall5)(const void *, bool, int *);
typedef const QSize * (*Cuteqdesigner_internal_ActionEditorCall6)(const void *, int *);
typedef const QSize * (*Cuteqdesigner_internal_ActionEditorCall7)(const void *, int *);
typedef int (*Cuteqdesigner_internal_ActionEditorCall8)(const void *, int, int *);
typedef bool (*Cuteqdesigner_internal_ActionEditorCall9)(const void *, int *);
typedef void * (*Cuteqdesigner_internal_ActionEditorCall10)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*Cuteqdesigner_internal_ActionEditorCall11)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_ActionEditorCall12)(const void *, QMouseEvent *, int *);
typedef void (*Cuteqdesigner_internal_ActionEditorCall13)(const void *, QMouseEvent *, int *);
typedef void (*Cuteqdesigner_internal_ActionEditorCall14)(const void *, QMouseEvent *, int *);
typedef void (*Cuteqdesigner_internal_ActionEditorCall15)(const void *, QMouseEvent *, int *);
#if QT_CONFIG(wheelevent)
typedef void (*Cuteqdesigner_internal_ActionEditorCall16)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(wheelevent)
typedef void (*Cuteqdesigner_internal_ActionEditorCall17)(const void *, QKeyEvent *, int *);
typedef void (*Cuteqdesigner_internal_ActionEditorCall18)(const void *, QKeyEvent *, int *);
typedef void (*Cuteqdesigner_internal_ActionEditorCall19)(const void *, QFocusEvent *, int *);
typedef void (*Cuteqdesigner_internal_ActionEditorCall20)(const void *, QFocusEvent *, int *);
typedef void (*Cuteqdesigner_internal_ActionEditorCall21)(const void *, QEnterEvent *, int *);
typedef void (*Cuteqdesigner_internal_ActionEditorCall22)(const void *, QEvent *, int *);
typedef void (*Cuteqdesigner_internal_ActionEditorCall23)(const void *, QPaintEvent *, int *);
typedef void (*Cuteqdesigner_internal_ActionEditorCall24)(const void *, QMoveEvent *, int *);
typedef void (*Cuteqdesigner_internal_ActionEditorCall25)(const void *, QResizeEvent *, int *);
typedef void (*Cuteqdesigner_internal_ActionEditorCall26)(const void *, QCloseEvent *, int *);
#if !defined(QT_NO_CONTEXTMENU)
typedef void (*Cuteqdesigner_internal_ActionEditorCall27)(const void *, QContextMenuEvent *, int *);
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(tabletevent)
typedef void (*Cuteqdesigner_internal_ActionEditorCall28)(const void *, QTabletEvent *, int *);
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
typedef void (*Cuteqdesigner_internal_ActionEditorCall29)(const void *, QActionEvent *, int *);
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
typedef void (*Cuteqdesigner_internal_ActionEditorCall30)(const void *, QDragEnterEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*Cuteqdesigner_internal_ActionEditorCall31)(const void *, QDragMoveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*Cuteqdesigner_internal_ActionEditorCall32)(const void *, QDragLeaveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*Cuteqdesigner_internal_ActionEditorCall33)(const void *, QDropEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
typedef void (*Cuteqdesigner_internal_ActionEditorCall34)(const void *, QShowEvent *, int *);
typedef void (*Cuteqdesigner_internal_ActionEditorCall35)(const void *, QHideEvent *, int *);
typedef bool (*Cuteqdesigner_internal_ActionEditorCall36)(const void *, const QByteArray *, void *, qintptr *, int *);
typedef void (*Cuteqdesigner_internal_ActionEditorCall37)(const void *, QEvent *, int *);
typedef int (*Cuteqdesigner_internal_ActionEditorCall38)(const void *, int, int *);
typedef void (*Cuteqdesigner_internal_ActionEditorCall39)(const void *, QPainter *, int *);
typedef void * (*Cuteqdesigner_internal_ActionEditorCall40)(const void *, QPoint *, int *);
typedef void * (*Cuteqdesigner_internal_ActionEditorCall41)(const void *, int *);
typedef void (*Cuteqdesigner_internal_ActionEditorCall42)(const void *, QInputMethodEvent *, int *);
typedef const QVariant * (*Cuteqdesigner_internal_ActionEditorCall43)(const void *, int, int *);
typedef bool (*Cuteqdesigner_internal_ActionEditorCall44)(const void *, bool, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*Cuteqdesigner_internal_ActionEditorCall45)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_ActionEditorCall46)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_ActionEditorCall47)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_ActionEditorCall48)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_ActionEditorCall49)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_ActionEditorCall50)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class Cuteqdesigner_internal_ActionEditor : public qdesigner_internal::ActionEditor {
public:
  using qdesigner_internal::ActionEditor::ActionEditor;
  void *taken[51] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN30QDesignerActionEditorInterface13setFormWindowEP28QDesignerFormWindowInterface")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK30QDesignerActionEditorInterface4coreEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN30QDesignerActionEditorInterface12manageActionEP7QAction")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN30QDesignerActionEditorInterface14unmanageActionEP7QAction")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice7devTypeEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10setVisibleEb")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget8sizeHintEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget15minimumSizeHintEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget14heightForWidthEi")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget17hasHeightForWidthEv")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11paintEngineEv")) {
      taken[10] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QWidget15mousePressEventEP11QMouseEvent")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget17mouseReleaseEventEP11QMouseEvent")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget21mouseDoubleClickEventEP11QMouseEvent")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget14mouseMoveEventEP11QMouseEvent")) {
      taken[15] = call;
      return true;
    }
#if QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWidget10wheelEventEP11QWheelEvent")) {
      taken[16] = call;
      return true;
    }
#endif  // QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWidget13keyPressEventEP9QKeyEvent")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget15keyReleaseEventEP9QKeyEvent")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget12focusInEventEP11QFocusEvent")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget13focusOutEventEP11QFocusEvent")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10enterEventEP11QEnterEvent")) {
      taken[21] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10leaveEventEP6QEvent")) {
      taken[22] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10paintEventEP11QPaintEvent")) {
      taken[23] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget9moveEventEP10QMoveEvent")) {
      taken[24] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget11resizeEventEP12QResizeEvent")) {
      taken[25] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10closeEventEP11QCloseEvent")) {
      taken[26] = call;
      return true;
    }
#if !defined(QT_NO_CONTEXTMENU)
    if (!std::strcmp(key, "_ZN7QWidget16contextMenuEventEP17QContextMenuEvent")) {
      taken[27] = call;
      return true;
    }
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(tabletevent)
    if (!std::strcmp(key, "_ZN7QWidget11tabletEventEP12QTabletEvent")) {
      taken[28] = call;
      return true;
    }
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
    if (!std::strcmp(key, "_ZN7QWidget11actionEventEP12QActionEvent")) {
      taken[29] = call;
      return true;
    }
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget14dragEnterEventEP15QDragEnterEvent")) {
      taken[30] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget13dragMoveEventEP14QDragMoveEvent")) {
      taken[31] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget14dragLeaveEventEP15QDragLeaveEvent")) {
      taken[32] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget9dropEventEP10QDropEvent")) {
      taken[33] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget9showEventEP10QShowEvent")) {
      taken[34] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget9hideEventEP10QHideEvent")) {
      taken[35] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget11nativeEventERK10QByteArrayPvPx")) {
      taken[36] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget11changeEventEP6QEvent")) {
      taken[37] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice6metricENS_17PaintDeviceMetricE")) {
      taken[38] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11initPainterEP8QPainter")) {
      taken[39] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice10redirectedEP6QPoint")) {
      taken[40] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice13sharedPainterEv")) {
      taken[41] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget16inputMethodEventEP17QInputMethodEvent")) {
      taken[42] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget16inputMethodQueryEN2Qt16InputMethodQueryE")) {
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

  //  void qdesigner_internal::ActionEditor::setFormWindow(QDesignerFormWin
  //      dowInterface *formWindow)
  void setFormWindow(QDesignerFormWindowInterface *formWindow) override {
    if (taken[0]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ActionEditorCall0 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ActionEditorCall0>(taken[0]);
      cuteCall(this, formWindow, &cuteHandled);
      if (cuteHandled) return;
    }
    qdesigner_internal::ActionEditor::setFormWindow(formWindow);
  }

  //  QDesignerFormEditorInterface
  //      *qdesigner_internal::ActionEditor::core() const
  QDesignerFormEditorInterface *core() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ActionEditorCall1 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ActionEditorCall1>(taken[1]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QDesignerFormEditorInterface *>(cuteGiven);
    }
    return qdesigner_internal::ActionEditor::core();
  }

  //  void qdesigner_internal::ActionEditor::manageAction(QAction *action)
  void manageAction(QAction *action) override {
    if (taken[2]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ActionEditorCall2 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ActionEditorCall2>(taken[2]);
      cuteCall(this, action, &cuteHandled);
      if (cuteHandled) return;
    }
    qdesigner_internal::ActionEditor::manageAction(action);
  }

  //  void qdesigner_internal::ActionEditor::unmanageAction(QAction
  //      *action)
  void unmanageAction(QAction *action) override {
    if (taken[3]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ActionEditorCall3 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ActionEditorCall3>(taken[3]);
      cuteCall(this, action, &cuteHandled);
      if (cuteHandled) return;
    }
    qdesigner_internal::ActionEditor::unmanageAction(action);
  }

  //  int QWidget::devType() const
  int devType() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ActionEditorCall4 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ActionEditorCall4>(taken[4]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::devType();
  }

  //  void QWidget::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[5]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ActionEditorCall5 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ActionEditorCall5>(taken[5]);
      cuteCall(this, visible, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::setVisible(visible);
  }

  //  QSize QWidget::sizeHint() const
  QSize sizeHint() const override {
    if (taken[6]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ActionEditorCall6 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ActionEditorCall6>(taken[6]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::sizeHint();
  }

  //  QSize QWidget::minimumSizeHint() const
  QSize minimumSizeHint() const override {
    if (taken[7]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ActionEditorCall7 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ActionEditorCall7>(taken[7]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::minimumSizeHint();
  }

  //  int QWidget::heightForWidth(int a0) const
  int heightForWidth(int a0) const override {
    if (taken[8]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ActionEditorCall8 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ActionEditorCall8>(taken[8]);
      int cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::heightForWidth(a0);
  }

  //  bool QWidget::hasHeightForWidth() const
  bool hasHeightForWidth() const override {
    if (taken[9]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ActionEditorCall9 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ActionEditorCall9>(taken[9]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::hasHeightForWidth();
  }

  //  QPaintEngine *QWidget::paintEngine() const
  QPaintEngine *paintEngine() const override {
    if (taken[10]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ActionEditorCall10 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ActionEditorCall10>(taken[10]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintEngine *>(cuteGiven);
    }
    return QWidget::paintEngine();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QWidget::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[11]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ActionEditorCall11 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ActionEditorCall11>(taken[11]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  void QWidget::mousePressEvent(QMouseEvent *event)
  void mousePressEvent(QMouseEvent *event) override {
    if (taken[12]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ActionEditorCall12 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ActionEditorCall12>(taken[12]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mousePressEvent(event);
  }

  //  void QWidget::mouseReleaseEvent(QMouseEvent *event)
  void mouseReleaseEvent(QMouseEvent *event) override {
    if (taken[13]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ActionEditorCall13 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ActionEditorCall13>(taken[13]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseReleaseEvent(event);
  }

  //  void QWidget::mouseDoubleClickEvent(QMouseEvent *event)
  void mouseDoubleClickEvent(QMouseEvent *event) override {
    if (taken[14]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ActionEditorCall14 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ActionEditorCall14>(taken[14]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseDoubleClickEvent(event);
  }

  //  void QWidget::mouseMoveEvent(QMouseEvent *event)
  void mouseMoveEvent(QMouseEvent *event) override {
    if (taken[15]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ActionEditorCall15 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ActionEditorCall15>(taken[15]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseMoveEvent(event);
  }

#if QT_CONFIG(wheelevent)
  //  void QWidget::wheelEvent(QWheelEvent *event)
  void wheelEvent(QWheelEvent *event) override {
    if (taken[16]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ActionEditorCall16 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ActionEditorCall16>(taken[16]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::wheelEvent(event);
  }
#endif  // QT_CONFIG(wheelevent)

  //  void QWidget::keyPressEvent(QKeyEvent *event)
  void keyPressEvent(QKeyEvent *event) override {
    if (taken[17]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ActionEditorCall17 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ActionEditorCall17>(taken[17]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::keyPressEvent(event);
  }

  //  void QWidget::keyReleaseEvent(QKeyEvent *event)
  void keyReleaseEvent(QKeyEvent *event) override {
    if (taken[18]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ActionEditorCall18 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ActionEditorCall18>(taken[18]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::keyReleaseEvent(event);
  }

  //  void QWidget::focusInEvent(QFocusEvent *event)
  void focusInEvent(QFocusEvent *event) override {
    if (taken[19]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ActionEditorCall19 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ActionEditorCall19>(taken[19]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusInEvent(event);
  }

  //  void QWidget::focusOutEvent(QFocusEvent *event)
  void focusOutEvent(QFocusEvent *event) override {
    if (taken[20]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ActionEditorCall20 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ActionEditorCall20>(taken[20]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusOutEvent(event);
  }

  //  void QWidget::enterEvent(QEnterEvent *event)
  void enterEvent(QEnterEvent *event) override {
    if (taken[21]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ActionEditorCall21 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ActionEditorCall21>(taken[21]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::enterEvent(event);
  }

  //  void QWidget::leaveEvent(QEvent *event)
  void leaveEvent(QEvent *event) override {
    if (taken[22]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ActionEditorCall22 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ActionEditorCall22>(taken[22]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::leaveEvent(event);
  }

  //  void QWidget::paintEvent(QPaintEvent *event)
  void paintEvent(QPaintEvent *event) override {
    if (taken[23]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ActionEditorCall23 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ActionEditorCall23>(taken[23]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::paintEvent(event);
  }

  //  void QWidget::moveEvent(QMoveEvent *event)
  void moveEvent(QMoveEvent *event) override {
    if (taken[24]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ActionEditorCall24 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ActionEditorCall24>(taken[24]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::moveEvent(event);
  }

  //  void QWidget::resizeEvent(QResizeEvent *event)
  void resizeEvent(QResizeEvent *event) override {
    if (taken[25]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ActionEditorCall25 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ActionEditorCall25>(taken[25]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::resizeEvent(event);
  }

  //  void QWidget::closeEvent(QCloseEvent *event)
  void closeEvent(QCloseEvent *event) override {
    if (taken[26]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ActionEditorCall26 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ActionEditorCall26>(taken[26]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::closeEvent(event);
  }

#if !defined(QT_NO_CONTEXTMENU)
  //  void QWidget::contextMenuEvent(QContextMenuEvent *event)
  void contextMenuEvent(QContextMenuEvent *event) override {
    if (taken[27]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ActionEditorCall27 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ActionEditorCall27>(taken[27]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::contextMenuEvent(event);
  }
#endif  // !defined(QT_NO_CONTEXTMENU)

#if QT_CONFIG(tabletevent)
  //  void QWidget::tabletEvent(QTabletEvent *event)
  void tabletEvent(QTabletEvent *event) override {
    if (taken[28]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ActionEditorCall28 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ActionEditorCall28>(taken[28]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::tabletEvent(event);
  }
#endif  // QT_CONFIG(tabletevent)

#if !defined(QT_NO_ACTION)
  //  void QWidget::actionEvent(QActionEvent *event)
  void actionEvent(QActionEvent *event) override {
    if (taken[29]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ActionEditorCall29 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ActionEditorCall29>(taken[29]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::actionEvent(event);
  }
#endif  // !defined(QT_NO_ACTION)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragEnterEvent(QDragEnterEvent *event)
  void dragEnterEvent(QDragEnterEvent *event) override {
    if (taken[30]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ActionEditorCall30 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ActionEditorCall30>(taken[30]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragEnterEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragMoveEvent(QDragMoveEvent *event)
  void dragMoveEvent(QDragMoveEvent *event) override {
    if (taken[31]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ActionEditorCall31 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ActionEditorCall31>(taken[31]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragMoveEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragLeaveEvent(QDragLeaveEvent *event)
  void dragLeaveEvent(QDragLeaveEvent *event) override {
    if (taken[32]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ActionEditorCall32 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ActionEditorCall32>(taken[32]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragLeaveEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dropEvent(QDropEvent *event)
  void dropEvent(QDropEvent *event) override {
    if (taken[33]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ActionEditorCall33 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ActionEditorCall33>(taken[33]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dropEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

  //  void QWidget::showEvent(QShowEvent *event)
  void showEvent(QShowEvent *event) override {
    if (taken[34]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ActionEditorCall34 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ActionEditorCall34>(taken[34]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::showEvent(event);
  }

  //  void QWidget::hideEvent(QHideEvent *event)
  void hideEvent(QHideEvent *event) override {
    if (taken[35]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ActionEditorCall35 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ActionEditorCall35>(taken[35]);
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
    if (taken[36]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ActionEditorCall36 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ActionEditorCall36>(taken[36]);
      bool cuteGiven = cuteCall(this, &eventType, message, result, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::nativeEvent(eventType, message, result);
  }

  //  void QWidget::changeEvent(QEvent *a0)
  void changeEvent(QEvent *a0) override {
    if (taken[37]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ActionEditorCall37 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ActionEditorCall37>(taken[37]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::changeEvent(a0);
  }

  //  int QWidget::metric(PaintDeviceMetric a0) const
  int metric(QPaintDevice::PaintDeviceMetric a0) const override {
    if (taken[38]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ActionEditorCall38 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ActionEditorCall38>(taken[38]);
      int cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::metric(a0);
  }

  //  void QWidget::initPainter(QPainter *painter) const
  void initPainter(QPainter *painter) const override {
    if (taken[39]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ActionEditorCall39 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ActionEditorCall39>(taken[39]);
      cuteCall(this, painter, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::initPainter(painter);
  }

  //  QPaintDevice *QWidget::redirected(QPoint *offset) const
  QPaintDevice *redirected(QPoint *offset) const override {
    if (taken[40]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ActionEditorCall40 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ActionEditorCall40>(taken[40]);
      void * cuteGiven = cuteCall(this, offset, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintDevice *>(cuteGiven);
    }
    return QWidget::redirected(offset);
  }

  //  QPainter *QWidget::sharedPainter() const
  QPainter *sharedPainter() const override {
    if (taken[41]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ActionEditorCall41 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ActionEditorCall41>(taken[41]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPainter *>(cuteGiven);
    }
    return QWidget::sharedPainter();
  }

  //  void QWidget::inputMethodEvent(QInputMethodEvent *a0)
  void inputMethodEvent(QInputMethodEvent *a0) override {
    if (taken[42]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ActionEditorCall42 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ActionEditorCall42>(taken[42]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::inputMethodEvent(a0);
  }

  //  QVariant QWidget::inputMethodQuery(Qt::InputMethodQuery a0) const
  QVariant inputMethodQuery(Qt::InputMethodQuery a0) const override {
    if (taken[43]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ActionEditorCall43 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ActionEditorCall43>(taken[43]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::inputMethodQuery(a0);
  }

  //  bool QWidget::focusNextPrevChild(bool next)
  bool focusNextPrevChild(bool next) override {
    if (taken[44]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_ActionEditorCall44 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ActionEditorCall44>(taken[44]);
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
      Cuteqdesigner_internal_ActionEditorCall45 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ActionEditorCall45>(taken[45]);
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
      Cuteqdesigner_internal_ActionEditorCall46 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ActionEditorCall46>(taken[46]);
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
      Cuteqdesigner_internal_ActionEditorCall47 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ActionEditorCall47>(taken[47]);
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
      Cuteqdesigner_internal_ActionEditorCall48 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ActionEditorCall48>(taken[48]);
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
      Cuteqdesigner_internal_ActionEditorCall49 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ActionEditorCall49>(taken[49]);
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
      Cuteqdesigner_internal_ActionEditorCall50 cuteCall = reinterpret_cast<Cuteqdesigner_internal_ActionEditorCall50>(taken[50]);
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
    return cuteClassMeta ? cuteClassMeta : qdesigner_internal::ActionEditor::metaObject();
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
    return qdesigner_internal::ActionEditor::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *qdesigner_internal::ActionEditor::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK18qdesigner_internal12ActionEditor10metaObjectEv(
    const qdesigner_internal::ActionEditor *self) {
  return self->metaObject();
}

//  void *qdesigner_internal::ActionEditor::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN18qdesigner_internal12ActionEditor11qt_metacastEPKc(
    qdesigner_internal::ActionEditor *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int qdesigner_internal::ActionEditor::qt_metacall(QMetaObject::Call a0,
//      int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN18qdesigner_internal12ActionEditor11qt_metacallEN11QMetaObject4CallEiPPv(
    qdesigner_internal::ActionEditor *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString qdesigner_internal::ActionEditor::tr(const char *s, const char
//      *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18qdesigner_internal12ActionEditor2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(qdesigner_internal::ActionEditor::tr(s, c, n));
}

//  qdesigner_internal::ActionEditor::ActionEditor(QDesignerFormEditorInterfa
//      ce *core, QWidget *parent, Qt::WindowFlags flags)
extern "C" Q_DECL_EXPORT
qdesigner_internal::ActionEditor *ritual_ZN18qdesigner_internal12ActionEditorC1EP28QDesignerFormEditorInterfaceP7QWidget6QFlagsIN2Qt10WindowTypeEE(
    QDesignerFormEditorInterface *core,
    QWidget *parent,
    int flags) {
  return new Cuteqdesigner_internal_ActionEditor(
      core,
      parent,
      QFlags<Qt::WindowType>::fromInt(flags));
}

//  qdesigner_internal::ActionEditor::~ActionEditor()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal12ActionEditorD1Ev(
    qdesigner_internal::ActionEditor *self) {
  delete self;
}

//  QDesignerFormWindowInterface
//      *qdesigner_internal::ActionEditor::formWindow() const
extern "C" Q_DECL_EXPORT
QDesignerFormWindowInterface *ritual_ZNK18qdesigner_internal12ActionEditor10formWindowEv(
    const qdesigner_internal::ActionEditor *self) {
  return self->formWindow();
}

//  void qdesigner_internal::ActionEditor::setFormWindow(QDesignerFormWindowI
//      nterface *formWindow)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal12ActionEditor13setFormWindowEP28QDesignerFormWindowInterface(
    qdesigner_internal::ActionEditor *self,
    QDesignerFormWindowInterface *formWindow) {
  self->setFormWindow(formWindow);
}

//  QDesignerFormEditorInterface *qdesigner_internal::ActionEditor::core()
//      const
extern "C" Q_DECL_EXPORT
QDesignerFormEditorInterface *ritual_ZNK18qdesigner_internal12ActionEditor4coreEv(
    const qdesigner_internal::ActionEditor *self) {
  return self->core();
}

//  QAction *qdesigner_internal::ActionEditor::actionNew() const
extern "C" Q_DECL_EXPORT
QAction *ritual_ZNK18qdesigner_internal12ActionEditor9actionNewEv(
    const qdesigner_internal::ActionEditor *self) {
  return self->actionNew();
}

//  QAction *qdesigner_internal::ActionEditor::actionDelete() const
extern "C" Q_DECL_EXPORT
QAction *ritual_ZNK18qdesigner_internal12ActionEditor12actionDeleteEv(
    const qdesigner_internal::ActionEditor *self) {
  return self->actionDelete();
}

//  QString qdesigner_internal::ActionEditor::filter() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18qdesigner_internal12ActionEditor6filterEv(
    const qdesigner_internal::ActionEditor *self) {
  return new QString(self->filter());
}

//  void qdesigner_internal::ActionEditor::manageAction(QAction *action)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal12ActionEditor12manageActionEP7QAction(
    qdesigner_internal::ActionEditor *self,
    QAction *action) {
  self->manageAction(action);
}

//  void qdesigner_internal::ActionEditor::unmanageAction(QAction *action)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal12ActionEditor14unmanageActionEP7QAction(
    qdesigner_internal::ActionEditor *self,
    QAction *action) {
  self->unmanageAction(action);
}

//  ObjectNamingMode qdesigner_internal::ActionEditor::objectNamingMode()
extern "C" Q_DECL_EXPORT
qdesigner_internal::ObjectNamingMode ritual_ZN18qdesigner_internal12ActionEditor16objectNamingModeEv() {
  return qdesigner_internal::ActionEditor::objectNamingMode();
}

//  void
//      qdesigner_internal::ActionEditor::setObjectNamingMode(ObjectNamingMod
//      e n)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal12ActionEditor19setObjectNamingModeENS_16ObjectNamingModeE(
    qdesigner_internal::ObjectNamingMode n) {
  qdesigner_internal::ActionEditor::setObjectNamingMode(n);
}

//  QString qdesigner_internal::ActionEditor::actionTextToName(const QString
//      &text, const QString &prefix)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18qdesigner_internal12ActionEditor16actionTextToNameERK7QStringS3_(
    const QString *text,
    const QString *prefix) {
  return new QString(
      qdesigner_internal::ActionEditor::actionTextToName(
          *text,
          *prefix));
}

//  QToolButton
//      *qdesigner_internal::ActionEditor::createConfigureMenuButton(const
//      QString &t, QMenu **ptrToMenu)
extern "C" Q_DECL_EXPORT
QToolButton *ritual_ZN18qdesigner_internal12ActionEditor25createConfigureMenuButtonERK7QStringPP5QMenu(
    const QString *t,
    QMenu **ptrToMenu) {
  return qdesigner_internal::ActionEditor::createConfigureMenuButton(
      *t,
      ptrToMenu);
}

//  void qdesigner_internal::ActionEditor::setFilter(const QString &filter)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal12ActionEditor9setFilterERK7QString(
    qdesigner_internal::ActionEditor *self,
    const QString *filter) {
  self->setFilter(*filter);
}

//  void qdesigner_internal::ActionEditor::mainContainerChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal12ActionEditor20mainContainerChangedEv(
    qdesigner_internal::ActionEditor *self) {
  self->mainContainerChanged();
}

//  void qdesigner_internal::ActionEditor::clearSelection()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal12ActionEditor14clearSelectionEv(
    qdesigner_internal::ActionEditor *self) {
  self->clearSelection();
}

//  void qdesigner_internal::ActionEditor::selectAction(QAction *a)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal12ActionEditor12selectActionEP7QAction(
    qdesigner_internal::ActionEditor *self,
    QAction *a) {
  self->selectAction(a);
}

//  void qdesigner_internal::ActionEditor::slotCurrentItemChanged(QAction
//      *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal12ActionEditor22slotCurrentItemChangedEP7QAction(
    qdesigner_internal::ActionEditor *self,
    QAction *item) {
  self->slotCurrentItemChanged(item);
}

//  void qdesigner_internal::ActionEditor::slotSelectionChanged(const
//      QItemSelection &selected, const QItemSelection &deselected)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal12ActionEditor20slotSelectionChangedERK14QItemSelectionS3_(
    qdesigner_internal::ActionEditor *self,
    const QItemSelection *selected,
    const QItemSelection *deselected) {
  self->slotSelectionChanged(*selected, *deselected);
}

//  void qdesigner_internal::ActionEditor::editAction(QAction *item, int
//      column)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal12ActionEditor10editActionEP7QActioni(
    qdesigner_internal::ActionEditor *self,
    QAction *item,
    int column) {
  self->editAction(item, column);
}

//  void qdesigner_internal::ActionEditor::editCurrentAction()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal12ActionEditor17editCurrentActionEv(
    qdesigner_internal::ActionEditor *self) {
  self->editCurrentAction();
}

//  void qdesigner_internal::ActionEditor::navigateToSlotCurrentAction()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal12ActionEditor27navigateToSlotCurrentActionEv(
    qdesigner_internal::ActionEditor *self) {
  self->navigateToSlotCurrentAction();
}

//  void qdesigner_internal::ActionEditor::slotActionChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal12ActionEditor17slotActionChangedEv(
    qdesigner_internal::ActionEditor *self) {
  self->slotActionChanged();
}

//  void qdesigner_internal::ActionEditor::slotNewAction()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal12ActionEditor13slotNewActionEv(
    qdesigner_internal::ActionEditor *self) {
  self->slotNewAction();
}

//  void qdesigner_internal::ActionEditor::slotDelete()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal12ActionEditor10slotDeleteEv(
    qdesigner_internal::ActionEditor *self) {
  self->slotDelete();
}

//  void qdesigner_internal::ActionEditor::resourceImageDropped(const QString
//      &path, QAction *action)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal12ActionEditor20resourceImageDroppedERK7QStringP7QAction(
    qdesigner_internal::ActionEditor *self,
    const QString *path,
    QAction *action) {
  self->resourceImageDropped(*path, action);
}

//  void qdesigner_internal::ActionEditor::slotContextMenuRequested(QContextM
//      enuEvent *a0, QAction *a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal12ActionEditor24slotContextMenuRequestedEP17QContextMenuEventP7QAction(
    qdesigner_internal::ActionEditor *self,
    QContextMenuEvent *a0,
    QAction *a1) {
  self->slotContextMenuRequested(a0, a1);
}

//  void qdesigner_internal::ActionEditor::slotViewMode(QAction *a)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal12ActionEditor12slotViewModeEP7QAction(
    qdesigner_internal::ActionEditor *self,
    QAction *a) {
  self->slotViewMode(a);
}

//  void qdesigner_internal::ActionEditor::slotSelectAssociatedWidget(QWidget
//      *w)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal12ActionEditor26slotSelectAssociatedWidgetEP7QWidget(
    qdesigner_internal::ActionEditor *self,
    QWidget *w) {
  self->slotSelectAssociatedWidget(w);
}

#if QT_CONFIG(clipboard)
//  void qdesigner_internal::ActionEditor::slotCopy()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal12ActionEditor8slotCopyEv(
    qdesigner_internal::ActionEditor *self) {
  self->slotCopy();
}
#endif  // QT_CONFIG(clipboard)

#if QT_CONFIG(clipboard)
//  void qdesigner_internal::ActionEditor::slotCut()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal12ActionEditor7slotCutEv(
    qdesigner_internal::ActionEditor *self) {
  self->slotCut();
}
#endif  // QT_CONFIG(clipboard)

#if QT_CONFIG(clipboard)
//  void qdesigner_internal::ActionEditor::slotPaste()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal12ActionEditor9slotPasteEv(
    qdesigner_internal::ActionEditor *self) {
  self->slotPaste();
}
#endif  // QT_CONFIG(clipboard)

//  void qdesigner_internal::ActionEditor::itemActivated(QAction *item, int
//      column)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal12ActionEditor13itemActivatedEP7QActioni(
    qdesigner_internal::ActionEditor *self,
    QAction *item,
    int column) {
  self->itemActivated(item, column);
}

//  void qdesigner_internal::ActionEditor::contextMenuRequested(QMenu *menu,
//      QAction *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal12ActionEditor20contextMenuRequestedEP5QMenuP7QAction(
    qdesigner_internal::ActionEditor *self,
    QMenu *menu,
    QAction *item) {
  self->contextMenuRequested(menu, item);
}

//  void qdesigner_internal::ActionEditor::deleteActions(QDesignerFormWindowI
//      nterface *formWindow, const ActionList &a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal12ActionEditor13deleteActionsEP28QDesignerFormWindowInterfaceRK5QListIP7QActionE(
    qdesigner_internal::ActionEditor *self,
    QDesignerFormWindowInterface *formWindow,
    const QList<QAction *> *a1) {
  self->deleteActions(formWindow, *a1);
}

#if QT_CONFIG(clipboard)
//  void qdesigner_internal::ActionEditor::copyActions(QDesignerFormWindowInt
//      erface *formWindow, const ActionList &a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal12ActionEditor11copyActionsEP28QDesignerFormWindowInterfaceRK5QListIP7QActionE(
    qdesigner_internal::ActionEditor *self,
    QDesignerFormWindowInterface *formWindow,
    const QList<QAction *> *a1) {
  self->copyActions(formWindow, *a1);
}
#endif  // QT_CONFIG(clipboard)

//  void qdesigner_internal::ActionEditor::restoreSettings()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal12ActionEditor15restoreSettingsEv(
    qdesigner_internal::ActionEditor *self) {
  self->restoreSettings();
}

//  void qdesigner_internal::ActionEditor::saveSettings()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal12ActionEditor12saveSettingsEv(
    qdesigner_internal::ActionEditor *self) {
  self->saveSettings();
}

//  void qdesigner_internal::ActionEditor::updateViewModeActions()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal12ActionEditor21updateViewModeActionsEv(
    qdesigner_internal::ActionEditor *self) {
  self->updateViewModeActions();
}

//  a Python function taken by a Cuteqdesigner_internal_ActionEditor, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_qdesigner_internal_ActionEditor(
    qdesigner_internal::ActionEditor *self,
    const char *key,
    void *call) {
  return static_cast<Cuteqdesigner_internal_ActionEditor *>(self)->take(key, call);
}

//  the method list moc wrote for qdesigner_internal::ActionEditor, for the
//      extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_qdesigner_internal_ActionEditor() {
  return &qdesigner_internal::ActionEditor::staticMetaObject;
}

//  void qdesigner_internal::ActionEditor::setFormWindow(QDesignerFormWindowI
//      nterface *formWindow)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal12ActionEditor13setFormWindowEP28QDesignerFormWindowInterface(
    qdesigner_internal::ActionEditor *self,
    QDesignerFormWindowInterface *formWindow) {
  self->qdesigner_internal::ActionEditor::setFormWindow(formWindow);
}

//  QDesignerFormEditorInterface *qdesigner_internal::ActionEditor::core()
//      const
extern "C" Q_DECL_EXPORT
QDesignerFormEditorInterface *ritual_own_ZNK18qdesigner_internal12ActionEditor4coreEv(
    const qdesigner_internal::ActionEditor *self) {
  return self->qdesigner_internal::ActionEditor::core();
}

//  void qdesigner_internal::ActionEditor::manageAction(QAction *action)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal12ActionEditor12manageActionEP7QAction(
    qdesigner_internal::ActionEditor *self,
    QAction *action) {
  self->qdesigner_internal::ActionEditor::manageAction(action);
}

//  void qdesigner_internal::ActionEditor::unmanageAction(QAction *action)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal12ActionEditor14unmanageActionEP7QAction(
    qdesigner_internal::ActionEditor *self,
    QAction *action) {
  self->qdesigner_internal::ActionEditor::unmanageAction(action);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QDesignerFormEditorInterface *
//      qdesigner_internal::ActionEditor::m_core
extern "C" Q_DECL_EXPORT
QDesignerFormEditorInterface *ritual_get_18qdesigner_internal12ActionEditor6m_core(
    qdesigner_internal::ActionEditor *self) {
  return self->m_core;
}

//  writes the data member QDesignerFormEditorInterface *
//      qdesigner_internal::ActionEditor::m_core
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal12ActionEditor6m_core(
    qdesigner_internal::ActionEditor *self,
    QDesignerFormEditorInterface *value) {
  self->m_core = value;
}

//  reads the data member QListWidget *
//      qdesigner_internal::ActionEditor::m_actionGroups
extern "C" Q_DECL_EXPORT
QListWidget *ritual_get_18qdesigner_internal12ActionEditor14m_actionGroups(
    qdesigner_internal::ActionEditor *self) {
  return self->m_actionGroups;
}

//  writes the data member QListWidget *
//      qdesigner_internal::ActionEditor::m_actionGroups
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal12ActionEditor14m_actionGroups(
    qdesigner_internal::ActionEditor *self,
    QListWidget *value) {
  self->m_actionGroups = value;
}

//  reads the data member ActionView *
//      qdesigner_internal::ActionEditor::m_actionView
extern "C" Q_DECL_EXPORT
qdesigner_internal::ActionView *ritual_get_18qdesigner_internal12ActionEditor12m_actionView(
    qdesigner_internal::ActionEditor *self) {
  return self->m_actionView;
}

//  writes the data member ActionView *
//      qdesigner_internal::ActionEditor::m_actionView
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal12ActionEditor12m_actionView(
    qdesigner_internal::ActionEditor *self,
    qdesigner_internal::ActionView *value) {
  self->m_actionView = value;
}

//  reads the data member QAction *
//      qdesigner_internal::ActionEditor::m_actionNew
extern "C" Q_DECL_EXPORT
QAction *ritual_get_18qdesigner_internal12ActionEditor11m_actionNew(
    qdesigner_internal::ActionEditor *self) {
  return self->m_actionNew;
}

//  writes the data member QAction *
//      qdesigner_internal::ActionEditor::m_actionNew
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal12ActionEditor11m_actionNew(
    qdesigner_internal::ActionEditor *self,
    QAction *value) {
  self->m_actionNew = value;
}

//  reads the data member QAction *
//      qdesigner_internal::ActionEditor::m_actionEdit
extern "C" Q_DECL_EXPORT
QAction *ritual_get_18qdesigner_internal12ActionEditor12m_actionEdit(
    qdesigner_internal::ActionEditor *self) {
  return self->m_actionEdit;
}

//  writes the data member QAction *
//      qdesigner_internal::ActionEditor::m_actionEdit
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal12ActionEditor12m_actionEdit(
    qdesigner_internal::ActionEditor *self,
    QAction *value) {
  self->m_actionEdit = value;
}

//  reads the data member QAction *
//      qdesigner_internal::ActionEditor::m_actionNavigateToSlot
extern "C" Q_DECL_EXPORT
QAction *ritual_get_18qdesigner_internal12ActionEditor22m_actionNavigateToSlot(
    qdesigner_internal::ActionEditor *self) {
  return self->m_actionNavigateToSlot;
}

//  writes the data member QAction *
//      qdesigner_internal::ActionEditor::m_actionNavigateToSlot
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal12ActionEditor22m_actionNavigateToSlot(
    qdesigner_internal::ActionEditor *self,
    QAction *value) {
  self->m_actionNavigateToSlot = value;
}

#if QT_CONFIG(clipboard)
//  reads the data member QAction *
//      qdesigner_internal::ActionEditor::m_actionCopy
extern "C" Q_DECL_EXPORT
QAction *ritual_get_18qdesigner_internal12ActionEditor12m_actionCopy(
    qdesigner_internal::ActionEditor *self) {
  return self->m_actionCopy;
}
#endif  // QT_CONFIG(clipboard)

#if QT_CONFIG(clipboard)
//  writes the data member QAction *
//      qdesigner_internal::ActionEditor::m_actionCopy
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal12ActionEditor12m_actionCopy(
    qdesigner_internal::ActionEditor *self,
    QAction *value) {
  self->m_actionCopy = value;
}
#endif  // QT_CONFIG(clipboard)

#if QT_CONFIG(clipboard)
//  reads the data member QAction *
//      qdesigner_internal::ActionEditor::m_actionCut
extern "C" Q_DECL_EXPORT
QAction *ritual_get_18qdesigner_internal12ActionEditor11m_actionCut(
    qdesigner_internal::ActionEditor *self) {
  return self->m_actionCut;
}
#endif  // QT_CONFIG(clipboard)

#if QT_CONFIG(clipboard)
//  writes the data member QAction *
//      qdesigner_internal::ActionEditor::m_actionCut
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal12ActionEditor11m_actionCut(
    qdesigner_internal::ActionEditor *self,
    QAction *value) {
  self->m_actionCut = value;
}
#endif  // QT_CONFIG(clipboard)

#if QT_CONFIG(clipboard)
//  reads the data member QAction *
//      qdesigner_internal::ActionEditor::m_actionPaste
extern "C" Q_DECL_EXPORT
QAction *ritual_get_18qdesigner_internal12ActionEditor13m_actionPaste(
    qdesigner_internal::ActionEditor *self) {
  return self->m_actionPaste;
}
#endif  // QT_CONFIG(clipboard)

#if QT_CONFIG(clipboard)
//  writes the data member QAction *
//      qdesigner_internal::ActionEditor::m_actionPaste
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal12ActionEditor13m_actionPaste(
    qdesigner_internal::ActionEditor *self,
    QAction *value) {
  self->m_actionPaste = value;
}
#endif  // QT_CONFIG(clipboard)

//  reads the data member QAction *
//      qdesigner_internal::ActionEditor::m_actionSelectAll
extern "C" Q_DECL_EXPORT
QAction *ritual_get_18qdesigner_internal12ActionEditor17m_actionSelectAll(
    qdesigner_internal::ActionEditor *self) {
  return self->m_actionSelectAll;
}

//  writes the data member QAction *
//      qdesigner_internal::ActionEditor::m_actionSelectAll
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal12ActionEditor17m_actionSelectAll(
    qdesigner_internal::ActionEditor *self,
    QAction *value) {
  self->m_actionSelectAll = value;
}

//  reads the data member QAction *
//      qdesigner_internal::ActionEditor::m_actionDelete
extern "C" Q_DECL_EXPORT
QAction *ritual_get_18qdesigner_internal12ActionEditor14m_actionDelete(
    qdesigner_internal::ActionEditor *self) {
  return self->m_actionDelete;
}

//  writes the data member QAction *
//      qdesigner_internal::ActionEditor::m_actionDelete
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal12ActionEditor14m_actionDelete(
    qdesigner_internal::ActionEditor *self,
    QAction *value) {
  self->m_actionDelete = value;
}

//  reads the data member QActionGroup *
//      qdesigner_internal::ActionEditor::m_viewModeGroup
extern "C" Q_DECL_EXPORT
QActionGroup *ritual_get_18qdesigner_internal12ActionEditor15m_viewModeGroup(
    qdesigner_internal::ActionEditor *self) {
  return self->m_viewModeGroup;
}

//  writes the data member QActionGroup *
//      qdesigner_internal::ActionEditor::m_viewModeGroup
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal12ActionEditor15m_viewModeGroup(
    qdesigner_internal::ActionEditor *self,
    QActionGroup *value) {
  self->m_viewModeGroup = value;
}

//  reads the data member QAction *
//      qdesigner_internal::ActionEditor::m_iconViewAction
extern "C" Q_DECL_EXPORT
QAction *ritual_get_18qdesigner_internal12ActionEditor16m_iconViewAction(
    qdesigner_internal::ActionEditor *self) {
  return self->m_iconViewAction;
}

//  writes the data member QAction *
//      qdesigner_internal::ActionEditor::m_iconViewAction
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal12ActionEditor16m_iconViewAction(
    qdesigner_internal::ActionEditor *self,
    QAction *value) {
  self->m_iconViewAction = value;
}

//  reads the data member QAction *
//      qdesigner_internal::ActionEditor::m_listViewAction
extern "C" Q_DECL_EXPORT
QAction *ritual_get_18qdesigner_internal12ActionEditor16m_listViewAction(
    qdesigner_internal::ActionEditor *self) {
  return self->m_listViewAction;
}

//  writes the data member QAction *
//      qdesigner_internal::ActionEditor::m_listViewAction
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal12ActionEditor16m_listViewAction(
    qdesigner_internal::ActionEditor *self,
    QAction *value) {
  self->m_listViewAction = value;
}

//  reads the data member QString qdesigner_internal::ActionEditor::m_filter
extern "C" Q_DECL_EXPORT
QString *ritual_get_18qdesigner_internal12ActionEditor8m_filter(
    qdesigner_internal::ActionEditor *self) {
  return new QString(self->m_filter);
}

//  writes the data member QString qdesigner_internal::ActionEditor::m_filter
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal12ActionEditor8m_filter(
    qdesigner_internal::ActionEditor *self,
    const QString *value) {
  self->m_filter = *value;
}

//  reads the data member QWidget *
//      qdesigner_internal::ActionEditor::m_filterWidget
extern "C" Q_DECL_EXPORT
QWidget *ritual_get_18qdesigner_internal12ActionEditor14m_filterWidget(
    qdesigner_internal::ActionEditor *self) {
  return self->m_filterWidget;
}

//  writes the data member QWidget *
//      qdesigner_internal::ActionEditor::m_filterWidget
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal12ActionEditor14m_filterWidget(
    qdesigner_internal::ActionEditor *self,
    QWidget *value) {
  self->m_filterWidget = value;
}

//  reads the data member bool
//      qdesigner_internal::ActionEditor::m_withinSelectAction
extern "C" Q_DECL_EXPORT
bool ritual_get_18qdesigner_internal12ActionEditor20m_withinSelectAction(
    qdesigner_internal::ActionEditor *self) {
  return self->m_withinSelectAction;
}

//  writes the data member bool
//      qdesigner_internal::ActionEditor::m_withinSelectAction
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal12ActionEditor20m_withinSelectAction(
    qdesigner_internal::ActionEditor *self,
    bool value) {
  self->m_withinSelectAction = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtDesigner/abstractformwindow.h>

//  reads the data member QPointer<QDesignerFormWindowInterface>
//      qdesigner_internal::ActionEditor::m_formWindow
extern "C" Q_DECL_EXPORT
QDesignerFormWindowInterface *ritual_get_18qdesigner_internal12ActionEditor12m_formWindow(
    qdesigner_internal::ActionEditor *self) {
  return (self->m_formWindow).data();
}

//  writes the data member QPointer<QDesignerFormWindowInterface>
//      qdesigner_internal::ActionEditor::m_formWindow
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal12ActionEditor12m_formWindow(
    qdesigner_internal::ActionEditor *self,
    QDesignerFormWindowInterface *value) {
  self->m_formWindow = QPointer<QDesignerFormWindowInterface>(value);
}
