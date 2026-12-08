//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/abstractpropertyeditor.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtDesigner/abstractpropertyeditor.h>
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtCore/qsize.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QDesignerPropertyEditorInterface that Python can take functions over in. Every QDesignerPropertyEditorInterface
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQDesignerPropertyEditorInterfaceCall0)(const void *, int *);
typedef bool (*CuteQDesignerPropertyEditorInterfaceCall1)(const void *, int *);
typedef void * (*CuteQDesignerPropertyEditorInterfaceCall2)(const void *, int *);
typedef QString * (*CuteQDesignerPropertyEditorInterfaceCall3)(const void *, int *);
typedef void (*CuteQDesignerPropertyEditorInterfaceCall4)(const void *, QObject *, int *);
typedef void (*CuteQDesignerPropertyEditorInterfaceCall5)(const void *, const QString *, const QVariant *, bool, int *);
typedef void (*CuteQDesignerPropertyEditorInterfaceCall6)(const void *, bool, int *);
typedef int (*CuteQDesignerPropertyEditorInterfaceCall7)(const void *, int *);
typedef void (*CuteQDesignerPropertyEditorInterfaceCall8)(const void *, bool, int *);
typedef const QSize * (*CuteQDesignerPropertyEditorInterfaceCall9)(const void *, int *);
typedef const QSize * (*CuteQDesignerPropertyEditorInterfaceCall10)(const void *, int *);
typedef int (*CuteQDesignerPropertyEditorInterfaceCall11)(const void *, int, int *);
typedef bool (*CuteQDesignerPropertyEditorInterfaceCall12)(const void *, int *);
typedef void * (*CuteQDesignerPropertyEditorInterfaceCall13)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDesignerPropertyEditorInterfaceCall14)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
typedef void (*CuteQDesignerPropertyEditorInterfaceCall15)(const void *, QMouseEvent *, int *);
typedef void (*CuteQDesignerPropertyEditorInterfaceCall16)(const void *, QMouseEvent *, int *);
typedef void (*CuteQDesignerPropertyEditorInterfaceCall17)(const void *, QMouseEvent *, int *);
typedef void (*CuteQDesignerPropertyEditorInterfaceCall18)(const void *, QMouseEvent *, int *);
#if QT_CONFIG(wheelevent)
typedef void (*CuteQDesignerPropertyEditorInterfaceCall19)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(wheelevent)
typedef void (*CuteQDesignerPropertyEditorInterfaceCall20)(const void *, QKeyEvent *, int *);
typedef void (*CuteQDesignerPropertyEditorInterfaceCall21)(const void *, QKeyEvent *, int *);
typedef void (*CuteQDesignerPropertyEditorInterfaceCall22)(const void *, QFocusEvent *, int *);
typedef void (*CuteQDesignerPropertyEditorInterfaceCall23)(const void *, QFocusEvent *, int *);
typedef void (*CuteQDesignerPropertyEditorInterfaceCall24)(const void *, QEnterEvent *, int *);
typedef void (*CuteQDesignerPropertyEditorInterfaceCall25)(const void *, QEvent *, int *);
typedef void (*CuteQDesignerPropertyEditorInterfaceCall26)(const void *, QPaintEvent *, int *);
typedef void (*CuteQDesignerPropertyEditorInterfaceCall27)(const void *, QMoveEvent *, int *);
typedef void (*CuteQDesignerPropertyEditorInterfaceCall28)(const void *, QResizeEvent *, int *);
typedef void (*CuteQDesignerPropertyEditorInterfaceCall29)(const void *, QCloseEvent *, int *);
#if !defined(QT_NO_CONTEXTMENU)
typedef void (*CuteQDesignerPropertyEditorInterfaceCall30)(const void *, QContextMenuEvent *, int *);
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(tabletevent)
typedef void (*CuteQDesignerPropertyEditorInterfaceCall31)(const void *, QTabletEvent *, int *);
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
typedef void (*CuteQDesignerPropertyEditorInterfaceCall32)(const void *, QActionEvent *, int *);
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQDesignerPropertyEditorInterfaceCall33)(const void *, QDragEnterEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQDesignerPropertyEditorInterfaceCall34)(const void *, QDragMoveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQDesignerPropertyEditorInterfaceCall35)(const void *, QDragLeaveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQDesignerPropertyEditorInterfaceCall36)(const void *, QDropEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
typedef void (*CuteQDesignerPropertyEditorInterfaceCall37)(const void *, QShowEvent *, int *);
typedef void (*CuteQDesignerPropertyEditorInterfaceCall38)(const void *, QHideEvent *, int *);
typedef bool (*CuteQDesignerPropertyEditorInterfaceCall39)(const void *, const QByteArray *, void *, qintptr *, int *);
typedef void (*CuteQDesignerPropertyEditorInterfaceCall40)(const void *, QEvent *, int *);
typedef int (*CuteQDesignerPropertyEditorInterfaceCall41)(const void *, int, int *);
typedef void (*CuteQDesignerPropertyEditorInterfaceCall42)(const void *, QPainter *, int *);
typedef void * (*CuteQDesignerPropertyEditorInterfaceCall43)(const void *, QPoint *, int *);
typedef void * (*CuteQDesignerPropertyEditorInterfaceCall44)(const void *, int *);
typedef void (*CuteQDesignerPropertyEditorInterfaceCall45)(const void *, QInputMethodEvent *, int *);
typedef const QVariant * (*CuteQDesignerPropertyEditorInterfaceCall46)(const void *, int, int *);
typedef bool (*CuteQDesignerPropertyEditorInterfaceCall47)(const void *, bool, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDesignerPropertyEditorInterfaceCall48)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDesignerPropertyEditorInterfaceCall49)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDesignerPropertyEditorInterfaceCall50)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDesignerPropertyEditorInterfaceCall51)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDesignerPropertyEditorInterfaceCall52)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDesignerPropertyEditorInterfaceCall53)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQDesignerPropertyEditorInterface : public QDesignerPropertyEditorInterface {
public:
  using QDesignerPropertyEditorInterface::QDesignerPropertyEditorInterface;
  void *taken[54] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK32QDesignerPropertyEditorInterface4coreEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK32QDesignerPropertyEditorInterface10isReadOnlyEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK32QDesignerPropertyEditorInterface6objectEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK32QDesignerPropertyEditorInterface19currentPropertyNameEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN32QDesignerPropertyEditorInterface9setObjectEP7QObject")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN32QDesignerPropertyEditorInterface16setPropertyValueERK7QStringRK8QVariantb")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN32QDesignerPropertyEditorInterface11setReadOnlyEb")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice7devTypeEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10setVisibleEb")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget8sizeHintEv")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget15minimumSizeHintEv")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget14heightForWidthEi")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget17hasHeightForWidthEv")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11paintEngineEv")) {
      taken[13] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[14] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QWidget15mousePressEventEP11QMouseEvent")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget17mouseReleaseEventEP11QMouseEvent")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget21mouseDoubleClickEventEP11QMouseEvent")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget14mouseMoveEventEP11QMouseEvent")) {
      taken[18] = call;
      return true;
    }
