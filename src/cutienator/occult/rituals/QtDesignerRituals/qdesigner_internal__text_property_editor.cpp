//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/textpropertyeditor_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/textpropertyeditor_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qsize.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on qdesigner_internal::TextPropertyEditor may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct Ownqdesigner_internal_TextPropertyEditor : qdesigner_internal::TextPropertyEditor {
  using qdesigner_internal::TextPropertyEditor::resizeEvent;
};

//  A qdesigner_internal::TextPropertyEditor that Python can take functions over in. Every qdesigner_internal::TextPropertyEditor
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QSize * (*Cuteqdesigner_internal_TextPropertyEditorCall0)(const void *, int *);
typedef const QSize * (*Cuteqdesigner_internal_TextPropertyEditorCall1)(const void *, int *);
typedef void (*Cuteqdesigner_internal_TextPropertyEditorCall2)(const void *, QResizeEvent *, int *);
typedef int (*Cuteqdesigner_internal_TextPropertyEditorCall3)(const void *, int *);
typedef void (*Cuteqdesigner_internal_TextPropertyEditorCall4)(const void *, bool, int *);
typedef int (*Cuteqdesigner_internal_TextPropertyEditorCall5)(const void *, int, int *);
typedef bool (*Cuteqdesigner_internal_TextPropertyEditorCall6)(const void *, int *);
typedef void * (*Cuteqdesigner_internal_TextPropertyEditorCall7)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*Cuteqdesigner_internal_TextPropertyEditorCall8)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_TextPropertyEditorCall9)(const void *, QMouseEvent *, int *);
typedef void (*Cuteqdesigner_internal_TextPropertyEditorCall10)(const void *, QMouseEvent *, int *);
typedef void (*Cuteqdesigner_internal_TextPropertyEditorCall11)(const void *, QMouseEvent *, int *);
typedef void (*Cuteqdesigner_internal_TextPropertyEditorCall12)(const void *, QMouseEvent *, int *);
#if QT_CONFIG(wheelevent)
typedef void (*Cuteqdesigner_internal_TextPropertyEditorCall13)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(wheelevent)
typedef void (*Cuteqdesigner_internal_TextPropertyEditorCall14)(const void *, QKeyEvent *, int *);
typedef void (*Cuteqdesigner_internal_TextPropertyEditorCall15)(const void *, QKeyEvent *, int *);
typedef void (*Cuteqdesigner_internal_TextPropertyEditorCall16)(const void *, QFocusEvent *, int *);
typedef void (*Cuteqdesigner_internal_TextPropertyEditorCall17)(const void *, QFocusEvent *, int *);
typedef void (*Cuteqdesigner_internal_TextPropertyEditorCall18)(const void *, QEnterEvent *, int *);
typedef void (*Cuteqdesigner_internal_TextPropertyEditorCall19)(const void *, QEvent *, int *);
typedef void (*Cuteqdesigner_internal_TextPropertyEditorCall20)(const void *, QPaintEvent *, int *);
typedef void (*Cuteqdesigner_internal_TextPropertyEditorCall21)(const void *, QMoveEvent *, int *);
typedef void (*Cuteqdesigner_internal_TextPropertyEditorCall22)(const void *, QCloseEvent *, int *);
#if !defined(QT_NO_CONTEXTMENU)
typedef void (*Cuteqdesigner_internal_TextPropertyEditorCall23)(const void *, QContextMenuEvent *, int *);
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(tabletevent)
typedef void (*Cuteqdesigner_internal_TextPropertyEditorCall24)(const void *, QTabletEvent *, int *);
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
typedef void (*Cuteqdesigner_internal_TextPropertyEditorCall25)(const void *, QActionEvent *, int *);
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
typedef void (*Cuteqdesigner_internal_TextPropertyEditorCall26)(const void *, QDragEnterEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*Cuteqdesigner_internal_TextPropertyEditorCall27)(const void *, QDragMoveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*Cuteqdesigner_internal_TextPropertyEditorCall28)(const void *, QDragLeaveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*Cuteqdesigner_internal_TextPropertyEditorCall29)(const void *, QDropEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
typedef void (*Cuteqdesigner_internal_TextPropertyEditorCall30)(const void *, QShowEvent *, int *);
typedef void (*Cuteqdesigner_internal_TextPropertyEditorCall31)(const void *, QHideEvent *, int *);
typedef bool (*Cuteqdesigner_internal_TextPropertyEditorCall32)(const void *, const QByteArray *, void *, qintptr *, int *);
typedef void (*Cuteqdesigner_internal_TextPropertyEditorCall33)(const void *, QEvent *, int *);
typedef int (*Cuteqdesigner_internal_TextPropertyEditorCall34)(const void *, int, int *);
typedef void (*Cuteqdesigner_internal_TextPropertyEditorCall35)(const void *, QPainter *, int *);
typedef void * (*Cuteqdesigner_internal_TextPropertyEditorCall36)(const void *, QPoint *, int *);
typedef void * (*Cuteqdesigner_internal_TextPropertyEditorCall37)(const void *, int *);
typedef void (*Cuteqdesigner_internal_TextPropertyEditorCall38)(const void *, QInputMethodEvent *, int *);
typedef const QVariant * (*Cuteqdesigner_internal_TextPropertyEditorCall39)(const void *, int, int *);
typedef bool (*Cuteqdesigner_internal_TextPropertyEditorCall40)(const void *, bool, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*Cuteqdesigner_internal_TextPropertyEditorCall41)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_TextPropertyEditorCall42)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_TextPropertyEditorCall43)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_TextPropertyEditorCall44)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_TextPropertyEditorCall45)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_TextPropertyEditorCall46)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class Cuteqdesigner_internal_TextPropertyEditor : public qdesigner_internal::TextPropertyEditor {
public:
  using qdesigner_internal::TextPropertyEditor::TextPropertyEditor;
  void *taken[47] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK7QWidget8sizeHintEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget15minimumSizeHintEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget11resizeEventEP12QResizeEvent")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice7devTypeEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10setVisibleEb")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget14heightForWidthEi")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget17hasHeightForWidthEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11paintEngineEv")) {
      taken[7] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QWidget15mousePressEventEP11QMouseEvent")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget17mouseReleaseEventEP11QMouseEvent")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget21mouseDoubleClickEventEP11QMouseEvent")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget14mouseMoveEventEP11QMouseEvent")) {
      taken[12] = call;
      return true;
    }
