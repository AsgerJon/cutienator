//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/qdesigner_objectinspector_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/qdesigner_objectinspector_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qsize.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A qdesigner_internal::QDesignerObjectInspector that Python can take functions over in. Every qdesigner_internal::QDesignerObjectInspector
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*Cuteqdesigner_internal_QDesignerObjectInspectorCall0)(const void *, QObject *, int *);
typedef void (*Cuteqdesigner_internal_QDesignerObjectInspectorCall1)(const void *, qdesigner_internal::Selection *, int *);
typedef void (*Cuteqdesigner_internal_QDesignerObjectInspectorCall2)(const void *, int *);
typedef void (*Cuteqdesigner_internal_QDesignerObjectInspectorCall3)(const void *, int *);
typedef void * (*Cuteqdesigner_internal_QDesignerObjectInspectorCall4)(const void *, int *);
typedef void (*Cuteqdesigner_internal_QDesignerObjectInspectorCall5)(const void *, QDesignerFormWindowInterface *, int *);
typedef int (*Cuteqdesigner_internal_QDesignerObjectInspectorCall6)(const void *, int *);
typedef void (*Cuteqdesigner_internal_QDesignerObjectInspectorCall7)(const void *, bool, int *);
typedef const QSize * (*Cuteqdesigner_internal_QDesignerObjectInspectorCall8)(const void *, int *);
typedef const QSize * (*Cuteqdesigner_internal_QDesignerObjectInspectorCall9)(const void *, int *);
typedef int (*Cuteqdesigner_internal_QDesignerObjectInspectorCall10)(const void *, int, int *);
typedef bool (*Cuteqdesigner_internal_QDesignerObjectInspectorCall11)(const void *, int *);
typedef void * (*Cuteqdesigner_internal_QDesignerObjectInspectorCall12)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*Cuteqdesigner_internal_QDesignerObjectInspectorCall13)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_QDesignerObjectInspectorCall14)(const void *, QMouseEvent *, int *);
typedef void (*Cuteqdesigner_internal_QDesignerObjectInspectorCall15)(const void *, QMouseEvent *, int *);
typedef void (*Cuteqdesigner_internal_QDesignerObjectInspectorCall16)(const void *, QMouseEvent *, int *);
typedef void (*Cuteqdesigner_internal_QDesignerObjectInspectorCall17)(const void *, QMouseEvent *, int *);
#if QT_CONFIG(wheelevent)
typedef void (*Cuteqdesigner_internal_QDesignerObjectInspectorCall18)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(wheelevent)
typedef void (*Cuteqdesigner_internal_QDesignerObjectInspectorCall19)(const void *, QKeyEvent *, int *);
typedef void (*Cuteqdesigner_internal_QDesignerObjectInspectorCall20)(const void *, QKeyEvent *, int *);
typedef void (*Cuteqdesigner_internal_QDesignerObjectInspectorCall21)(const void *, QFocusEvent *, int *);
typedef void (*Cuteqdesigner_internal_QDesignerObjectInspectorCall22)(const void *, QFocusEvent *, int *);
typedef void (*Cuteqdesigner_internal_QDesignerObjectInspectorCall23)(const void *, QEnterEvent *, int *);
typedef void (*Cuteqdesigner_internal_QDesignerObjectInspectorCall24)(const void *, QEvent *, int *);
typedef void (*Cuteqdesigner_internal_QDesignerObjectInspectorCall25)(const void *, QPaintEvent *, int *);
typedef void (*Cuteqdesigner_internal_QDesignerObjectInspectorCall26)(const void *, QMoveEvent *, int *);
typedef void (*Cuteqdesigner_internal_QDesignerObjectInspectorCall27)(const void *, QResizeEvent *, int *);
typedef void (*Cuteqdesigner_internal_QDesignerObjectInspectorCall28)(const void *, QCloseEvent *, int *);
#if !defined(QT_NO_CONTEXTMENU)
typedef void (*Cuteqdesigner_internal_QDesignerObjectInspectorCall29)(const void *, QContextMenuEvent *, int *);
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(tabletevent)
typedef void (*Cuteqdesigner_internal_QDesignerObjectInspectorCall30)(const void *, QTabletEvent *, int *);
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
typedef void (*Cuteqdesigner_internal_QDesignerObjectInspectorCall31)(const void *, QActionEvent *, int *);
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
typedef void (*Cuteqdesigner_internal_QDesignerObjectInspectorCall32)(const void *, QDragEnterEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*Cuteqdesigner_internal_QDesignerObjectInspectorCall33)(const void *, QDragMoveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*Cuteqdesigner_internal_QDesignerObjectInspectorCall34)(const void *, QDragLeaveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*Cuteqdesigner_internal_QDesignerObjectInspectorCall35)(const void *, QDropEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
typedef void (*Cuteqdesigner_internal_QDesignerObjectInspectorCall36)(const void *, QShowEvent *, int *);
typedef void (*Cuteqdesigner_internal_QDesignerObjectInspectorCall37)(const void *, QHideEvent *, int *);
typedef bool (*Cuteqdesigner_internal_QDesignerObjectInspectorCall38)(const void *, const QByteArray *, void *, qintptr *, int *);
typedef void (*Cuteqdesigner_internal_QDesignerObjectInspectorCall39)(const void *, QEvent *, int *);
typedef int (*Cuteqdesigner_internal_QDesignerObjectInspectorCall40)(const void *, int, int *);
typedef void (*Cuteqdesigner_internal_QDesignerObjectInspectorCall41)(const void *, QPainter *, int *);
typedef void * (*Cuteqdesigner_internal_QDesignerObjectInspectorCall42)(const void *, QPoint *, int *);
typedef void * (*Cuteqdesigner_internal_QDesignerObjectInspectorCall43)(const void *, int *);
typedef void (*Cuteqdesigner_internal_QDesignerObjectInspectorCall44)(const void *, QInputMethodEvent *, int *);
typedef const QVariant * (*Cuteqdesigner_internal_QDesignerObjectInspectorCall45)(const void *, int, int *);
typedef bool (*Cuteqdesigner_internal_QDesignerObjectInspectorCall46)(const void *, bool, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*Cuteqdesigner_internal_QDesignerObjectInspectorCall47)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_QDesignerObjectInspectorCall48)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_QDesignerObjectInspectorCall49)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_QDesignerObjectInspectorCall50)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_QDesignerObjectInspectorCall51)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_QDesignerObjectInspectorCall52)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class Cuteqdesigner_internal_QDesignerObjectInspector : public qdesigner_internal::QDesignerObjectInspector {
public:
  using qdesigner_internal::QDesignerObjectInspector::QDesignerObjectInspector;
  void *taken[53] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN18qdesigner_internal24QDesignerObjectInspector12selectObjectEP7QObject")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK18qdesigner_internal24QDesignerObjectInspector12getSelectionERNS_9SelectionE")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18qdesigner_internal24QDesignerObjectInspector14clearSelectionEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18qdesigner_internal24QDesignerObjectInspector20mainContainerChangedEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK33QDesignerObjectInspectorInterface4coreEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN33QDesignerObjectInspectorInterface13setFormWindowEP28QDesignerFormWindowInterface")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice7devTypeEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10setVisibleEb")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget8sizeHintEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget15minimumSizeHintEv")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget14heightForWidthEi")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget17hasHeightForWidthEv")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11paintEngineEv")) {
      taken[12] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QWidget15mousePressEventEP11QMouseEvent")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget17mouseReleaseEventEP11QMouseEvent")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget21mouseDoubleClickEventEP11QMouseEvent")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget14mouseMoveEventEP11QMouseEvent")) {
      taken[17] = call;
      return true;
    }