#if QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWidget10wheelEventEP11QWheelEvent")) {
      taken[19] = call;
      return true;
    }
#endif  // QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWidget13keyPressEventEP9QKeyEvent")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget15keyReleaseEventEP9QKeyEvent")) {
      taken[21] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget12focusInEventEP11QFocusEvent")) {
      taken[22] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget13focusOutEventEP11QFocusEvent")) {
      taken[23] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10enterEventEP11QEnterEvent")) {
      taken[24] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10leaveEventEP6QEvent")) {
      taken[25] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10paintEventEP11QPaintEvent")) {
      taken[26] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget9moveEventEP10QMoveEvent")) {
      taken[27] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget11resizeEventEP12QResizeEvent")) {
      taken[28] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10closeEventEP11QCloseEvent")) {
      taken[29] = call;
      return true;
    }
#if !defined(QT_NO_CONTEXTMENU)
    if (!std::strcmp(key, "_ZN7QWidget16contextMenuEventEP17QContextMenuEvent")) {
      taken[30] = call;
      return true;
    }
#endif  // !defined(QT_NO_CONTEXTMENU)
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
    if (!std::strcmp(key, "_ZN7QWidget9showEventEP10QShowEvent")) {
      taken[37] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget9hideEventEP10QHideEvent")) {
      taken[38] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget11nativeEventERK10QByteArrayPvPx")) {
      taken[39] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget11changeEventEP6QEvent")) {
      taken[40] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice6metricENS_17PaintDeviceMetricE")) {
      taken[41] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11initPainterEP8QPainter")) {
      taken[42] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice10redirectedEP6QPoint")) {
      taken[43] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice13sharedPainterEv")) {
      taken[44] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget16inputMethodEventEP17QInputMethodEvent")) {
      taken[45] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget16inputMethodQueryEN2Qt16InputMethodQueryE")) {
      taken[46] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget18focusNextPrevChildEb")) {
      taken[47] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[48] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[49] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[50] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[51] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[52] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[53] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  QDesignerFormEditorInterface
  //      *QDesignerPropertyEditorInterface::core() const
  QDesignerFormEditorInterface *core() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQDesignerPropertyEditorInterfaceCall0 cuteCall = reinterpret_cast<CuteQDesignerPropertyEditorInterfaceCall0>(taken[0]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QDesignerFormEditorInterface *>(cuteGiven);
    }
    return QDesignerPropertyEditorInterface::core();
  }

  //  bool QDesignerPropertyEditorInterface::isReadOnly() const
  bool isReadOnly() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQDesignerPropertyEditorInterfaceCall1 cuteCall = reinterpret_cast<CuteQDesignerPropertyEditorInterfaceCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  QObject *QDesignerPropertyEditorInterface::object() const
  QObject *object() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQDesignerPropertyEditorInterfaceCall2 cuteCall = reinterpret_cast<CuteQDesignerPropertyEditorInterfaceCall2>(taken[2]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QObject *>(cuteGiven);
    }
    return nullptr;
  }

  //  QString QDesignerPropertyEditorInterface::currentPropertyName() const
  QString currentPropertyName() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQDesignerPropertyEditorInterfaceCall3 cuteCall = reinterpret_cast<CuteQDesignerPropertyEditorInterfaceCall3>(taken[3]);
      QString * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QString();
  }

  //  void QDesignerPropertyEditorInterface::setObject(QObject *object)
  void setObject(QObject *object) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQDesignerPropertyEditorInterfaceCall4 cuteCall = reinterpret_cast<CuteQDesignerPropertyEditorInterfaceCall4>(taken[4]);
      cuteCall(this, object, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QDesignerPropertyEditorInterface::setPropertyValue(const QString
  //      &name, const QVariant &value, bool changed)
  void setPropertyValue(
      const QString &name,
      const QVariant &value,
      bool changed) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQDesignerPropertyEditorInterfaceCall5 cuteCall = reinterpret_cast<CuteQDesignerPropertyEditorInterfaceCall5>(taken[5]);
      cuteCall(this, &name, &value, changed, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QDesignerPropertyEditorInterface::setReadOnly(bool readOnly)
  void setReadOnly(bool readOnly) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQDesignerPropertyEditorInterfaceCall6 cuteCall = reinterpret_cast<CuteQDesignerPropertyEditorInterfaceCall6>(taken[6]);
      cuteCall(this, readOnly, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  int QWidget::devType() const
  int devType() const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQDesignerPropertyEditorInterfaceCall7 cuteCall = reinterpret_cast<CuteQDesignerPropertyEditorInterfaceCall7>(taken[7]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::devType();
  }

  //  void QWidget::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQDesignerPropertyEditorInterfaceCall8 cuteCall = reinterpret_cast<CuteQDesignerPropertyEditorInterfaceCall8>(taken[8]);
      cuteCall(this, visible, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::setVisible(visible);
  }

  //  QSize QWidget::sizeHint() const
  QSize sizeHint() const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQDesignerPropertyEditorInterfaceCall9 cuteCall = reinterpret_cast<CuteQDesignerPropertyEditorInterfaceCall9>(taken[9]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::sizeHint();
  }

  //  QSize QWidget::minimumSizeHint() const
  QSize minimumSizeHint() const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQDesignerPropertyEditorInterfaceCall10 cuteCall = reinterpret_cast<CuteQDesignerPropertyEditorInterfaceCall10>(taken[10]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::minimumSizeHint();
  }

  //  int QWidget::heightForWidth(int a0) const
  int heightForWidth(int a0) const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQDesignerPropertyEditorInterfaceCall11 cuteCall = reinterpret_cast<CuteQDesignerPropertyEditorInterfaceCall11>(taken[11]);
      int cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::heightForWidth(a0);
  }

  //  bool QWidget::hasHeightForWidth() const
  bool hasHeightForWidth() const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQDesignerPropertyEditorInterfaceCall12 cuteCall = reinterpret_cast<CuteQDesignerPropertyEditorInterfaceCall12>(taken[12]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::hasHeightForWidth();
  }

  //  QPaintEngine *QWidget::paintEngine() const
  QPaintEngine *paintEngine() const override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQDesignerPropertyEditorInterfaceCall13 cuteCall = reinterpret_cast<CuteQDesignerPropertyEditorInterfaceCall13>(taken[13]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintEngine *>(cuteGiven);
    }
    return QWidget::paintEngine();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QWidget::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQDesignerPropertyEditorInterfaceCall14 cuteCall = reinterpret_cast<CuteQDesignerPropertyEditorInterfaceCall14>(taken[14]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  void QWidget::mousePressEvent(QMouseEvent *event)
  void mousePressEvent(QMouseEvent *event) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQDesignerPropertyEditorInterfaceCall15 cuteCall = reinterpret_cast<CuteQDesignerPropertyEditorInterfaceCall15>(taken[15]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mousePressEvent(event);
  }

  //  void QWidget::mouseReleaseEvent(QMouseEvent *event)
  void mouseReleaseEvent(QMouseEvent *event) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQDesignerPropertyEditorInterfaceCall16 cuteCall = reinterpret_cast<CuteQDesignerPropertyEditorInterfaceCall16>(taken[16]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseReleaseEvent(event);
  }

  //  void QWidget::mouseDoubleClickEvent(QMouseEvent *event)
  void mouseDoubleClickEvent(QMouseEvent *event) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQDesignerPropertyEditorInterfaceCall17 cuteCall = reinterpret_cast<CuteQDesignerPropertyEditorInterfaceCall17>(taken[17]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseDoubleClickEvent(event);
  }

  //  void QWidget::mouseMoveEvent(QMouseEvent *event)
  void mouseMoveEvent(QMouseEvent *event) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQDesignerPropertyEditorInterfaceCall18 cuteCall = reinterpret_cast<CuteQDesignerPropertyEditorInterfaceCall18>(taken[18]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseMoveEvent(event);
  }

#if QT_CONFIG(wheelevent)
  //  void QWidget::wheelEvent(QWheelEvent *event)
  void wheelEvent(QWheelEvent *event) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQDesignerPropertyEditorInterfaceCall19 cuteCall = reinterpret_cast<CuteQDesignerPropertyEditorInterfaceCall19>(taken[19]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::wheelEvent(event);
  }
#endif  // QT_CONFIG(wheelevent)

  //  void QWidget::keyPressEvent(QKeyEvent *event)
  void keyPressEvent(QKeyEvent *event) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQDesignerPropertyEditorInterfaceCall20 cuteCall = reinterpret_cast<CuteQDesignerPropertyEditorInterfaceCall20>(taken[20]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::keyPressEvent(event);
  }

  //  void QWidget::keyReleaseEvent(QKeyEvent *event)
  void keyReleaseEvent(QKeyEvent *event) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQDesignerPropertyEditorInterfaceCall21 cuteCall = reinterpret_cast<CuteQDesignerPropertyEditorInterfaceCall21>(taken[21]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::keyReleaseEvent(event);
  }

  //  void QWidget::focusInEvent(QFocusEvent *event)
  void focusInEvent(QFocusEvent *event) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQDesignerPropertyEditorInterfaceCall22 cuteCall = reinterpret_cast<CuteQDesignerPropertyEditorInterfaceCall22>(taken[22]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusInEvent(event);
  }

  //  void QWidget::focusOutEvent(QFocusEvent *event)
  void focusOutEvent(QFocusEvent *event) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQDesignerPropertyEditorInterfaceCall23 cuteCall = reinterpret_cast<CuteQDesignerPropertyEditorInterfaceCall23>(taken[23]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusOutEvent(event);
  }

  //  void QWidget::enterEvent(QEnterEvent *event)
  void enterEvent(QEnterEvent *event) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQDesignerPropertyEditorInterfaceCall24 cuteCall = reinterpret_cast<CuteQDesignerPropertyEditorInterfaceCall24>(taken[24]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::enterEvent(event);
  }

  //  void QWidget::leaveEvent(QEvent *event)
  void leaveEvent(QEvent *event) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQDesignerPropertyEditorInterfaceCall25 cuteCall = reinterpret_cast<CuteQDesignerPropertyEditorInterfaceCall25>(taken[25]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::leaveEvent(event);
  }

  //  void QWidget::paintEvent(QPaintEvent *event)
  void paintEvent(QPaintEvent *event) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQDesignerPropertyEditorInterfaceCall26 cuteCall = reinterpret_cast<CuteQDesignerPropertyEditorInterfaceCall26>(taken[26]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::paintEvent(event);
  }

  //  void QWidget::moveEvent(QMoveEvent *event)
  void moveEvent(QMoveEvent *event) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQDesignerPropertyEditorInterfaceCall27 cuteCall = reinterpret_cast<CuteQDesignerPropertyEditorInterfaceCall27>(taken[27]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::moveEvent(event);
  }

  //  void QWidget::resizeEvent(QResizeEvent *event)
  void resizeEvent(QResizeEvent *event) override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQDesignerPropertyEditorInterfaceCall28 cuteCall = reinterpret_cast<CuteQDesignerPropertyEditorInterfaceCall28>(taken[28]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::resizeEvent(event);
  }

  //  void QWidget::closeEvent(QCloseEvent *event)
  void closeEvent(QCloseEvent *event) override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQDesignerPropertyEditorInterfaceCall29 cuteCall = reinterpret_cast<CuteQDesignerPropertyEditorInterfaceCall29>(taken[29]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::closeEvent(event);
  }

#if !defined(QT_NO_CONTEXTMENU)
  //  void QWidget::contextMenuEvent(QContextMenuEvent *event)
  void contextMenuEvent(QContextMenuEvent *event) override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQDesignerPropertyEditorInterfaceCall30 cuteCall = reinterpret_cast<CuteQDesignerPropertyEditorInterfaceCall30>(taken[30]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::contextMenuEvent(event);
  }
#endif  // !defined(QT_NO_CONTEXTMENU)

#if QT_CONFIG(tabletevent)
  //  void QWidget::tabletEvent(QTabletEvent *event)
  void tabletEvent(QTabletEvent *event) override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQDesignerPropertyEditorInterfaceCall31 cuteCall = reinterpret_cast<CuteQDesignerPropertyEditorInterfaceCall31>(taken[31]);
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
      CuteQDesignerPropertyEditorInterfaceCall32 cuteCall = reinterpret_cast<CuteQDesignerPropertyEditorInterfaceCall32>(taken[32]);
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
      CuteQDesignerPropertyEditorInterfaceCall33 cuteCall = reinterpret_cast<CuteQDesignerPropertyEditorInterfaceCall33>(taken[33]);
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
      CuteQDesignerPropertyEditorInterfaceCall34 cuteCall = reinterpret_cast<CuteQDesignerPropertyEditorInterfaceCall34>(taken[34]);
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
      CuteQDesignerPropertyEditorInterfaceCall35 cuteCall = reinterpret_cast<CuteQDesignerPropertyEditorInterfaceCall35>(taken[35]);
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
      CuteQDesignerPropertyEditorInterfaceCall36 cuteCall = reinterpret_cast<CuteQDesignerPropertyEditorInterfaceCall36>(taken[36]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dropEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

  //  void QWidget::showEvent(QShowEvent *event)
  void showEvent(QShowEvent *event) override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQDesignerPropertyEditorInterfaceCall37 cuteCall = reinterpret_cast<CuteQDesignerPropertyEditorInterfaceCall37>(taken[37]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::showEvent(event);
  }

  //  void QWidget::hideEvent(QHideEvent *event)
  void hideEvent(QHideEvent *event) override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQDesignerPropertyEditorInterfaceCall38 cuteCall = reinterpret_cast<CuteQDesignerPropertyEditorInterfaceCall38>(taken[38]);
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
      CuteQDesignerPropertyEditorInterfaceCall39 cuteCall = reinterpret_cast<CuteQDesignerPropertyEditorInterfaceCall39>(taken[39]);
      bool cuteGiven = cuteCall(this, &eventType, message, result, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::nativeEvent(eventType, message, result);
  }

  //  void QWidget::changeEvent(QEvent *a0)
  void changeEvent(QEvent *a0) override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQDesignerPropertyEditorInterfaceCall40 cuteCall = reinterpret_cast<CuteQDesignerPropertyEditorInterfaceCall40>(taken[40]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::changeEvent(a0);
  }

  //  int QWidget::metric(PaintDeviceMetric a0) const
  int metric(QPaintDevice::PaintDeviceMetric a0) const override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQDesignerPropertyEditorInterfaceCall41 cuteCall = reinterpret_cast<CuteQDesignerPropertyEditorInterfaceCall41>(taken[41]);
      int cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::metric(a0);
  }

  //  void QWidget::initPainter(QPainter *painter) const
  void initPainter(QPainter *painter) const override {
    if (taken[42]) {
      int cuteHandled = 0;
      CuteQDesignerPropertyEditorInterfaceCall42 cuteCall = reinterpret_cast<CuteQDesignerPropertyEditorInterfaceCall42>(taken[42]);
      cuteCall(this, painter, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::initPainter(painter);
  }

  //  QPaintDevice *QWidget::redirected(QPoint *offset) const
  QPaintDevice *redirected(QPoint *offset) const override {
    if (taken[43]) {
      int cuteHandled = 0;
      CuteQDesignerPropertyEditorInterfaceCall43 cuteCall = reinterpret_cast<CuteQDesignerPropertyEditorInterfaceCall43>(taken[43]);
      void * cuteGiven = cuteCall(this, offset, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintDevice *>(cuteGiven);
    }
    return QWidget::redirected(offset);
  }

  //  QPainter *QWidget::sharedPainter() const
  QPainter *sharedPainter() const override {
    if (taken[44]) {
      int cuteHandled = 0;
      CuteQDesignerPropertyEditorInterfaceCall44 cuteCall = reinterpret_cast<CuteQDesignerPropertyEditorInterfaceCall44>(taken[44]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPainter *>(cuteGiven);
    }
    return QWidget::sharedPainter();
  }

  //  void QWidget::inputMethodEvent(QInputMethodEvent *a0)
  void inputMethodEvent(QInputMethodEvent *a0) override {
    if (taken[45]) {
      int cuteHandled = 0;
      CuteQDesignerPropertyEditorInterfaceCall45 cuteCall = reinterpret_cast<CuteQDesignerPropertyEditorInterfaceCall45>(taken[45]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::inputMethodEvent(a0);
  }

  //  QVariant QWidget::inputMethodQuery(Qt::InputMethodQuery a0) const
  QVariant inputMethodQuery(Qt::InputMethodQuery a0) const override {
    if (taken[46]) {
      int cuteHandled = 0;
      CuteQDesignerPropertyEditorInterfaceCall46 cuteCall = reinterpret_cast<CuteQDesignerPropertyEditorInterfaceCall46>(taken[46]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::inputMethodQuery(a0);
  }

  //  bool QWidget::focusNextPrevChild(bool next)
  bool focusNextPrevChild(bool next) override {
    if (taken[47]) {
      int cuteHandled = 0;
      CuteQDesignerPropertyEditorInterfaceCall47 cuteCall = reinterpret_cast<CuteQDesignerPropertyEditorInterfaceCall47>(taken[47]);
      bool cuteGiven = cuteCall(this, next, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::focusNextPrevChild(next);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[48]) {
      int cuteHandled = 0;
      CuteQDesignerPropertyEditorInterfaceCall48 cuteCall = reinterpret_cast<CuteQDesignerPropertyEditorInterfaceCall48>(taken[48]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[49]) {
      int cuteHandled = 0;
      CuteQDesignerPropertyEditorInterfaceCall49 cuteCall = reinterpret_cast<CuteQDesignerPropertyEditorInterfaceCall49>(taken[49]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[50]) {
      int cuteHandled = 0;
      CuteQDesignerPropertyEditorInterfaceCall50 cuteCall = reinterpret_cast<CuteQDesignerPropertyEditorInterfaceCall50>(taken[50]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[51]) {
      int cuteHandled = 0;
      CuteQDesignerPropertyEditorInterfaceCall51 cuteCall = reinterpret_cast<CuteQDesignerPropertyEditorInterfaceCall51>(taken[51]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[52]) {
      int cuteHandled = 0;
      CuteQDesignerPropertyEditorInterfaceCall52 cuteCall = reinterpret_cast<CuteQDesignerPropertyEditorInterfaceCall52>(taken[52]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[53]) {
      int cuteHandled = 0;
      CuteQDesignerPropertyEditorInterfaceCall53 cuteCall = reinterpret_cast<CuteQDesignerPropertyEditorInterfaceCall53>(taken[53]);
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
    return cuteClassMeta ? cuteClassMeta : QDesignerPropertyEditorInterface::metaObject();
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
    return QDesignerPropertyEditorInterface::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QDesignerPropertyEditorInterface::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK32QDesignerPropertyEditorInterface10metaObjectEv(
    const QDesignerPropertyEditorInterface *self) {
  return self->metaObject();
}

//  void *QDesignerPropertyEditorInterface::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN32QDesignerPropertyEditorInterface11qt_metacastEPKc(
    QDesignerPropertyEditorInterface *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QDesignerPropertyEditorInterface::qt_metacall(QMetaObject::Call a0,
//      int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN32QDesignerPropertyEditorInterface11qt_metacallEN11QMetaObject4CallEiPPv(
    QDesignerPropertyEditorInterface *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QDesignerPropertyEditorInterface::tr(const char *s, const char
//      *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN32QDesignerPropertyEditorInterface2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QDesignerPropertyEditorInterface::tr(s, c, n));
}

//  QDesignerPropertyEditorInterface::QDesignerPropertyEditorInterface(QWidge
//      t *parent, Qt::WindowFlags flags)
extern "C" Q_DECL_EXPORT
QDesignerPropertyEditorInterface *ritual_ZN32QDesignerPropertyEditorInterfaceC1EP7QWidget6QFlagsIN2Qt10WindowTypeEE(
    QWidget *parent,
    int flags) {
  return new CuteQDesignerPropertyEditorInterface(
      parent,
      QFlags<Qt::WindowType>::fromInt(flags));
}

//  QDesignerPropertyEditorInterface::~QDesignerPropertyEditorInterface()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QDesignerPropertyEditorInterfaceD1Ev(
    QDesignerPropertyEditorInterface *self) {
  delete self;
}

//  QDesignerFormEditorInterface *QDesignerPropertyEditorInterface::core()
//      const
extern "C" Q_DECL_EXPORT
QDesignerFormEditorInterface *ritual_ZNK32QDesignerPropertyEditorInterface4coreEv(
    const QDesignerPropertyEditorInterface *self) {
  return self->core();
}

//  bool QDesignerPropertyEditorInterface::isReadOnly() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK32QDesignerPropertyEditorInterface10isReadOnlyEv(
    const QDesignerPropertyEditorInterface *self) {
  return self->isReadOnly();
}

//  QObject *QDesignerPropertyEditorInterface::object() const
extern "C" Q_DECL_EXPORT
QObject *ritual_ZNK32QDesignerPropertyEditorInterface6objectEv(
    const QDesignerPropertyEditorInterface *self) {
  return self->object();
}

//  QString QDesignerPropertyEditorInterface::currentPropertyName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK32QDesignerPropertyEditorInterface19currentPropertyNameEv(
    const QDesignerPropertyEditorInterface *self) {
  return new QString(self->currentPropertyName());
}

//  void QDesignerPropertyEditorInterface::propertyChanged(const QString
//      &name, const QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN32QDesignerPropertyEditorInterface15propertyChangedERK7QStringRK8QVariant(
    QDesignerPropertyEditorInterface *self,
    const QString *name,
    const QVariant *value) {
  self->propertyChanged(*name, *value);
}

//  void QDesignerPropertyEditorInterface::setObject(QObject *object)
extern "C" Q_DECL_EXPORT
void ritual_ZN32QDesignerPropertyEditorInterface9setObjectEP7QObject(
    QDesignerPropertyEditorInterface *self,
    QObject *object) {
  self->setObject(object);
}

//  void QDesignerPropertyEditorInterface::setPropertyValue(const QString
//      &name, const QVariant &value, bool changed)
extern "C" Q_DECL_EXPORT
void ritual_ZN32QDesignerPropertyEditorInterface16setPropertyValueERK7QStringRK8QVariantb(
    QDesignerPropertyEditorInterface *self,
    const QString *name,
    const QVariant *value,
    bool changed) {
  self->setPropertyValue(*name, *value, changed);
}

//  void QDesignerPropertyEditorInterface::setReadOnly(bool readOnly)
extern "C" Q_DECL_EXPORT
void ritual_ZN32QDesignerPropertyEditorInterface11setReadOnlyEb(
    QDesignerPropertyEditorInterface *self,
    bool readOnly) {
  self->setReadOnly(readOnly);
}

//  a Python function taken by a CuteQDesignerPropertyEditorInterface, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QDesignerPropertyEditorInterface(
    QDesignerPropertyEditorInterface *self,
    const char *key,
    void *call) {
  return static_cast<CuteQDesignerPropertyEditorInterface *>(self)->take(key, call);
}

//  the method list moc wrote for QDesignerPropertyEditorInterface, for the
//      extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QDesignerPropertyEditorInterface() {
  return &QDesignerPropertyEditorInterface::staticMetaObject;
}

//  QDesignerFormEditorInterface *QDesignerPropertyEditorInterface::core()
//      const
extern "C" Q_DECL_EXPORT
QDesignerFormEditorInterface *ritual_own_ZNK32QDesignerPropertyEditorInterface4coreEv(
    const QDesignerPropertyEditorInterface *self) {
  return self->QDesignerPropertyEditorInterface::core();
}