#if QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWidget10wheelEventEP11QWheelEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWidget13keyPressEventEP9QKeyEvent")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget15keyReleaseEventEP9QKeyEvent")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget12focusInEventEP11QFocusEvent")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget13focusOutEventEP11QFocusEvent")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10enterEventEP11QEnterEvent")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10leaveEventEP6QEvent")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10paintEventEP11QPaintEvent")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget9moveEventEP10QMoveEvent")) {
      taken[21] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10closeEventEP11QCloseEvent")) {
      taken[22] = call;
      return true;
    }
#if !defined(QT_NO_CONTEXTMENU)
    if (!std::strcmp(key, "_ZN7QWidget16contextMenuEventEP17QContextMenuEvent")) {
      taken[23] = call;
      return true;
    }
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(tabletevent)
    if (!std::strcmp(key, "_ZN7QWidget11tabletEventEP12QTabletEvent")) {
      taken[24] = call;
      return true;
    }
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
    if (!std::strcmp(key, "_ZN7QWidget11actionEventEP12QActionEvent")) {
      taken[25] = call;
      return true;
    }
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget14dragEnterEventEP15QDragEnterEvent")) {
      taken[26] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget13dragMoveEventEP14QDragMoveEvent")) {
      taken[27] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget14dragLeaveEventEP15QDragLeaveEvent")) {
      taken[28] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget9dropEventEP10QDropEvent")) {
      taken[29] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget9showEventEP10QShowEvent")) {
      taken[30] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget9hideEventEP10QHideEvent")) {
      taken[31] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget11nativeEventERK10QByteArrayPvPx")) {
      taken[32] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget11changeEventEP6QEvent")) {
      taken[33] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice6metricENS_17PaintDeviceMetricE")) {
      taken[34] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11initPainterEP8QPainter")) {
      taken[35] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice10redirectedEP6QPoint")) {
      taken[36] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice13sharedPainterEv")) {
      taken[37] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget16inputMethodEventEP17QInputMethodEvent")) {
      taken[38] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget16inputMethodQueryEN2Qt16InputMethodQueryE")) {
      taken[39] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget18focusNextPrevChildEb")) {
      taken[40] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[41] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[42] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[43] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[44] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[45] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[46] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  QSize qdesigner_internal::TextPropertyEditor::sizeHint() const
  QSize sizeHint() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_TextPropertyEditorCall0 cuteCall = reinterpret_cast<Cuteqdesigner_internal_TextPropertyEditorCall0>(taken[0]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return qdesigner_internal::TextPropertyEditor::sizeHint();
  }

  //  QSize qdesigner_internal::TextPropertyEditor::minimumSizeHint() const
  QSize minimumSizeHint() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_TextPropertyEditorCall1 cuteCall = reinterpret_cast<Cuteqdesigner_internal_TextPropertyEditorCall1>(taken[1]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return qdesigner_internal::TextPropertyEditor::minimumSizeHint();
  }

  //  void qdesigner_internal::TextPropertyEditor::resizeEvent(QResizeEvent
  //      *event)
  void resizeEvent(QResizeEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_TextPropertyEditorCall2 cuteCall = reinterpret_cast<Cuteqdesigner_internal_TextPropertyEditorCall2>(taken[2]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    qdesigner_internal::TextPropertyEditor::resizeEvent(event);
  }

  //  int QWidget::devType() const
  int devType() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_TextPropertyEditorCall3 cuteCall = reinterpret_cast<Cuteqdesigner_internal_TextPropertyEditorCall3>(taken[3]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::devType();
  }

  //  void QWidget::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[4]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_TextPropertyEditorCall4 cuteCall = reinterpret_cast<Cuteqdesigner_internal_TextPropertyEditorCall4>(taken[4]);
      cuteCall(this, visible, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::setVisible(visible);
  }

  //  int QWidget::heightForWidth(int a0) const
  int heightForWidth(int a0) const override {
    if (taken[5]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_TextPropertyEditorCall5 cuteCall = reinterpret_cast<Cuteqdesigner_internal_TextPropertyEditorCall5>(taken[5]);
      int cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::heightForWidth(a0);
  }

  //  bool QWidget::hasHeightForWidth() const
  bool hasHeightForWidth() const override {
    if (taken[6]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_TextPropertyEditorCall6 cuteCall = reinterpret_cast<Cuteqdesigner_internal_TextPropertyEditorCall6>(taken[6]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::hasHeightForWidth();
  }

  //  QPaintEngine *QWidget::paintEngine() const
  QPaintEngine *paintEngine() const override {
    if (taken[7]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_TextPropertyEditorCall7 cuteCall = reinterpret_cast<Cuteqdesigner_internal_TextPropertyEditorCall7>(taken[7]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintEngine *>(cuteGiven);
    }
    return QWidget::paintEngine();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QWidget::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[8]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_TextPropertyEditorCall8 cuteCall = reinterpret_cast<Cuteqdesigner_internal_TextPropertyEditorCall8>(taken[8]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  void QWidget::mousePressEvent(QMouseEvent *event)
  void mousePressEvent(QMouseEvent *event) override {
    if (taken[9]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_TextPropertyEditorCall9 cuteCall = reinterpret_cast<Cuteqdesigner_internal_TextPropertyEditorCall9>(taken[9]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mousePressEvent(event);
  }

  //  void QWidget::mouseReleaseEvent(QMouseEvent *event)
  void mouseReleaseEvent(QMouseEvent *event) override {
    if (taken[10]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_TextPropertyEditorCall10 cuteCall = reinterpret_cast<Cuteqdesigner_internal_TextPropertyEditorCall10>(taken[10]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseReleaseEvent(event);
  }

  //  void QWidget::mouseDoubleClickEvent(QMouseEvent *event)
  void mouseDoubleClickEvent(QMouseEvent *event) override {
    if (taken[11]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_TextPropertyEditorCall11 cuteCall = reinterpret_cast<Cuteqdesigner_internal_TextPropertyEditorCall11>(taken[11]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseDoubleClickEvent(event);
  }

  //  void QWidget::mouseMoveEvent(QMouseEvent *event)
  void mouseMoveEvent(QMouseEvent *event) override {
    if (taken[12]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_TextPropertyEditorCall12 cuteCall = reinterpret_cast<Cuteqdesigner_internal_TextPropertyEditorCall12>(taken[12]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseMoveEvent(event);
  }

#if QT_CONFIG(wheelevent)
  //  void QWidget::wheelEvent(QWheelEvent *event)
  void wheelEvent(QWheelEvent *event) override {
    if (taken[13]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_TextPropertyEditorCall13 cuteCall = reinterpret_cast<Cuteqdesigner_internal_TextPropertyEditorCall13>(taken[13]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::wheelEvent(event);
  }
#endif  // QT_CONFIG(wheelevent)

  //  void QWidget::keyPressEvent(QKeyEvent *event)
  void keyPressEvent(QKeyEvent *event) override {
    if (taken[14]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_TextPropertyEditorCall14 cuteCall = reinterpret_cast<Cuteqdesigner_internal_TextPropertyEditorCall14>(taken[14]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::keyPressEvent(event);
  }

  //  void QWidget::keyReleaseEvent(QKeyEvent *event)
  void keyReleaseEvent(QKeyEvent *event) override {
    if (taken[15]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_TextPropertyEditorCall15 cuteCall = reinterpret_cast<Cuteqdesigner_internal_TextPropertyEditorCall15>(taken[15]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::keyReleaseEvent(event);
  }

  //  void QWidget::focusInEvent(QFocusEvent *event)
  void focusInEvent(QFocusEvent *event) override {
    if (taken[16]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_TextPropertyEditorCall16 cuteCall = reinterpret_cast<Cuteqdesigner_internal_TextPropertyEditorCall16>(taken[16]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusInEvent(event);
  }

  //  void QWidget::focusOutEvent(QFocusEvent *event)
  void focusOutEvent(QFocusEvent *event) override {
    if (taken[17]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_TextPropertyEditorCall17 cuteCall = reinterpret_cast<Cuteqdesigner_internal_TextPropertyEditorCall17>(taken[17]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusOutEvent(event);
  }

  //  void QWidget::enterEvent(QEnterEvent *event)
  void enterEvent(QEnterEvent *event) override {
    if (taken[18]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_TextPropertyEditorCall18 cuteCall = reinterpret_cast<Cuteqdesigner_internal_TextPropertyEditorCall18>(taken[18]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::enterEvent(event);
  }

  //  void QWidget::leaveEvent(QEvent *event)
  void leaveEvent(QEvent *event) override {
    if (taken[19]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_TextPropertyEditorCall19 cuteCall = reinterpret_cast<Cuteqdesigner_internal_TextPropertyEditorCall19>(taken[19]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::leaveEvent(event);
  }

  //  void QWidget::paintEvent(QPaintEvent *event)
  void paintEvent(QPaintEvent *event) override {
    if (taken[20]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_TextPropertyEditorCall20 cuteCall = reinterpret_cast<Cuteqdesigner_internal_TextPropertyEditorCall20>(taken[20]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::paintEvent(event);
  }

  //  void QWidget::moveEvent(QMoveEvent *event)
  void moveEvent(QMoveEvent *event) override {
    if (taken[21]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_TextPropertyEditorCall21 cuteCall = reinterpret_cast<Cuteqdesigner_internal_TextPropertyEditorCall21>(taken[21]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::moveEvent(event);
  }

  //  void QWidget::closeEvent(QCloseEvent *event)
  void closeEvent(QCloseEvent *event) override {
    if (taken[22]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_TextPropertyEditorCall22 cuteCall = reinterpret_cast<Cuteqdesigner_internal_TextPropertyEditorCall22>(taken[22]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::closeEvent(event);
  }

#if !defined(QT_NO_CONTEXTMENU)
  //  void QWidget::contextMenuEvent(QContextMenuEvent *event)
  void contextMenuEvent(QContextMenuEvent *event) override {
    if (taken[23]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_TextPropertyEditorCall23 cuteCall = reinterpret_cast<Cuteqdesigner_internal_TextPropertyEditorCall23>(taken[23]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::contextMenuEvent(event);
  }
#endif  // !defined(QT_NO_CONTEXTMENU)

#if QT_CONFIG(tabletevent)
  //  void QWidget::tabletEvent(QTabletEvent *event)
  void tabletEvent(QTabletEvent *event) override {
    if (taken[24]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_TextPropertyEditorCall24 cuteCall = reinterpret_cast<Cuteqdesigner_internal_TextPropertyEditorCall24>(taken[24]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::tabletEvent(event);
  }
#endif  // QT_CONFIG(tabletevent)

#if !defined(QT_NO_ACTION)
  //  void QWidget::actionEvent(QActionEvent *event)
  void actionEvent(QActionEvent *event) override {
    if (taken[25]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_TextPropertyEditorCall25 cuteCall = reinterpret_cast<Cuteqdesigner_internal_TextPropertyEditorCall25>(taken[25]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::actionEvent(event);
  }
#endif  // !defined(QT_NO_ACTION)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragEnterEvent(QDragEnterEvent *event)
  void dragEnterEvent(QDragEnterEvent *event) override {
    if (taken[26]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_TextPropertyEditorCall26 cuteCall = reinterpret_cast<Cuteqdesigner_internal_TextPropertyEditorCall26>(taken[26]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragEnterEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragMoveEvent(QDragMoveEvent *event)
  void dragMoveEvent(QDragMoveEvent *event) override {
    if (taken[27]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_TextPropertyEditorCall27 cuteCall = reinterpret_cast<Cuteqdesigner_internal_TextPropertyEditorCall27>(taken[27]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragMoveEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragLeaveEvent(QDragLeaveEvent *event)
  void dragLeaveEvent(QDragLeaveEvent *event) override {
    if (taken[28]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_TextPropertyEditorCall28 cuteCall = reinterpret_cast<Cuteqdesigner_internal_TextPropertyEditorCall28>(taken[28]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragLeaveEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dropEvent(QDropEvent *event)
  void dropEvent(QDropEvent *event) override {
    if (taken[29]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_TextPropertyEditorCall29 cuteCall = reinterpret_cast<Cuteqdesigner_internal_TextPropertyEditorCall29>(taken[29]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dropEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

  //  void QWidget::showEvent(QShowEvent *event)
  void showEvent(QShowEvent *event) override {
    if (taken[30]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_TextPropertyEditorCall30 cuteCall = reinterpret_cast<Cuteqdesigner_internal_TextPropertyEditorCall30>(taken[30]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::showEvent(event);
  }

  //  void QWidget::hideEvent(QHideEvent *event)
  void hideEvent(QHideEvent *event) override {
    if (taken[31]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_TextPropertyEditorCall31 cuteCall = reinterpret_cast<Cuteqdesigner_internal_TextPropertyEditorCall31>(taken[31]);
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
    if (taken[32]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_TextPropertyEditorCall32 cuteCall = reinterpret_cast<Cuteqdesigner_internal_TextPropertyEditorCall32>(taken[32]);
      bool cuteGiven = cuteCall(this, &eventType, message, result, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::nativeEvent(eventType, message, result);
  }

  //  void QWidget::changeEvent(QEvent *a0)
  void changeEvent(QEvent *a0) override {
    if (taken[33]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_TextPropertyEditorCall33 cuteCall = reinterpret_cast<Cuteqdesigner_internal_TextPropertyEditorCall33>(taken[33]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::changeEvent(a0);
  }

  //  int QWidget::metric(PaintDeviceMetric a0) const
  int metric(QPaintDevice::PaintDeviceMetric a0) const override {
    if (taken[34]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_TextPropertyEditorCall34 cuteCall = reinterpret_cast<Cuteqdesigner_internal_TextPropertyEditorCall34>(taken[34]);
      int cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::metric(a0);
  }

  //  void QWidget::initPainter(QPainter *painter) const
  void initPainter(QPainter *painter) const override {
    if (taken[35]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_TextPropertyEditorCall35 cuteCall = reinterpret_cast<Cuteqdesigner_internal_TextPropertyEditorCall35>(taken[35]);
      cuteCall(this, painter, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::initPainter(painter);
  }

  //  QPaintDevice *QWidget::redirected(QPoint *offset) const
  QPaintDevice *redirected(QPoint *offset) const override {
    if (taken[36]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_TextPropertyEditorCall36 cuteCall = reinterpret_cast<Cuteqdesigner_internal_TextPropertyEditorCall36>(taken[36]);
      void * cuteGiven = cuteCall(this, offset, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintDevice *>(cuteGiven);
    }
    return QWidget::redirected(offset);
  }

  //  QPainter *QWidget::sharedPainter() const
  QPainter *sharedPainter() const override {
    if (taken[37]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_TextPropertyEditorCall37 cuteCall = reinterpret_cast<Cuteqdesigner_internal_TextPropertyEditorCall37>(taken[37]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPainter *>(cuteGiven);
    }
    return QWidget::sharedPainter();
  }

  //  void QWidget::inputMethodEvent(QInputMethodEvent *a0)
  void inputMethodEvent(QInputMethodEvent *a0) override {
    if (taken[38]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_TextPropertyEditorCall38 cuteCall = reinterpret_cast<Cuteqdesigner_internal_TextPropertyEditorCall38>(taken[38]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::inputMethodEvent(a0);
  }

  //  QVariant QWidget::inputMethodQuery(Qt::InputMethodQuery a0) const
  QVariant inputMethodQuery(Qt::InputMethodQuery a0) const override {
    if (taken[39]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_TextPropertyEditorCall39 cuteCall = reinterpret_cast<Cuteqdesigner_internal_TextPropertyEditorCall39>(taken[39]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::inputMethodQuery(a0);
  }

  //  bool QWidget::focusNextPrevChild(bool next)
  bool focusNextPrevChild(bool next) override {
    if (taken[40]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_TextPropertyEditorCall40 cuteCall = reinterpret_cast<Cuteqdesigner_internal_TextPropertyEditorCall40>(taken[40]);
      bool cuteGiven = cuteCall(this, next, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::focusNextPrevChild(next);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[41]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_TextPropertyEditorCall41 cuteCall = reinterpret_cast<Cuteqdesigner_internal_TextPropertyEditorCall41>(taken[41]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[42]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_TextPropertyEditorCall42 cuteCall = reinterpret_cast<Cuteqdesigner_internal_TextPropertyEditorCall42>(taken[42]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[43]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_TextPropertyEditorCall43 cuteCall = reinterpret_cast<Cuteqdesigner_internal_TextPropertyEditorCall43>(taken[43]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[44]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_TextPropertyEditorCall44 cuteCall = reinterpret_cast<Cuteqdesigner_internal_TextPropertyEditorCall44>(taken[44]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[45]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_TextPropertyEditorCall45 cuteCall = reinterpret_cast<Cuteqdesigner_internal_TextPropertyEditorCall45>(taken[45]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[46]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_TextPropertyEditorCall46 cuteCall = reinterpret_cast<Cuteqdesigner_internal_TextPropertyEditorCall46>(taken[46]);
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
    return cuteClassMeta ? cuteClassMeta : qdesigner_internal::TextPropertyEditor::metaObject();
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
    return qdesigner_internal::TextPropertyEditor::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *qdesigner_internal::TextPropertyEditor::metaObject()
//      const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK18qdesigner_internal18TextPropertyEditor10metaObjectEv(
    const qdesigner_internal::TextPropertyEditor *self) {
  return self->metaObject();
}

//  void *qdesigner_internal::TextPropertyEditor::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN18qdesigner_internal18TextPropertyEditor11qt_metacastEPKc(
    qdesigner_internal::TextPropertyEditor *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int qdesigner_internal::TextPropertyEditor::qt_metacall(QMetaObject::Call
//      a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN18qdesigner_internal18TextPropertyEditor11qt_metacallEN11QMetaObject4CallEiPPv(
    qdesigner_internal::TextPropertyEditor *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString qdesigner_internal::TextPropertyEditor::tr(const char *s, const
//      char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18qdesigner_internal18TextPropertyEditor2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(qdesigner_internal::TextPropertyEditor::tr(s, c, n));
}

//  qdesigner_internal::TextPropertyEditor::TextPropertyEditor(QWidget
//      *parent, EmbeddingMode embeddingMode, TextPropertyValidationMode
//      validationMode)
extern "C" Q_DECL_EXPORT
qdesigner_internal::TextPropertyEditor *ritual_ZN18qdesigner_internal18TextPropertyEditorC1EP7QWidgetNS0_13EmbeddingModeENS_26TextPropertyValidationModeE(
    QWidget *parent,
    qdesigner_internal::TextPropertyEditor::EmbeddingMode embeddingMode,
    qdesigner_internal::TextPropertyValidationMode validationMode) {
  return new Cuteqdesigner_internal_TextPropertyEditor(
      parent,
      embeddingMode,
      validationMode);
}

//  qdesigner_internal::TextPropertyEditor::~TextPropertyEditor()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal18TextPropertyEditorD1Ev(
    qdesigner_internal::TextPropertyEditor *self) {
  delete self;
}

//  TextPropertyValidationMode
//      qdesigner_internal::TextPropertyEditor::textPropertyValidationMode()
//      const
extern "C" Q_DECL_EXPORT
qdesigner_internal::TextPropertyValidationMode ritual_ZNK18qdesigner_internal18TextPropertyEditor26textPropertyValidationModeEv(
    const qdesigner_internal::TextPropertyEditor *self) {
  return self->textPropertyValidationMode();
}

//  void qdesigner_internal::TextPropertyEditor::setTextPropertyValidationMod
//      e(TextPropertyValidationMode vm)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal18TextPropertyEditor29setTextPropertyValidationModeENS_26TextPropertyValidationModeE(
    qdesigner_internal::TextPropertyEditor *self,
    qdesigner_internal::TextPropertyValidationMode vm) {
  self->setTextPropertyValidationMode(vm);
}

//  UpdateMode qdesigner_internal::TextPropertyEditor::updateMode() const
extern "C" Q_DECL_EXPORT
qdesigner_internal::TextPropertyEditor::UpdateMode ritual_ZNK18qdesigner_internal18TextPropertyEditor10updateModeEv(
    const qdesigner_internal::TextPropertyEditor *self) {
  return self->updateMode();
}

//  void qdesigner_internal::TextPropertyEditor::setUpdateMode(UpdateMode um)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal18TextPropertyEditor13setUpdateModeENS0_10UpdateModeE(
    qdesigner_internal::TextPropertyEditor *self,
    qdesigner_internal::TextPropertyEditor::UpdateMode um) {
  self->setUpdateMode(um);
}

//  QString qdesigner_internal::TextPropertyEditor::text() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18qdesigner_internal18TextPropertyEditor4textEv(
    const qdesigner_internal::TextPropertyEditor *self) {
  return new QString(self->text());
}

//  QSize qdesigner_internal::TextPropertyEditor::sizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK18qdesigner_internal18TextPropertyEditor8sizeHintEv(
    const qdesigner_internal::TextPropertyEditor *self) {
  return new QSize(self->sizeHint());
}

//  QSize qdesigner_internal::TextPropertyEditor::minimumSizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK18qdesigner_internal18TextPropertyEditor15minimumSizeHintEv(
    const qdesigner_internal::TextPropertyEditor *self) {
  return new QSize(self->minimumSizeHint());
}

//  void qdesigner_internal::TextPropertyEditor::setAlignment(Qt::Alignment
//      alignment)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal18TextPropertyEditor12setAlignmentE6QFlagsIN2Qt13AlignmentFlagEE(
    qdesigner_internal::TextPropertyEditor *self,
    int alignment) {
  self->setAlignment(QFlags<Qt::AlignmentFlag>::fromInt(alignment));
}

//  bool qdesigner_internal::TextPropertyEditor::hasAcceptableInput() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18qdesigner_internal18TextPropertyEditor18hasAcceptableInputEv(
    const qdesigner_internal::TextPropertyEditor *self) {
  return self->hasAcceptableInput();
}

//  void qdesigner_internal::TextPropertyEditor::installEventFilter(QObject
//      *filterObject)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal18TextPropertyEditor18installEventFilterEP7QObject(
    qdesigner_internal::TextPropertyEditor *self,
    QObject *filterObject) {
  self->installEventFilter(filterObject);
}

//  QString
//      qdesigner_internal::TextPropertyEditor::stringToEditorString(const
//      QString &s, TextPropertyValidationMode validationMode)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18qdesigner_internal18TextPropertyEditor20stringToEditorStringERK7QStringNS_26TextPropertyValidationModeE(
    const QString *s,
    qdesigner_internal::TextPropertyValidationMode validationMode) {
  return new QString(
      qdesigner_internal::TextPropertyEditor::stringToEditorString(
          *s,
          validationMode));
}

//  QString
//      qdesigner_internal::TextPropertyEditor::editorStringToString(const
//      QString &s, TextPropertyValidationMode validationMode)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18qdesigner_internal18TextPropertyEditor20editorStringToStringERK7QStringNS_26TextPropertyValidationModeE(
    const QString *s,
    qdesigner_internal::TextPropertyValidationMode validationMode) {
  return new QString(
      qdesigner_internal::TextPropertyEditor::editorStringToString(
          *s,
          validationMode));
}

//  bool qdesigner_internal::TextPropertyEditor::multiLine(TextPropertyValida
//      tionMode validationMode)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18qdesigner_internal18TextPropertyEditor9multiLineENS_26TextPropertyValidationModeE(
    qdesigner_internal::TextPropertyValidationMode validationMode) {
  return qdesigner_internal::TextPropertyEditor::multiLine(validationMode);
}

//  void qdesigner_internal::TextPropertyEditor::textChanged(const QString
//      &text)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal18TextPropertyEditor11textChangedERK7QString(
    qdesigner_internal::TextPropertyEditor *self,
    const QString *text) {
  self->textChanged(*text);
}

//  void qdesigner_internal::TextPropertyEditor::editingFinished()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal18TextPropertyEditor15editingFinishedEv(
    qdesigner_internal::TextPropertyEditor *self) {
  self->editingFinished();
}

//  void qdesigner_internal::TextPropertyEditor::setText(const QString &text)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal18TextPropertyEditor7setTextERK7QString(
    qdesigner_internal::TextPropertyEditor *self,
    const QString *text) {
  self->setText(*text);
}

//  void qdesigner_internal::TextPropertyEditor::selectAll()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal18TextPropertyEditor9selectAllEv(
    qdesigner_internal::TextPropertyEditor *self) {
  self->selectAll();
}

//  void qdesigner_internal::TextPropertyEditor::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal18TextPropertyEditor5clearEv(
    qdesigner_internal::TextPropertyEditor *self) {
  self->clear();
}

//  void qdesigner_internal::TextPropertyEditor::resizeEvent(QResizeEvent
//      *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal18TextPropertyEditor11resizeEventEP12QResizeEvent(
    qdesigner_internal::TextPropertyEditor *self,
    QResizeEvent *event) {
  self->resizeEvent(event);
}

//  void qdesigner_internal::TextPropertyEditor::slotTextChanged(const
//      QString &text)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal18TextPropertyEditor15slotTextChangedERK7QString(
    qdesigner_internal::TextPropertyEditor *self,
    const QString *text) {
  self->slotTextChanged(*text);
}

//  void qdesigner_internal::TextPropertyEditor::slotTextEdited()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal18TextPropertyEditor14slotTextEditedEv(
    qdesigner_internal::TextPropertyEditor *self) {
  self->slotTextEdited();
}

//  void qdesigner_internal::TextPropertyEditor::slotEditingFinished()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal18TextPropertyEditor19slotEditingFinishedEv(
    qdesigner_internal::TextPropertyEditor *self) {
  self->slotEditingFinished();
}

//  void qdesigner_internal::TextPropertyEditor::setRegularExpressionValidato
//      r(const QString &pattern)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal18TextPropertyEditor29setRegularExpressionValidatorERK7QString(
    qdesigner_internal::TextPropertyEditor *self,
    const QString *pattern) {
  self->setRegularExpressionValidator(*pattern);
}

//  void qdesigner_internal::TextPropertyEditor::markIntermediateState()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal18TextPropertyEditor21markIntermediateStateEv(
    qdesigner_internal::TextPropertyEditor *self) {
  self->markIntermediateState();
}

//  a Python function taken by a Cuteqdesigner_internal_TextPropertyEditor,
//      for the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_qdesigner_internal_TextPropertyEditor(
    qdesigner_internal::TextPropertyEditor *self,
    const char *key,
    void *call) {
  return static_cast<Cuteqdesigner_internal_TextPropertyEditor *>(self)->take(key, call);
}

//  the method list moc wrote for qdesigner_internal::TextPropertyEditor, for
//      the extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_qdesigner_internal_TextPropertyEditor() {
  return &qdesigner_internal::TextPropertyEditor::staticMetaObject;
}

//  QSize qdesigner_internal::TextPropertyEditor::sizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_own_ZNK18qdesigner_internal18TextPropertyEditor8sizeHintEv(
    const qdesigner_internal::TextPropertyEditor *self) {
  return new QSize(self->qdesigner_internal::TextPropertyEditor::sizeHint());
}

//  QSize qdesigner_internal::TextPropertyEditor::minimumSizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_own_ZNK18qdesigner_internal18TextPropertyEditor15minimumSizeHintEv(
    const qdesigner_internal::TextPropertyEditor *self) {
  return new QSize(
      self->qdesigner_internal::TextPropertyEditor::minimumSizeHint());
}

//  void qdesigner_internal::TextPropertyEditor::resizeEvent(QResizeEvent
//      *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal18TextPropertyEditor11resizeEventEP12QResizeEvent(
    qdesigner_internal::TextPropertyEditor *self,
    QResizeEvent *event) {
  static_cast<Ownqdesigner_internal_TextPropertyEditor *>(self)->Ownqdesigner_internal_TextPropertyEditor::resizeEvent(
      event);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member TextPropertyValidationMode
//      qdesigner_internal::TextPropertyEditor::m_validationMode
extern "C" Q_DECL_EXPORT
qdesigner_internal::TextPropertyValidationMode ritual_get_18qdesigner_internal18TextPropertyEditor16m_validationMode(
    qdesigner_internal::TextPropertyEditor *self) {
  return self->m_validationMode;
}

//  writes the data member TextPropertyValidationMode
//      qdesigner_internal::TextPropertyEditor::m_validationMode
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal18TextPropertyEditor16m_validationMode(
    qdesigner_internal::TextPropertyEditor *self,
    qdesigner_internal::TextPropertyValidationMode value) {
  self->m_validationMode = value;
}

//  reads the data member UpdateMode
//      qdesigner_internal::TextPropertyEditor::m_updateMode
extern "C" Q_DECL_EXPORT
qdesigner_internal::TextPropertyEditor::UpdateMode ritual_get_18qdesigner_internal18TextPropertyEditor12m_updateMode(
    qdesigner_internal::TextPropertyEditor *self) {
  return self->m_updateMode;
}

//  writes the data member UpdateMode
//      qdesigner_internal::TextPropertyEditor::m_updateMode
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal18TextPropertyEditor12m_updateMode(
    qdesigner_internal::TextPropertyEditor *self,
    qdesigner_internal::TextPropertyEditor::UpdateMode value) {
  self->m_updateMode = value;
}

//  reads the data member PropertyLineEdit *
//      qdesigner_internal::TextPropertyEditor::m_lineEdit
extern "C" Q_DECL_EXPORT
qdesigner_internal::PropertyLineEdit *ritual_get_18qdesigner_internal18TextPropertyEditor10m_lineEdit(
    qdesigner_internal::TextPropertyEditor *self) {
  return self->m_lineEdit;
}

//  writes the data member PropertyLineEdit *
//      qdesigner_internal::TextPropertyEditor::m_lineEdit
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal18TextPropertyEditor10m_lineEdit(
    qdesigner_internal::TextPropertyEditor *self,
    qdesigner_internal::PropertyLineEdit *value) {
  self->m_lineEdit = value;
}

//  reads the data member QString
//      qdesigner_internal::TextPropertyEditor::m_cachedText
extern "C" Q_DECL_EXPORT
QString *ritual_get_18qdesigner_internal18TextPropertyEditor12m_cachedText(
    qdesigner_internal::TextPropertyEditor *self) {
  return new QString(self->m_cachedText);
}

//  writes the data member QString
//      qdesigner_internal::TextPropertyEditor::m_cachedText
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal18TextPropertyEditor12m_cachedText(
    qdesigner_internal::TextPropertyEditor *self,
    const QString *value) {
  self->m_cachedText = *value;
}

//  reads the data member bool
//      qdesigner_internal::TextPropertyEditor::m_textEdited
extern "C" Q_DECL_EXPORT
bool ritual_get_18qdesigner_internal18TextPropertyEditor12m_textEdited(
    qdesigner_internal::TextPropertyEditor *self) {
  return self->m_textEdited;
}

//  writes the data member bool
//      qdesigner_internal::TextPropertyEditor::m_textEdited
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal18TextPropertyEditor12m_textEdited(
    qdesigner_internal::TextPropertyEditor *self,
    bool value) {
  self->m_textEdited = value;
}
