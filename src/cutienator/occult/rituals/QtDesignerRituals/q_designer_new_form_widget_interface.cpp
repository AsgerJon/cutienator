//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/abstractnewformwidget.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtDesigner/abstractnewformwidget.h>
#include <QtCore/qstring.h>
#include <QtCore/qsize.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QDesignerNewFormWidgetInterface that Python can take functions over in. Every QDesignerNewFormWidgetInterface
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQDesignerNewFormWidgetInterfaceCall0)(const void *, int *);
typedef QString * (*CuteQDesignerNewFormWidgetInterfaceCall1)(const void *, QString *, int *);
typedef int (*CuteQDesignerNewFormWidgetInterfaceCall2)(const void *, int *);
typedef void (*CuteQDesignerNewFormWidgetInterfaceCall3)(const void *, bool, int *);
typedef const QSize * (*CuteQDesignerNewFormWidgetInterfaceCall4)(const void *, int *);
typedef const QSize * (*CuteQDesignerNewFormWidgetInterfaceCall5)(const void *, int *);
typedef int (*CuteQDesignerNewFormWidgetInterfaceCall6)(const void *, int, int *);
typedef bool (*CuteQDesignerNewFormWidgetInterfaceCall7)(const void *, int *);
typedef void * (*CuteQDesignerNewFormWidgetInterfaceCall8)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDesignerNewFormWidgetInterfaceCall9)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
typedef void (*CuteQDesignerNewFormWidgetInterfaceCall10)(const void *, QMouseEvent *, int *);
typedef void (*CuteQDesignerNewFormWidgetInterfaceCall11)(const void *, QMouseEvent *, int *);
typedef void (*CuteQDesignerNewFormWidgetInterfaceCall12)(const void *, QMouseEvent *, int *);
typedef void (*CuteQDesignerNewFormWidgetInterfaceCall13)(const void *, QMouseEvent *, int *);
#if QT_CONFIG(wheelevent)
typedef void (*CuteQDesignerNewFormWidgetInterfaceCall14)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(wheelevent)
typedef void (*CuteQDesignerNewFormWidgetInterfaceCall15)(const void *, QKeyEvent *, int *);
typedef void (*CuteQDesignerNewFormWidgetInterfaceCall16)(const void *, QKeyEvent *, int *);
typedef void (*CuteQDesignerNewFormWidgetInterfaceCall17)(const void *, QFocusEvent *, int *);
typedef void (*CuteQDesignerNewFormWidgetInterfaceCall18)(const void *, QFocusEvent *, int *);
typedef void (*CuteQDesignerNewFormWidgetInterfaceCall19)(const void *, QEnterEvent *, int *);
typedef void (*CuteQDesignerNewFormWidgetInterfaceCall20)(const void *, QEvent *, int *);
typedef void (*CuteQDesignerNewFormWidgetInterfaceCall21)(const void *, QPaintEvent *, int *);
typedef void (*CuteQDesignerNewFormWidgetInterfaceCall22)(const void *, QMoveEvent *, int *);
typedef void (*CuteQDesignerNewFormWidgetInterfaceCall23)(const void *, QResizeEvent *, int *);
typedef void (*CuteQDesignerNewFormWidgetInterfaceCall24)(const void *, QCloseEvent *, int *);
#if !defined(QT_NO_CONTEXTMENU)
typedef void (*CuteQDesignerNewFormWidgetInterfaceCall25)(const void *, QContextMenuEvent *, int *);
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(tabletevent)
typedef void (*CuteQDesignerNewFormWidgetInterfaceCall26)(const void *, QTabletEvent *, int *);
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
typedef void (*CuteQDesignerNewFormWidgetInterfaceCall27)(const void *, QActionEvent *, int *);
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQDesignerNewFormWidgetInterfaceCall28)(const void *, QDragEnterEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQDesignerNewFormWidgetInterfaceCall29)(const void *, QDragMoveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQDesignerNewFormWidgetInterfaceCall30)(const void *, QDragLeaveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQDesignerNewFormWidgetInterfaceCall31)(const void *, QDropEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
typedef void (*CuteQDesignerNewFormWidgetInterfaceCall32)(const void *, QShowEvent *, int *);
typedef void (*CuteQDesignerNewFormWidgetInterfaceCall33)(const void *, QHideEvent *, int *);
typedef bool (*CuteQDesignerNewFormWidgetInterfaceCall34)(const void *, const QByteArray *, void *, qintptr *, int *);
typedef void (*CuteQDesignerNewFormWidgetInterfaceCall35)(const void *, QEvent *, int *);
typedef int (*CuteQDesignerNewFormWidgetInterfaceCall36)(const void *, int, int *);
typedef void (*CuteQDesignerNewFormWidgetInterfaceCall37)(const void *, QPainter *, int *);
typedef void * (*CuteQDesignerNewFormWidgetInterfaceCall38)(const void *, QPoint *, int *);
typedef void * (*CuteQDesignerNewFormWidgetInterfaceCall39)(const void *, int *);
typedef void (*CuteQDesignerNewFormWidgetInterfaceCall40)(const void *, QInputMethodEvent *, int *);
typedef const QVariant * (*CuteQDesignerNewFormWidgetInterfaceCall41)(const void *, int, int *);
typedef bool (*CuteQDesignerNewFormWidgetInterfaceCall42)(const void *, bool, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDesignerNewFormWidgetInterfaceCall43)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDesignerNewFormWidgetInterfaceCall44)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDesignerNewFormWidgetInterfaceCall45)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDesignerNewFormWidgetInterfaceCall46)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDesignerNewFormWidgetInterfaceCall47)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDesignerNewFormWidgetInterfaceCall48)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQDesignerNewFormWidgetInterface : public QDesignerNewFormWidgetInterface {
public:
  using QDesignerNewFormWidgetInterface::QDesignerNewFormWidgetInterface;
  void *taken[49] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK31QDesignerNewFormWidgetInterface18hasCurrentTemplateEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN31QDesignerNewFormWidgetInterface15currentTemplateEP7QString")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice7devTypeEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10setVisibleEb")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget8sizeHintEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget15minimumSizeHintEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget14heightForWidthEi")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget17hasHeightForWidthEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11paintEngineEv")) {
      taken[8] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QWidget15mousePressEventEP11QMouseEvent")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget17mouseReleaseEventEP11QMouseEvent")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget21mouseDoubleClickEventEP11QMouseEvent")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget14mouseMoveEventEP11QMouseEvent")) {
      taken[13] = call;
      return true;
    }