#if QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWidget10wheelEventEP11QWheelEvent")) {
      taken[18] = call;
      return true;
    }
#endif  // QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWidget13keyPressEventEP9QKeyEvent")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget15keyReleaseEventEP9QKeyEvent")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget12focusInEventEP11QFocusEvent")) {
      taken[21] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget13focusOutEventEP11QFocusEvent")) {
      taken[22] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10enterEventEP11QEnterEvent")) {
      taken[23] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10leaveEventEP6QEvent")) {
      taken[24] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10paintEventEP11QPaintEvent")) {
      taken[25] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget9moveEventEP10QMoveEvent")) {
      taken[26] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget11resizeEventEP12QResizeEvent")) {
      taken[27] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10closeEventEP11QCloseEvent")) {
      taken[28] = call;
      return true;
    }
#if !defined(QT_NO_CONTEXTMENU)
    if (!std::strcmp(key, "_ZN7QWidget16contextMenuEventEP17QContextMenuEvent")) {
      taken[29] = call;
      return true;
    }
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(tabletevent)
    if (!std::strcmp(key, "_ZN7QWidget11tabletEventEP12QTabletEvent")) {
      taken[30] = call;
      return true;
    }
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
    if (!std::strcmp(key, "_ZN7QWidget11actionEventEP12QActionEvent")) {
      taken[31] = call;
      return true;
    }
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget14dragEnterEventEP15QDragEnterEvent")) {
      taken[32] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget13dragMoveEventEP14QDragMoveEvent")) {
      taken[33] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget14dragLeaveEventEP15QDragLeaveEvent")) {
      taken[34] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget9dropEventEP10QDropEvent")) {
      taken[35] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget9showEventEP10QShowEvent")) {
      taken[36] = call;
      return true;
    }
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
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[47] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[48] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[49] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[50] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[51] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[52] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  bool
  //      qdesigner_internal::QDesignerObjectInspector::selectObject(QObjec
  //      t *o)
  bool selectObject(QObject *o) override {
    if (taken[0]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerObjectInspectorCall0 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerObjectInspectorCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, o, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  void
  //      qdesigner_internal::QDesignerObjectInspector::getSelection(Select
  //      ion &s) const
  void getSelection(qdesigner_internal::Selection &s) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerObjectInspectorCall1 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerObjectInspectorCall1>(taken[1]);
      cuteCall(this, &s, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void qdesigner_internal::QDesignerObjectInspector::clearSelection()
  void clearSelection() override {
    if (taken[2]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerObjectInspectorCall2 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerObjectInspectorCall2>(taken[2]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void
  //      qdesigner_internal::QDesignerObjectInspector::mainContainerChange
  //      d()
  void mainContainerChanged() override {
    if (taken[3]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerObjectInspectorCall3 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerObjectInspectorCall3>(taken[3]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    qdesigner_internal::QDesignerObjectInspector::mainContainerChanged();
  }

  //  QDesignerFormEditorInterface
  //      *QDesignerObjectInspectorInterface::core() const
  QDesignerFormEditorInterface *core() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerObjectInspectorCall4 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerObjectInspectorCall4>(taken[4]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QDesignerFormEditorInterface *>(cuteGiven);
    }
    return QDesignerObjectInspectorInterface::core();
  }

  //  void QDesignerObjectInspectorInterface::setFormWindow(QDesignerFormWi
  //      ndowInterface *formWindow)
  void setFormWindow(QDesignerFormWindowInterface *formWindow) override {
    if (taken[5]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerObjectInspectorCall5 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerObjectInspectorCall5>(taken[5]);
      cuteCall(this, formWindow, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  int QWidget::devType() const
  int devType() const override {
    if (taken[6]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerObjectInspectorCall6 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerObjectInspectorCall6>(taken[6]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::devType();
  }

  //  void QWidget::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[7]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerObjectInspectorCall7 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerObjectInspectorCall7>(taken[7]);
      cuteCall(this, visible, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::setVisible(visible);
  }

  //  QSize QWidget::sizeHint() const
  QSize sizeHint() const override {
    if (taken[8]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerObjectInspectorCall8 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerObjectInspectorCall8>(taken[8]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::sizeHint();
  }

  //  QSize QWidget::minimumSizeHint() const
  QSize minimumSizeHint() const override {
    if (taken[9]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerObjectInspectorCall9 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerObjectInspectorCall9>(taken[9]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::minimumSizeHint();
  }

  //  int QWidget::heightForWidth(int a0) const
  int heightForWidth(int a0) const override {
    if (taken[10]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerObjectInspectorCall10 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerObjectInspectorCall10>(taken[10]);
      int cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::heightForWidth(a0);
  }

  //  bool QWidget::hasHeightForWidth() const
  bool hasHeightForWidth() const override {
    if (taken[11]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerObjectInspectorCall11 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerObjectInspectorCall11>(taken[11]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::hasHeightForWidth();
  }

  //  QPaintEngine *QWidget::paintEngine() const
  QPaintEngine *paintEngine() const override {
    if (taken[12]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerObjectInspectorCall12 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerObjectInspectorCall12>(taken[12]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintEngine *>(cuteGiven);
    }
    return QWidget::paintEngine();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QWidget::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[13]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerObjectInspectorCall13 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerObjectInspectorCall13>(taken[13]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  void QWidget::mousePressEvent(QMouseEvent *event)
  void mousePressEvent(QMouseEvent *event) override {
    if (taken[14]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerObjectInspectorCall14 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerObjectInspectorCall14>(taken[14]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mousePressEvent(event);
  }

  //  void QWidget::mouseReleaseEvent(QMouseEvent *event)
  void mouseReleaseEvent(QMouseEvent *event) override {
    if (taken[15]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerObjectInspectorCall15 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerObjectInspectorCall15>(taken[15]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseReleaseEvent(event);
  }

  //  void QWidget::mouseDoubleClickEvent(QMouseEvent *event)
  void mouseDoubleClickEvent(QMouseEvent *event) override {
    if (taken[16]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerObjectInspectorCall16 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerObjectInspectorCall16>(taken[16]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseDoubleClickEvent(event);
  }

  //  void QWidget::mouseMoveEvent(QMouseEvent *event)
  void mouseMoveEvent(QMouseEvent *event) override {
    if (taken[17]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerObjectInspectorCall17 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerObjectInspectorCall17>(taken[17]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseMoveEvent(event);
  }

#if QT_CONFIG(wheelevent)
  //  void QWidget::wheelEvent(QWheelEvent *event)
  void wheelEvent(QWheelEvent *event) override {
    if (taken[18]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerObjectInspectorCall18 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerObjectInspectorCall18>(taken[18]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::wheelEvent(event);
  }
#endif  // QT_CONFIG(wheelevent)

  //  void QWidget::keyPressEvent(QKeyEvent *event)
  void keyPressEvent(QKeyEvent *event) override {
    if (taken[19]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerObjectInspectorCall19 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerObjectInspectorCall19>(taken[19]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::keyPressEvent(event);
  }

  //  void QWidget::keyReleaseEvent(QKeyEvent *event)
  void keyReleaseEvent(QKeyEvent *event) override {
    if (taken[20]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerObjectInspectorCall20 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerObjectInspectorCall20>(taken[20]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::keyReleaseEvent(event);
  }

  //  void QWidget::focusInEvent(QFocusEvent *event)
  void focusInEvent(QFocusEvent *event) override {
    if (taken[21]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerObjectInspectorCall21 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerObjectInspectorCall21>(taken[21]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusInEvent(event);
  }

  //  void QWidget::focusOutEvent(QFocusEvent *event)
  void focusOutEvent(QFocusEvent *event) override {
    if (taken[22]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerObjectInspectorCall22 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerObjectInspectorCall22>(taken[22]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusOutEvent(event);
  }

  //  void QWidget::enterEvent(QEnterEvent *event)
  void enterEvent(QEnterEvent *event) override {
    if (taken[23]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerObjectInspectorCall23 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerObjectInspectorCall23>(taken[23]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::enterEvent(event);
  }

  //  void QWidget::leaveEvent(QEvent *event)
  void leaveEvent(QEvent *event) override {
    if (taken[24]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerObjectInspectorCall24 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerObjectInspectorCall24>(taken[24]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::leaveEvent(event);
  }

  //  void QWidget::paintEvent(QPaintEvent *event)
  void paintEvent(QPaintEvent *event) override {
    if (taken[25]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerObjectInspectorCall25 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerObjectInspectorCall25>(taken[25]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::paintEvent(event);
  }

  //  void QWidget::moveEvent(QMoveEvent *event)
  void moveEvent(QMoveEvent *event) override {
    if (taken[26]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerObjectInspectorCall26 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerObjectInspectorCall26>(taken[26]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::moveEvent(event);
  }

  //  void QWidget::resizeEvent(QResizeEvent *event)
  void resizeEvent(QResizeEvent *event) override {
    if (taken[27]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerObjectInspectorCall27 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerObjectInspectorCall27>(taken[27]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::resizeEvent(event);
  }

  //  void QWidget::closeEvent(QCloseEvent *event)
  void closeEvent(QCloseEvent *event) override {
    if (taken[28]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerObjectInspectorCall28 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerObjectInspectorCall28>(taken[28]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::closeEvent(event);
  }

#if !defined(QT_NO_CONTEXTMENU)
  //  void QWidget::contextMenuEvent(QContextMenuEvent *event)
  void contextMenuEvent(QContextMenuEvent *event) override {
    if (taken[29]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerObjectInspectorCall29 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerObjectInspectorCall29>(taken[29]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::contextMenuEvent(event);
  }
#endif  // !defined(QT_NO_CONTEXTMENU)

#if QT_CONFIG(tabletevent)
  //  void QWidget::tabletEvent(QTabletEvent *event)
  void tabletEvent(QTabletEvent *event) override {
    if (taken[30]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerObjectInspectorCall30 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerObjectInspectorCall30>(taken[30]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::tabletEvent(event);
  }
#endif  // QT_CONFIG(tabletevent)

#if !defined(QT_NO_ACTION)
  //  void QWidget::actionEvent(QActionEvent *event)
  void actionEvent(QActionEvent *event) override {
    if (taken[31]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerObjectInspectorCall31 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerObjectInspectorCall31>(taken[31]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::actionEvent(event);
  }
#endif  // !defined(QT_NO_ACTION)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragEnterEvent(QDragEnterEvent *event)
  void dragEnterEvent(QDragEnterEvent *event) override {
    if (taken[32]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerObjectInspectorCall32 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerObjectInspectorCall32>(taken[32]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragEnterEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragMoveEvent(QDragMoveEvent *event)
  void dragMoveEvent(QDragMoveEvent *event) override {
    if (taken[33]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerObjectInspectorCall33 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerObjectInspectorCall33>(taken[33]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragMoveEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragLeaveEvent(QDragLeaveEvent *event)
  void dragLeaveEvent(QDragLeaveEvent *event) override {
    if (taken[34]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerObjectInspectorCall34 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerObjectInspectorCall34>(taken[34]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragLeaveEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dropEvent(QDropEvent *event)
  void dropEvent(QDropEvent *event) override {
    if (taken[35]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerObjectInspectorCall35 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerObjectInspectorCall35>(taken[35]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dropEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

  //  void QWidget::showEvent(QShowEvent *event)
  void showEvent(QShowEvent *event) override {
    if (taken[36]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerObjectInspectorCall36 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerObjectInspectorCall36>(taken[36]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::showEvent(event);
  }

  //  void QWidget::hideEvent(QHideEvent *event)
  void hideEvent(QHideEvent *event) override {
    if (taken[37]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerObjectInspectorCall37 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerObjectInspectorCall37>(taken[37]);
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
      Cuteqdesigner_internal_QDesignerObjectInspectorCall38 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerObjectInspectorCall38>(taken[38]);
      bool cuteGiven = cuteCall(this, &eventType, message, result, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::nativeEvent(eventType, message, result);
  }

  //  void QWidget::changeEvent(QEvent *a0)
  void changeEvent(QEvent *a0) override {
    if (taken[39]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerObjectInspectorCall39 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerObjectInspectorCall39>(taken[39]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::changeEvent(a0);
  }

  //  int QWidget::metric(PaintDeviceMetric a0) const
  int metric(QPaintDevice::PaintDeviceMetric a0) const override {
    if (taken[40]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerObjectInspectorCall40 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerObjectInspectorCall40>(taken[40]);
      int cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::metric(a0);
  }

  //  void QWidget::initPainter(QPainter *painter) const
  void initPainter(QPainter *painter) const override {
    if (taken[41]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerObjectInspectorCall41 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerObjectInspectorCall41>(taken[41]);
      cuteCall(this, painter, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::initPainter(painter);
  }

  //  QPaintDevice *QWidget::redirected(QPoint *offset) const
  QPaintDevice *redirected(QPoint *offset) const override {
    if (taken[42]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerObjectInspectorCall42 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerObjectInspectorCall42>(taken[42]);
      void * cuteGiven = cuteCall(this, offset, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintDevice *>(cuteGiven);
    }
    return QWidget::redirected(offset);
  }

  //  QPainter *QWidget::sharedPainter() const
  QPainter *sharedPainter() const override {
    if (taken[43]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerObjectInspectorCall43 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerObjectInspectorCall43>(taken[43]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPainter *>(cuteGiven);
    }
    return QWidget::sharedPainter();
  }

  //  void QWidget::inputMethodEvent(QInputMethodEvent *a0)
  void inputMethodEvent(QInputMethodEvent *a0) override {
    if (taken[44]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerObjectInspectorCall44 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerObjectInspectorCall44>(taken[44]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::inputMethodEvent(a0);
  }

  //  QVariant QWidget::inputMethodQuery(Qt::InputMethodQuery a0) const
  QVariant inputMethodQuery(Qt::InputMethodQuery a0) const override {
    if (taken[45]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerObjectInspectorCall45 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerObjectInspectorCall45>(taken[45]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::inputMethodQuery(a0);
  }

  //  bool QWidget::focusNextPrevChild(bool next)
  bool focusNextPrevChild(bool next) override {
    if (taken[46]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerObjectInspectorCall46 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerObjectInspectorCall46>(taken[46]);
      bool cuteGiven = cuteCall(this, next, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::focusNextPrevChild(next);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[47]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerObjectInspectorCall47 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerObjectInspectorCall47>(taken[47]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[48]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerObjectInspectorCall48 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerObjectInspectorCall48>(taken[48]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[49]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerObjectInspectorCall49 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerObjectInspectorCall49>(taken[49]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[50]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerObjectInspectorCall50 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerObjectInspectorCall50>(taken[50]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[51]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerObjectInspectorCall51 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerObjectInspectorCall51>(taken[51]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[52]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerObjectInspectorCall52 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerObjectInspectorCall52>(taken[52]);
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
    return cuteClassMeta ? cuteClassMeta : qdesigner_internal::QDesignerObjectInspector::metaObject();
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
    return qdesigner_internal::QDesignerObjectInspector::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject
//      *qdesigner_internal::QDesignerObjectInspector::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK18qdesigner_internal24QDesignerObjectInspector10metaObjectEv(
    const qdesigner_internal::QDesignerObjectInspector *self) {
  return self->metaObject();
}

//  void *qdesigner_internal::QDesignerObjectInspector::qt_metacast(const
//      char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN18qdesigner_internal24QDesignerObjectInspector11qt_metacastEPKc(
    qdesigner_internal::QDesignerObjectInspector *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int qdesigner_internal::QDesignerObjectInspector::qt_metacall(QMetaObject
//      ::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN18qdesigner_internal24QDesignerObjectInspector11qt_metacallEN11QMetaObject4CallEiPPv(
    qdesigner_internal::QDesignerObjectInspector *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString qdesigner_internal::QDesignerObjectInspector::tr(const char *s,
//      const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18qdesigner_internal24QDesignerObjectInspector2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(
      qdesigner_internal::QDesignerObjectInspector::tr(
          s,
          c,
          n));
}

//  bool qdesigner_internal::QDesignerObjectInspector::selectObject(QObject
//      *o)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18qdesigner_internal24QDesignerObjectInspector12selectObjectEP7QObject(
    qdesigner_internal::QDesignerObjectInspector *self,
    QObject *o) {
  return self->selectObject(o);
}

//  void qdesigner_internal::QDesignerObjectInspector::getSelection(Selection
//      &s) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK18qdesigner_internal24QDesignerObjectInspector12getSelectionERNS_9SelectionE(
    const qdesigner_internal::QDesignerObjectInspector *self,
    qdesigner_internal::Selection *s) {
  self->getSelection(*s);
}

//  void qdesigner_internal::QDesignerObjectInspector::clearSelection()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal24QDesignerObjectInspector14clearSelectionEv(
    qdesigner_internal::QDesignerObjectInspector *self) {
  self->clearSelection();
}

//  void qdesigner_internal::QDesignerObjectInspector::mainContainerChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal24QDesignerObjectInspector20mainContainerChangedEv(
    qdesigner_internal::QDesignerObjectInspector *self) {
  self->mainContainerChanged();
}

//  a Python function taken by a
//      Cuteqdesigner_internal_QDesignerObjectInspector, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_qdesigner_internal_QDesignerObjectInspector(
    qdesigner_internal::QDesignerObjectInspector *self,
    const char *key,
    void *call) {
  return static_cast<Cuteqdesigner_internal_QDesignerObjectInspector *>(self)->take(key, call);
}

//  the method list moc wrote for
//      qdesigner_internal::QDesignerObjectInspector, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_qdesigner_internal_QDesignerObjectInspector() {
  return &qdesigner_internal::QDesignerObjectInspector::staticMetaObject;
}

//  void qdesigner_internal::QDesignerObjectInspector::mainContainerChanged()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal24QDesignerObjectInspector20mainContainerChangedEv(
    qdesigner_internal::QDesignerObjectInspector *self) {
  self->qdesigner_internal::QDesignerObjectInspector::mainContainerChanged();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  qdesigner_internal::QDesignerObjectInspector::QDesignerObjectInspector(QW
//      idget *parent, Qt::WindowFlags flags)
extern "C" Q_DECL_EXPORT
qdesigner_internal::QDesignerObjectInspector *ritual_ZN18qdesigner_internal24QDesignerObjectInspectorC1EP7QWidget6QFlagsIN2Qt10WindowTypeEE(
    QWidget *parent,
    int flags) {
  return new Cuteqdesigner_internal_QDesignerObjectInspector(
      parent,
      QFlags<Qt::WindowType>::fromInt(flags));
}