#if QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWidget10wheelEventEP11QWheelEvent")) {
      taken[14] = call;
      return true;
    }
#endif  // QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWidget13keyPressEventEP9QKeyEvent")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget15keyReleaseEventEP9QKeyEvent")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget12focusInEventEP11QFocusEvent")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget13focusOutEventEP11QFocusEvent")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10enterEventEP11QEnterEvent")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10leaveEventEP6QEvent")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10paintEventEP11QPaintEvent")) {
      taken[21] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget9moveEventEP10QMoveEvent")) {
      taken[22] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget11resizeEventEP12QResizeEvent")) {
      taken[23] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10closeEventEP11QCloseEvent")) {
      taken[24] = call;
      return true;
    }
#if !defined(QT_NO_CONTEXTMENU)
    if (!std::strcmp(key, "_ZN7QWidget16contextMenuEventEP17QContextMenuEvent")) {
      taken[25] = call;
      return true;
    }
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(tabletevent)
    if (!std::strcmp(key, "_ZN7QWidget11tabletEventEP12QTabletEvent")) {
      taken[26] = call;
      return true;
    }
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
    if (!std::strcmp(key, "_ZN7QWidget11actionEventEP12QActionEvent")) {
      taken[27] = call;
      return true;
    }
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget14dragEnterEventEP15QDragEnterEvent")) {
      taken[28] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget13dragMoveEventEP14QDragMoveEvent")) {
      taken[29] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget14dragLeaveEventEP15QDragLeaveEvent")) {
      taken[30] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget9dropEventEP10QDropEvent")) {
      taken[31] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget9showEventEP10QShowEvent")) {
      taken[32] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget9hideEventEP10QHideEvent")) {
      taken[33] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget11nativeEventERK10QByteArrayPvPx")) {
      taken[34] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget11changeEventEP6QEvent")) {
      taken[35] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice6metricENS_17PaintDeviceMetricE")) {
      taken[36] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11initPainterEP8QPainter")) {
      taken[37] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice10redirectedEP6QPoint")) {
      taken[38] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice13sharedPainterEv")) {
      taken[39] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget16inputMethodEventEP17QInputMethodEvent")) {
      taken[40] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget16inputMethodQueryEN2Qt16InputMethodQueryE")) {
      taken[41] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget18focusNextPrevChildEb")) {
      taken[42] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[43] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[44] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[45] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[46] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[47] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[48] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  bool QDesignerNewFormWidgetInterface::hasCurrentTemplate() const
  bool hasCurrentTemplate() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQDesignerNewFormWidgetInterfaceCall0 cuteCall = reinterpret_cast<CuteQDesignerNewFormWidgetInterfaceCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  QString QDesignerNewFormWidgetInterface::currentTemplate(QString
  //      *errorMessage)
  QString currentTemplate(QString *errorMessage) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQDesignerNewFormWidgetInterfaceCall1 cuteCall = reinterpret_cast<CuteQDesignerNewFormWidgetInterfaceCall1>(taken[1]);
      QString * cuteGiven = cuteCall(this, errorMessage, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QString();
  }

  //  int QWidget::devType() const
  int devType() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQDesignerNewFormWidgetInterfaceCall2 cuteCall = reinterpret_cast<CuteQDesignerNewFormWidgetInterfaceCall2>(taken[2]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::devType();
  }

  //  void QWidget::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQDesignerNewFormWidgetInterfaceCall3 cuteCall = reinterpret_cast<CuteQDesignerNewFormWidgetInterfaceCall3>(taken[3]);
      cuteCall(this, visible, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::setVisible(visible);
  }

  //  QSize QWidget::sizeHint() const
  QSize sizeHint() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQDesignerNewFormWidgetInterfaceCall4 cuteCall = reinterpret_cast<CuteQDesignerNewFormWidgetInterfaceCall4>(taken[4]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::sizeHint();
  }

  //  QSize QWidget::minimumSizeHint() const
  QSize minimumSizeHint() const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQDesignerNewFormWidgetInterfaceCall5 cuteCall = reinterpret_cast<CuteQDesignerNewFormWidgetInterfaceCall5>(taken[5]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::minimumSizeHint();
  }

  //  int QWidget::heightForWidth(int a0) const
  int heightForWidth(int a0) const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQDesignerNewFormWidgetInterfaceCall6 cuteCall = reinterpret_cast<CuteQDesignerNewFormWidgetInterfaceCall6>(taken[6]);
      int cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::heightForWidth(a0);
  }

  //  bool QWidget::hasHeightForWidth() const
  bool hasHeightForWidth() const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQDesignerNewFormWidgetInterfaceCall7 cuteCall = reinterpret_cast<CuteQDesignerNewFormWidgetInterfaceCall7>(taken[7]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::hasHeightForWidth();
  }

  //  QPaintEngine *QWidget::paintEngine() const
  QPaintEngine *paintEngine() const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQDesignerNewFormWidgetInterfaceCall8 cuteCall = reinterpret_cast<CuteQDesignerNewFormWidgetInterfaceCall8>(taken[8]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintEngine *>(cuteGiven);
    }
    return QWidget::paintEngine();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QWidget::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQDesignerNewFormWidgetInterfaceCall9 cuteCall = reinterpret_cast<CuteQDesignerNewFormWidgetInterfaceCall9>(taken[9]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  void QWidget::mousePressEvent(QMouseEvent *event)
  void mousePressEvent(QMouseEvent *event) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQDesignerNewFormWidgetInterfaceCall10 cuteCall = reinterpret_cast<CuteQDesignerNewFormWidgetInterfaceCall10>(taken[10]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mousePressEvent(event);
  }

  //  void QWidget::mouseReleaseEvent(QMouseEvent *event)
  void mouseReleaseEvent(QMouseEvent *event) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQDesignerNewFormWidgetInterfaceCall11 cuteCall = reinterpret_cast<CuteQDesignerNewFormWidgetInterfaceCall11>(taken[11]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseReleaseEvent(event);
  }

  //  void QWidget::mouseDoubleClickEvent(QMouseEvent *event)
  void mouseDoubleClickEvent(QMouseEvent *event) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQDesignerNewFormWidgetInterfaceCall12 cuteCall = reinterpret_cast<CuteQDesignerNewFormWidgetInterfaceCall12>(taken[12]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseDoubleClickEvent(event);
  }

  //  void QWidget::mouseMoveEvent(QMouseEvent *event)
  void mouseMoveEvent(QMouseEvent *event) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQDesignerNewFormWidgetInterfaceCall13 cuteCall = reinterpret_cast<CuteQDesignerNewFormWidgetInterfaceCall13>(taken[13]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseMoveEvent(event);
  }

#if QT_CONFIG(wheelevent)
  //  void QWidget::wheelEvent(QWheelEvent *event)
  void wheelEvent(QWheelEvent *event) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQDesignerNewFormWidgetInterfaceCall14 cuteCall = reinterpret_cast<CuteQDesignerNewFormWidgetInterfaceCall14>(taken[14]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::wheelEvent(event);
  }
#endif  // QT_CONFIG(wheelevent)

  //  void QWidget::keyPressEvent(QKeyEvent *event)
  void keyPressEvent(QKeyEvent *event) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQDesignerNewFormWidgetInterfaceCall15 cuteCall = reinterpret_cast<CuteQDesignerNewFormWidgetInterfaceCall15>(taken[15]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::keyPressEvent(event);
  }

  //  void QWidget::keyReleaseEvent(QKeyEvent *event)
  void keyReleaseEvent(QKeyEvent *event) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQDesignerNewFormWidgetInterfaceCall16 cuteCall = reinterpret_cast<CuteQDesignerNewFormWidgetInterfaceCall16>(taken[16]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::keyReleaseEvent(event);
  }

  //  void QWidget::focusInEvent(QFocusEvent *event)
  void focusInEvent(QFocusEvent *event) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQDesignerNewFormWidgetInterfaceCall17 cuteCall = reinterpret_cast<CuteQDesignerNewFormWidgetInterfaceCall17>(taken[17]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusInEvent(event);
  }

  //  void QWidget::focusOutEvent(QFocusEvent *event)
  void focusOutEvent(QFocusEvent *event) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQDesignerNewFormWidgetInterfaceCall18 cuteCall = reinterpret_cast<CuteQDesignerNewFormWidgetInterfaceCall18>(taken[18]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusOutEvent(event);
  }

  //  void QWidget::enterEvent(QEnterEvent *event)
  void enterEvent(QEnterEvent *event) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQDesignerNewFormWidgetInterfaceCall19 cuteCall = reinterpret_cast<CuteQDesignerNewFormWidgetInterfaceCall19>(taken[19]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::enterEvent(event);
  }

  //  void QWidget::leaveEvent(QEvent *event)
  void leaveEvent(QEvent *event) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQDesignerNewFormWidgetInterfaceCall20 cuteCall = reinterpret_cast<CuteQDesignerNewFormWidgetInterfaceCall20>(taken[20]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::leaveEvent(event);
  }

  //  void QWidget::paintEvent(QPaintEvent *event)
  void paintEvent(QPaintEvent *event) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQDesignerNewFormWidgetInterfaceCall21 cuteCall = reinterpret_cast<CuteQDesignerNewFormWidgetInterfaceCall21>(taken[21]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::paintEvent(event);
  }

  //  void QWidget::moveEvent(QMoveEvent *event)
  void moveEvent(QMoveEvent *event) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQDesignerNewFormWidgetInterfaceCall22 cuteCall = reinterpret_cast<CuteQDesignerNewFormWidgetInterfaceCall22>(taken[22]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::moveEvent(event);
  }

  //  void QWidget::resizeEvent(QResizeEvent *event)
  void resizeEvent(QResizeEvent *event) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQDesignerNewFormWidgetInterfaceCall23 cuteCall = reinterpret_cast<CuteQDesignerNewFormWidgetInterfaceCall23>(taken[23]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::resizeEvent(event);
  }

  //  void QWidget::closeEvent(QCloseEvent *event)
  void closeEvent(QCloseEvent *event) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQDesignerNewFormWidgetInterfaceCall24 cuteCall = reinterpret_cast<CuteQDesignerNewFormWidgetInterfaceCall24>(taken[24]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::closeEvent(event);
  }

#if !defined(QT_NO_CONTEXTMENU)
  //  void QWidget::contextMenuEvent(QContextMenuEvent *event)
  void contextMenuEvent(QContextMenuEvent *event) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQDesignerNewFormWidgetInterfaceCall25 cuteCall = reinterpret_cast<CuteQDesignerNewFormWidgetInterfaceCall25>(taken[25]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::contextMenuEvent(event);
  }
#endif  // !defined(QT_NO_CONTEXTMENU)

#if QT_CONFIG(tabletevent)
  //  void QWidget::tabletEvent(QTabletEvent *event)
  void tabletEvent(QTabletEvent *event) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQDesignerNewFormWidgetInterfaceCall26 cuteCall = reinterpret_cast<CuteQDesignerNewFormWidgetInterfaceCall26>(taken[26]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::tabletEvent(event);
  }
#endif  // QT_CONFIG(tabletevent)

#if !defined(QT_NO_ACTION)
  //  void QWidget::actionEvent(QActionEvent *event)
  void actionEvent(QActionEvent *event) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQDesignerNewFormWidgetInterfaceCall27 cuteCall = reinterpret_cast<CuteQDesignerNewFormWidgetInterfaceCall27>(taken[27]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::actionEvent(event);
  }
#endif  // !defined(QT_NO_ACTION)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragEnterEvent(QDragEnterEvent *event)
  void dragEnterEvent(QDragEnterEvent *event) override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQDesignerNewFormWidgetInterfaceCall28 cuteCall = reinterpret_cast<CuteQDesignerNewFormWidgetInterfaceCall28>(taken[28]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragEnterEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragMoveEvent(QDragMoveEvent *event)
  void dragMoveEvent(QDragMoveEvent *event) override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQDesignerNewFormWidgetInterfaceCall29 cuteCall = reinterpret_cast<CuteQDesignerNewFormWidgetInterfaceCall29>(taken[29]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragMoveEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragLeaveEvent(QDragLeaveEvent *event)
  void dragLeaveEvent(QDragLeaveEvent *event) override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQDesignerNewFormWidgetInterfaceCall30 cuteCall = reinterpret_cast<CuteQDesignerNewFormWidgetInterfaceCall30>(taken[30]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragLeaveEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dropEvent(QDropEvent *event)
  void dropEvent(QDropEvent *event) override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQDesignerNewFormWidgetInterfaceCall31 cuteCall = reinterpret_cast<CuteQDesignerNewFormWidgetInterfaceCall31>(taken[31]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dropEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

  //  void QWidget::showEvent(QShowEvent *event)
  void showEvent(QShowEvent *event) override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQDesignerNewFormWidgetInterfaceCall32 cuteCall = reinterpret_cast<CuteQDesignerNewFormWidgetInterfaceCall32>(taken[32]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::showEvent(event);
  }

  //  void QWidget::hideEvent(QHideEvent *event)
  void hideEvent(QHideEvent *event) override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQDesignerNewFormWidgetInterfaceCall33 cuteCall = reinterpret_cast<CuteQDesignerNewFormWidgetInterfaceCall33>(taken[33]);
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
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQDesignerNewFormWidgetInterfaceCall34 cuteCall = reinterpret_cast<CuteQDesignerNewFormWidgetInterfaceCall34>(taken[34]);
      bool cuteGiven = cuteCall(this, &eventType, message, result, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::nativeEvent(eventType, message, result);
  }

  //  void QWidget::changeEvent(QEvent *a0)
  void changeEvent(QEvent *a0) override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQDesignerNewFormWidgetInterfaceCall35 cuteCall = reinterpret_cast<CuteQDesignerNewFormWidgetInterfaceCall35>(taken[35]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::changeEvent(a0);
  }

  //  int QWidget::metric(PaintDeviceMetric a0) const
  int metric(QPaintDevice::PaintDeviceMetric a0) const override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQDesignerNewFormWidgetInterfaceCall36 cuteCall = reinterpret_cast<CuteQDesignerNewFormWidgetInterfaceCall36>(taken[36]);
      int cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::metric(a0);
  }

  //  void QWidget::initPainter(QPainter *painter) const
  void initPainter(QPainter *painter) const override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQDesignerNewFormWidgetInterfaceCall37 cuteCall = reinterpret_cast<CuteQDesignerNewFormWidgetInterfaceCall37>(taken[37]);
      cuteCall(this, painter, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::initPainter(painter);
  }

  //  QPaintDevice *QWidget::redirected(QPoint *offset) const
  QPaintDevice *redirected(QPoint *offset) const override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQDesignerNewFormWidgetInterfaceCall38 cuteCall = reinterpret_cast<CuteQDesignerNewFormWidgetInterfaceCall38>(taken[38]);
      void * cuteGiven = cuteCall(this, offset, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintDevice *>(cuteGiven);
    }
    return QWidget::redirected(offset);
  }

  //  QPainter *QWidget::sharedPainter() const
  QPainter *sharedPainter() const override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQDesignerNewFormWidgetInterfaceCall39 cuteCall = reinterpret_cast<CuteQDesignerNewFormWidgetInterfaceCall39>(taken[39]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPainter *>(cuteGiven);
    }
    return QWidget::sharedPainter();
  }

  //  void QWidget::inputMethodEvent(QInputMethodEvent *a0)
  void inputMethodEvent(QInputMethodEvent *a0) override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQDesignerNewFormWidgetInterfaceCall40 cuteCall = reinterpret_cast<CuteQDesignerNewFormWidgetInterfaceCall40>(taken[40]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::inputMethodEvent(a0);
  }

  //  QVariant QWidget::inputMethodQuery(Qt::InputMethodQuery a0) const
  QVariant inputMethodQuery(Qt::InputMethodQuery a0) const override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQDesignerNewFormWidgetInterfaceCall41 cuteCall = reinterpret_cast<CuteQDesignerNewFormWidgetInterfaceCall41>(taken[41]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::inputMethodQuery(a0);
  }

  //  bool QWidget::focusNextPrevChild(bool next)
  bool focusNextPrevChild(bool next) override {
    if (taken[42]) {
      int cuteHandled = 0;
      CuteQDesignerNewFormWidgetInterfaceCall42 cuteCall = reinterpret_cast<CuteQDesignerNewFormWidgetInterfaceCall42>(taken[42]);
      bool cuteGiven = cuteCall(this, next, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::focusNextPrevChild(next);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[43]) {
      int cuteHandled = 0;
      CuteQDesignerNewFormWidgetInterfaceCall43 cuteCall = reinterpret_cast<CuteQDesignerNewFormWidgetInterfaceCall43>(taken[43]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[44]) {
      int cuteHandled = 0;
      CuteQDesignerNewFormWidgetInterfaceCall44 cuteCall = reinterpret_cast<CuteQDesignerNewFormWidgetInterfaceCall44>(taken[44]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[45]) {
      int cuteHandled = 0;
      CuteQDesignerNewFormWidgetInterfaceCall45 cuteCall = reinterpret_cast<CuteQDesignerNewFormWidgetInterfaceCall45>(taken[45]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[46]) {
      int cuteHandled = 0;
      CuteQDesignerNewFormWidgetInterfaceCall46 cuteCall = reinterpret_cast<CuteQDesignerNewFormWidgetInterfaceCall46>(taken[46]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[47]) {
      int cuteHandled = 0;
      CuteQDesignerNewFormWidgetInterfaceCall47 cuteCall = reinterpret_cast<CuteQDesignerNewFormWidgetInterfaceCall47>(taken[47]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[48]) {
      int cuteHandled = 0;
      CuteQDesignerNewFormWidgetInterfaceCall48 cuteCall = reinterpret_cast<CuteQDesignerNewFormWidgetInterfaceCall48>(taken[48]);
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
    return cuteClassMeta ? cuteClassMeta : QDesignerNewFormWidgetInterface::metaObject();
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
    return QDesignerNewFormWidgetInterface::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QDesignerNewFormWidgetInterface::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK31QDesignerNewFormWidgetInterface10metaObjectEv(
    const QDesignerNewFormWidgetInterface *self) {
  return self->metaObject();
}

//  void *QDesignerNewFormWidgetInterface::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN31QDesignerNewFormWidgetInterface11qt_metacastEPKc(
    QDesignerNewFormWidgetInterface *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QDesignerNewFormWidgetInterface::qt_metacall(QMetaObject::Call a0,
//      int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN31QDesignerNewFormWidgetInterface11qt_metacallEN11QMetaObject4CallEiPPv(
    QDesignerNewFormWidgetInterface *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QDesignerNewFormWidgetInterface::tr(const char *s, const char *c,
//      int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN31QDesignerNewFormWidgetInterface2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QDesignerNewFormWidgetInterface::tr(s, c, n));
}

//  QDesignerNewFormWidgetInterface::QDesignerNewFormWidgetInterface(QWidget
//      *parent)
extern "C" Q_DECL_EXPORT
QDesignerNewFormWidgetInterface *ritual_ZN31QDesignerNewFormWidgetInterfaceC1EP7QWidget(
    QWidget *parent) {
  return new CuteQDesignerNewFormWidgetInterface(parent);
}

//  QDesignerNewFormWidgetInterface::~QDesignerNewFormWidgetInterface()
extern "C" Q_DECL_EXPORT
void ritual_ZN31QDesignerNewFormWidgetInterfaceD1Ev(
    QDesignerNewFormWidgetInterface *self) {
  delete self;
}

//  bool QDesignerNewFormWidgetInterface::hasCurrentTemplate() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK31QDesignerNewFormWidgetInterface18hasCurrentTemplateEv(
    const QDesignerNewFormWidgetInterface *self) {
  return self->hasCurrentTemplate();
}

//  QString QDesignerNewFormWidgetInterface::currentTemplate(QString
//      *errorMessage)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN31QDesignerNewFormWidgetInterface15currentTemplateEP7QString(
    QDesignerNewFormWidgetInterface *self,
    QString *errorMessage) {
  return new QString(self->currentTemplate(errorMessage));
}

//  QDesignerNewFormWidgetInterface *QDesignerNewFormWidgetInterface::createN
//      ewFormWidget(QDesignerFormEditorInterface *core, QWidget *parent)
extern "C" Q_DECL_EXPORT
QDesignerNewFormWidgetInterface *ritual_ZN31QDesignerNewFormWidgetInterface19createNewFormWidgetEP28QDesignerFormEditorInterfaceP7QWidget(
    QDesignerFormEditorInterface *core,
    QWidget *parent) {
  return QDesignerNewFormWidgetInterface::createNewFormWidget(core, parent);
}

//  void QDesignerNewFormWidgetInterface::templateActivated()
extern "C" Q_DECL_EXPORT
void ritual_ZN31QDesignerNewFormWidgetInterface17templateActivatedEv(
    QDesignerNewFormWidgetInterface *self) {
  self->templateActivated();
}

//  void QDesignerNewFormWidgetInterface::currentTemplateChanged(bool
//      templateSelected)
extern "C" Q_DECL_EXPORT
void ritual_ZN31QDesignerNewFormWidgetInterface22currentTemplateChangedEb(
    QDesignerNewFormWidgetInterface *self,
    bool templateSelected) {
  self->currentTemplateChanged(templateSelected);
}

//  a Python function taken by a CuteQDesignerNewFormWidgetInterface, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QDesignerNewFormWidgetInterface(
    QDesignerNewFormWidgetInterface *self,
    const char *key,
    void *call) {
  return static_cast<CuteQDesignerNewFormWidgetInterface *>(self)->take(key, call);
}

//  the method list moc wrote for QDesignerNewFormWidgetInterface, for the
//      extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QDesignerNewFormWidgetInterface() {
  return &QDesignerNewFormWidgetInterface::staticMetaObject;
}
