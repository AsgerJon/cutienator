//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qcombobox.h, Qt 6.12.0. Changes made here are lost, save
//  'CuteLabelByStyle', written by hand on 2026-12-23, and kept by hand;
//  see bin/dev_tooling/by_hand.txt.
#include <QtGui/qtguiglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
#include <QtWidgets/qcombobox.h>
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtCore/qsize.h>
#include <QtCore/qabstractitemmodel.h>
#include <QtGui/qicon.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <QtWidgets/qabstractitemdelegate.h>
#include <cstring>

//  Only a class built on QComboBox may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQComboBox : QComboBox {
  using QComboBox::focusInEvent;
  using QComboBox::focusOutEvent;
  using QComboBox::changeEvent;
  using QComboBox::resizeEvent;
  using QComboBox::paintEvent;
  using QComboBox::showEvent;
  using QComboBox::hideEvent;
  using QComboBox::mousePressEvent;
  using QComboBox::mouseReleaseEvent;
  using QComboBox::keyPressEvent;
  using QComboBox::keyReleaseEvent;
  using QComboBox::wheelEvent;
  using QComboBox::contextMenuEvent;
  using QComboBox::inputMethodEvent;
  using QComboBox::initStyleOption;
};

//  Has the style draw and measure the label of a combo box, for as long as
//  this is there, where the program asked for 'UseDelegate' and no item is
//  the current one. The delegate Qt gives a combo box in most styles asks the
//  model of the index it is handed, and an index of nothing has none: the
//  program ended as such a box was shown before it had items. A delegate of
//  the program's own is handed the index as before. By hand on 2026-12-23
//  (the ledger's P247).
namespace {
class CuteLabelByStyle {
public:
  explicit CuteLabelByStyle(const QComboBox *box)
      : box(const_cast<QComboBox *>(box)) {
    isOn = box->labelDrawingMode() ==
               QComboBox::LabelDrawingMode::UseDelegate &&
           box->currentIndex() < 0 && box->itemDelegate() &&
           box->itemDelegate()->inherits("QComboMenuDelegate");
    if (isOn) draw(QComboBox::LabelDrawingMode::UseStyle);
  }
  ~CuteLabelByStyle() {
    if (isOn) draw(QComboBox::LabelDrawingMode::UseDelegate);
  }
  CuteLabelByStyle(const CuteLabelByStyle &) = delete;
  CuteLabelByStyle &operator=(const CuteLabelByStyle &) = delete;

private:
  //  Qt has the box painted anew at each change, and this runs in the middle
  //  of a painting: it is told not to for that long.
  void draw(QComboBox::LabelDrawingMode mode) {
    const bool was = box->testAttribute(Qt::WA_UpdatesDisabled);
    box->setAttribute(Qt::WA_UpdatesDisabled, true);
    box->setLabelDrawingMode(mode);
    box->setAttribute(Qt::WA_UpdatesDisabled, was);
  }

  QComboBox *box;
  bool isOn;
};
}  // namespace

//  A QComboBox that Python can take functions over in. Every QComboBox
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(combobox)
typedef void (*CuteQComboBoxCall0)(const void *, QAbstractItemModel *, int *);
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
typedef const QSize * (*CuteQComboBoxCall1)(const void *, int *);
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
typedef const QSize * (*CuteQComboBoxCall2)(const void *, int *);
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
typedef void (*CuteQComboBoxCall3)(const void *, int *);
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
typedef void (*CuteQComboBoxCall4)(const void *, int *);
#endif  // QT_CONFIG(combobox)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(combobox)
typedef bool (*CuteQComboBoxCall5)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(combobox)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(combobox)
typedef const QVariant * (*CuteQComboBoxCall6)(const void *, int, int *);
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
typedef void (*CuteQComboBoxCall7)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
typedef void (*CuteQComboBoxCall8)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
typedef void (*CuteQComboBoxCall9)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
typedef void (*CuteQComboBoxCall10)(const void *, QResizeEvent *, int *);
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
typedef void (*CuteQComboBoxCall11)(const void *, QPaintEvent *, int *);
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
typedef void (*CuteQComboBoxCall12)(const void *, QShowEvent *, int *);
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
typedef void (*CuteQComboBoxCall13)(const void *, QHideEvent *, int *);
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
typedef void (*CuteQComboBoxCall14)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
typedef void (*CuteQComboBoxCall15)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
typedef void (*CuteQComboBoxCall16)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
typedef void (*CuteQComboBoxCall17)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(wheelevent)
#if QT_CONFIG(combobox)
typedef void (*CuteQComboBoxCall18)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(wheelevent)
#if !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(combobox)
typedef void (*CuteQComboBoxCall19)(const void *, QContextMenuEvent *, int *);
#endif  // QT_CONFIG(combobox)
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(combobox)
typedef void (*CuteQComboBoxCall20)(const void *, QInputMethodEvent *, int *);
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
typedef void (*CuteQComboBoxCall21)(const void *, QStyleOptionComboBox *, int *);
#endif  // QT_CONFIG(combobox)
typedef int (*CuteQComboBoxCall22)(const void *, int *);
typedef void (*CuteQComboBoxCall23)(const void *, bool, int *);
typedef int (*CuteQComboBoxCall24)(const void *, int, int *);
typedef bool (*CuteQComboBoxCall25)(const void *, int *);
typedef void * (*CuteQComboBoxCall26)(const void *, int *);
typedef void (*CuteQComboBoxCall27)(const void *, QMouseEvent *, int *);
typedef void (*CuteQComboBoxCall28)(const void *, QMouseEvent *, int *);
typedef void (*CuteQComboBoxCall29)(const void *, QEnterEvent *, int *);
typedef void (*CuteQComboBoxCall30)(const void *, QEvent *, int *);
typedef void (*CuteQComboBoxCall31)(const void *, QMoveEvent *, int *);
typedef void (*CuteQComboBoxCall32)(const void *, QCloseEvent *, int *);
#if QT_CONFIG(tabletevent)
typedef void (*CuteQComboBoxCall33)(const void *, QTabletEvent *, int *);
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
typedef void (*CuteQComboBoxCall34)(const void *, QActionEvent *, int *);
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQComboBoxCall35)(const void *, QDragEnterEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQComboBoxCall36)(const void *, QDragMoveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQComboBoxCall37)(const void *, QDragLeaveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQComboBoxCall38)(const void *, QDropEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
typedef bool (*CuteQComboBoxCall39)(const void *, const QByteArray *, void *, qintptr *, int *);
typedef int (*CuteQComboBoxCall40)(const void *, int, int *);
typedef void (*CuteQComboBoxCall41)(const void *, QPainter *, int *);
typedef void * (*CuteQComboBoxCall42)(const void *, QPoint *, int *);
typedef void * (*CuteQComboBoxCall43)(const void *, int *);
typedef bool (*CuteQComboBoxCall44)(const void *, bool, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQComboBoxCall45)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQComboBoxCall46)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQComboBoxCall47)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQComboBoxCall48)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQComboBoxCall49)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQComboBoxCall50)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQComboBox : public QComboBox {
public:
  using QComboBox::QComboBox;
  void *taken[51] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZN9QComboBox8setModelEP18QAbstractItemModel")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZNK7QWidget8sizeHintEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZNK7QWidget15minimumSizeHintEv")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZN9QComboBox9showPopupEv")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZN9QComboBox9hidePopupEv")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZNK7QWidget16inputMethodQueryEN2Qt16InputMethodQueryE")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZN7QWidget12focusInEventEP11QFocusEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZN7QWidget13focusOutEventEP11QFocusEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZN7QWidget11changeEventEP6QEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZN7QWidget11resizeEventEP12QResizeEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZN7QWidget10paintEventEP11QPaintEvent")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZN7QWidget9showEventEP10QShowEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZN7QWidget9hideEventEP10QHideEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZN7QWidget15mousePressEventEP11QMouseEvent")) {
      taken[14] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZN7QWidget17mouseReleaseEventEP11QMouseEvent")) {
      taken[15] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZN7QWidget13keyPressEventEP9QKeyEvent")) {
      taken[16] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZN7QWidget15keyReleaseEventEP9QKeyEvent")) {
      taken[17] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(wheelevent)
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZN7QWidget10wheelEventEP11QWheelEvent")) {
      taken[18] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(wheelevent)
#if !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZN7QWidget16contextMenuEventEP17QContextMenuEvent")) {
      taken[19] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZN7QWidget16inputMethodEventEP17QInputMethodEvent")) {
      taken[20] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
#if QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZNK9QComboBox15initStyleOptionEP20QStyleOptionComboBox")) {
      taken[21] = call;
      return true;
    }
#endif  // QT_CONFIG(combobox)
    if (!std::strcmp(key, "_ZNK12QPaintDevice7devTypeEv")) {
      taken[22] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10setVisibleEb")) {
      taken[23] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget14heightForWidthEi")) {
      taken[24] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget17hasHeightForWidthEv")) {
      taken[25] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11paintEngineEv")) {
      taken[26] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget21mouseDoubleClickEventEP11QMouseEvent")) {
      taken[27] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget14mouseMoveEventEP11QMouseEvent")) {
      taken[28] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10enterEventEP11QEnterEvent")) {
      taken[29] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10leaveEventEP6QEvent")) {
      taken[30] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget9moveEventEP10QMoveEvent")) {
      taken[31] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10closeEventEP11QCloseEvent")) {
      taken[32] = call;
      return true;
    }
#if QT_CONFIG(tabletevent)
    if (!std::strcmp(key, "_ZN7QWidget11tabletEventEP12QTabletEvent")) {
      taken[33] = call;
      return true;
    }
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
    if (!std::strcmp(key, "_ZN7QWidget11actionEventEP12QActionEvent")) {
      taken[34] = call;
      return true;
    }
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget14dragEnterEventEP15QDragEnterEvent")) {
      taken[35] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget13dragMoveEventEP14QDragMoveEvent")) {
      taken[36] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget14dragLeaveEventEP15QDragLeaveEvent")) {
      taken[37] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget9dropEventEP10QDropEvent")) {
      taken[38] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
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

#if QT_CONFIG(combobox)
  //  void QComboBox::setModel(QAbstractItemModel *model)
  void setModel(QAbstractItemModel *model) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQComboBoxCall0 cuteCall = reinterpret_cast<CuteQComboBoxCall0>(taken[0]);
      cuteCall(this, model, &cuteHandled);
      if (cuteHandled) return;
    }
    QComboBox::setModel(model);
  }
#endif  // QT_CONFIG(combobox)

#if QT_CONFIG(combobox)
  //  QSize QComboBox::sizeHint() const
  QSize sizeHint() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQComboBoxCall1 cuteCall = reinterpret_cast<CuteQComboBoxCall1>(taken[1]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    const CuteLabelByStyle label(this);
    return QComboBox::sizeHint();
  }
#endif  // QT_CONFIG(combobox)

#if QT_CONFIG(combobox)
  //  QSize QComboBox::minimumSizeHint() const
  QSize minimumSizeHint() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQComboBoxCall2 cuteCall = reinterpret_cast<CuteQComboBoxCall2>(taken[2]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    const CuteLabelByStyle label(this);
    return QComboBox::minimumSizeHint();
  }
#endif  // QT_CONFIG(combobox)

#if QT_CONFIG(combobox)
  //  void QComboBox::showPopup()
  void showPopup() override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQComboBoxCall3 cuteCall = reinterpret_cast<CuteQComboBoxCall3>(taken[3]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QComboBox::showPopup();
  }
#endif  // QT_CONFIG(combobox)

#if QT_CONFIG(combobox)
  //  void QComboBox::hidePopup()
  void hidePopup() override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQComboBoxCall4 cuteCall = reinterpret_cast<CuteQComboBoxCall4>(taken[4]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QComboBox::hidePopup();
  }
#endif  // QT_CONFIG(combobox)

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(combobox)
  //  bool QComboBox::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQComboBoxCall5 cuteCall = reinterpret_cast<CuteQComboBoxCall5>(taken[5]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QComboBox::event(event);
  }
#endif  // QT_CONFIG(combobox)
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(combobox)
  //  QVariant QComboBox::inputMethodQuery(Qt::InputMethodQuery a0) const
  QVariant inputMethodQuery(Qt::InputMethodQuery a0) const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQComboBoxCall6 cuteCall = reinterpret_cast<CuteQComboBoxCall6>(taken[6]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QComboBox::inputMethodQuery(a0);
  }
#endif  // QT_CONFIG(combobox)

#if QT_CONFIG(combobox)
  //  void QComboBox::focusInEvent(QFocusEvent *e)
  void focusInEvent(QFocusEvent *e) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQComboBoxCall7 cuteCall = reinterpret_cast<CuteQComboBoxCall7>(taken[7]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QComboBox::focusInEvent(e);
  }
#endif  // QT_CONFIG(combobox)

#if QT_CONFIG(combobox)
  //  void QComboBox::focusOutEvent(QFocusEvent *e)
  void focusOutEvent(QFocusEvent *e) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQComboBoxCall8 cuteCall = reinterpret_cast<CuteQComboBoxCall8>(taken[8]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QComboBox::focusOutEvent(e);
  }
#endif  // QT_CONFIG(combobox)

#if QT_CONFIG(combobox)
  //  void QComboBox::changeEvent(QEvent *e)
  void changeEvent(QEvent *e) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQComboBoxCall9 cuteCall = reinterpret_cast<CuteQComboBoxCall9>(taken[9]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QComboBox::changeEvent(e);
  }
#endif  // QT_CONFIG(combobox)

#if QT_CONFIG(combobox)
  //  void QComboBox::resizeEvent(QResizeEvent *e)
  void resizeEvent(QResizeEvent *e) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQComboBoxCall10 cuteCall = reinterpret_cast<CuteQComboBoxCall10>(taken[10]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QComboBox::resizeEvent(e);
  }
#endif  // QT_CONFIG(combobox)

#if QT_CONFIG(combobox)
  //  void QComboBox::paintEvent(QPaintEvent *e)
  void paintEvent(QPaintEvent *e) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQComboBoxCall11 cuteCall = reinterpret_cast<CuteQComboBoxCall11>(taken[11]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    const CuteLabelByStyle label(this);
    QComboBox::paintEvent(e);
  }
#endif  // QT_CONFIG(combobox)

#if QT_CONFIG(combobox)
  //  void QComboBox::showEvent(QShowEvent *e)
  void showEvent(QShowEvent *e) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQComboBoxCall12 cuteCall = reinterpret_cast<CuteQComboBoxCall12>(taken[12]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QComboBox::showEvent(e);
  }
#endif  // QT_CONFIG(combobox)

#if QT_CONFIG(combobox)
  //  void QComboBox::hideEvent(QHideEvent *e)
  void hideEvent(QHideEvent *e) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQComboBoxCall13 cuteCall = reinterpret_cast<CuteQComboBoxCall13>(taken[13]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QComboBox::hideEvent(e);
  }
#endif  // QT_CONFIG(combobox)

#if QT_CONFIG(combobox)
  //  void QComboBox::mousePressEvent(QMouseEvent *e)
  void mousePressEvent(QMouseEvent *e) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQComboBoxCall14 cuteCall = reinterpret_cast<CuteQComboBoxCall14>(taken[14]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QComboBox::mousePressEvent(e);
  }
#endif  // QT_CONFIG(combobox)

#if QT_CONFIG(combobox)
  //  void QComboBox::mouseReleaseEvent(QMouseEvent *e)
  void mouseReleaseEvent(QMouseEvent *e) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQComboBoxCall15 cuteCall = reinterpret_cast<CuteQComboBoxCall15>(taken[15]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QComboBox::mouseReleaseEvent(e);
  }
#endif  // QT_CONFIG(combobox)

#if QT_CONFIG(combobox)
  //  void QComboBox::keyPressEvent(QKeyEvent *e)
  void keyPressEvent(QKeyEvent *e) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQComboBoxCall16 cuteCall = reinterpret_cast<CuteQComboBoxCall16>(taken[16]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QComboBox::keyPressEvent(e);
  }
#endif  // QT_CONFIG(combobox)

#if QT_CONFIG(combobox)
  //  void QComboBox::keyReleaseEvent(QKeyEvent *e)
  void keyReleaseEvent(QKeyEvent *e) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQComboBoxCall17 cuteCall = reinterpret_cast<CuteQComboBoxCall17>(taken[17]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QComboBox::keyReleaseEvent(e);
  }
#endif  // QT_CONFIG(combobox)

#if QT_CONFIG(wheelevent)
#if QT_CONFIG(combobox)
  //  void QComboBox::wheelEvent(QWheelEvent *e)
  void wheelEvent(QWheelEvent *e) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQComboBoxCall18 cuteCall = reinterpret_cast<CuteQComboBoxCall18>(taken[18]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QComboBox::wheelEvent(e);
  }
#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(wheelevent)

#if !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(combobox)
  //  void QComboBox::contextMenuEvent(QContextMenuEvent *e)
  void contextMenuEvent(QContextMenuEvent *e) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQComboBoxCall19 cuteCall = reinterpret_cast<CuteQComboBoxCall19>(taken[19]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QComboBox::contextMenuEvent(e);
  }
#endif  // QT_CONFIG(combobox)
#endif  // !defined(QT_NO_CONTEXTMENU)

#if QT_CONFIG(combobox)
  //  void QComboBox::inputMethodEvent(QInputMethodEvent *a0)
  void inputMethodEvent(QInputMethodEvent *a0) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQComboBoxCall20 cuteCall = reinterpret_cast<CuteQComboBoxCall20>(taken[20]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QComboBox::inputMethodEvent(a0);
  }
#endif  // QT_CONFIG(combobox)

#if QT_CONFIG(combobox)
  //  void QComboBox::initStyleOption(QStyleOptionComboBox *option) const
  void initStyleOption(QStyleOptionComboBox *option) const override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQComboBoxCall21 cuteCall = reinterpret_cast<CuteQComboBoxCall21>(taken[21]);
      cuteCall(this, option, &cuteHandled);
      if (cuteHandled) return;
    }
    QComboBox::initStyleOption(option);
  }
#endif  // QT_CONFIG(combobox)

  //  int QWidget::devType() const
  int devType() const override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQComboBoxCall22 cuteCall = reinterpret_cast<CuteQComboBoxCall22>(taken[22]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::devType();
  }

  //  void QWidget::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQComboBoxCall23 cuteCall = reinterpret_cast<CuteQComboBoxCall23>(taken[23]);
      cuteCall(this, visible, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::setVisible(visible);
  }

  //  int QWidget::heightForWidth(int a0) const
  int heightForWidth(int a0) const override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQComboBoxCall24 cuteCall = reinterpret_cast<CuteQComboBoxCall24>(taken[24]);
      int cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::heightForWidth(a0);
  }

  //  bool QWidget::hasHeightForWidth() const
  bool hasHeightForWidth() const override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQComboBoxCall25 cuteCall = reinterpret_cast<CuteQComboBoxCall25>(taken[25]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::hasHeightForWidth();
  }

  //  QPaintEngine *QWidget::paintEngine() const
  QPaintEngine *paintEngine() const override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQComboBoxCall26 cuteCall = reinterpret_cast<CuteQComboBoxCall26>(taken[26]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintEngine *>(cuteGiven);
    }
    return QWidget::paintEngine();
  }

  //  void QWidget::mouseDoubleClickEvent(QMouseEvent *event)
  void mouseDoubleClickEvent(QMouseEvent *event) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQComboBoxCall27 cuteCall = reinterpret_cast<CuteQComboBoxCall27>(taken[27]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseDoubleClickEvent(event);
  }

  //  void QWidget::mouseMoveEvent(QMouseEvent *event)
  void mouseMoveEvent(QMouseEvent *event) override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQComboBoxCall28 cuteCall = reinterpret_cast<CuteQComboBoxCall28>(taken[28]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseMoveEvent(event);
  }

  //  void QWidget::enterEvent(QEnterEvent *event)
  void enterEvent(QEnterEvent *event) override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQComboBoxCall29 cuteCall = reinterpret_cast<CuteQComboBoxCall29>(taken[29]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::enterEvent(event);
  }

  //  void QWidget::leaveEvent(QEvent *event)
  void leaveEvent(QEvent *event) override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQComboBoxCall30 cuteCall = reinterpret_cast<CuteQComboBoxCall30>(taken[30]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::leaveEvent(event);
  }

  //  void QWidget::moveEvent(QMoveEvent *event)
  void moveEvent(QMoveEvent *event) override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQComboBoxCall31 cuteCall = reinterpret_cast<CuteQComboBoxCall31>(taken[31]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::moveEvent(event);
  }

  //  void QWidget::closeEvent(QCloseEvent *event)
  void closeEvent(QCloseEvent *event) override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQComboBoxCall32 cuteCall = reinterpret_cast<CuteQComboBoxCall32>(taken[32]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::closeEvent(event);
  }

#if QT_CONFIG(tabletevent)
  //  void QWidget::tabletEvent(QTabletEvent *event)
  void tabletEvent(QTabletEvent *event) override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQComboBoxCall33 cuteCall = reinterpret_cast<CuteQComboBoxCall33>(taken[33]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::tabletEvent(event);
  }
#endif  // QT_CONFIG(tabletevent)

#if !defined(QT_NO_ACTION)
  //  void QWidget::actionEvent(QActionEvent *event)
  void actionEvent(QActionEvent *event) override {
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQComboBoxCall34 cuteCall = reinterpret_cast<CuteQComboBoxCall34>(taken[34]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::actionEvent(event);
  }
#endif  // !defined(QT_NO_ACTION)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragEnterEvent(QDragEnterEvent *event)
  void dragEnterEvent(QDragEnterEvent *event) override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQComboBoxCall35 cuteCall = reinterpret_cast<CuteQComboBoxCall35>(taken[35]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragEnterEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragMoveEvent(QDragMoveEvent *event)
  void dragMoveEvent(QDragMoveEvent *event) override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQComboBoxCall36 cuteCall = reinterpret_cast<CuteQComboBoxCall36>(taken[36]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragMoveEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragLeaveEvent(QDragLeaveEvent *event)
  void dragLeaveEvent(QDragLeaveEvent *event) override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQComboBoxCall37 cuteCall = reinterpret_cast<CuteQComboBoxCall37>(taken[37]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragLeaveEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dropEvent(QDropEvent *event)
  void dropEvent(QDropEvent *event) override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQComboBoxCall38 cuteCall = reinterpret_cast<CuteQComboBoxCall38>(taken[38]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dropEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

  //  bool QWidget::nativeEvent(const QByteArray &eventType, void *message,
  //      qintptr *result)
  bool nativeEvent(
      const QByteArray &eventType,
      void *message,
      qintptr *result) override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQComboBoxCall39 cuteCall = reinterpret_cast<CuteQComboBoxCall39>(taken[39]);
      bool cuteGiven = cuteCall(this, &eventType, message, result, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::nativeEvent(eventType, message, result);
  }

  //  int QWidget::metric(PaintDeviceMetric a0) const
  int metric(QPaintDevice::PaintDeviceMetric a0) const override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQComboBoxCall40 cuteCall = reinterpret_cast<CuteQComboBoxCall40>(taken[40]);
      int cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::metric(a0);
  }

  //  void QWidget::initPainter(QPainter *painter) const
  void initPainter(QPainter *painter) const override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQComboBoxCall41 cuteCall = reinterpret_cast<CuteQComboBoxCall41>(taken[41]);
      cuteCall(this, painter, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::initPainter(painter);
  }

  //  QPaintDevice *QWidget::redirected(QPoint *offset) const
  QPaintDevice *redirected(QPoint *offset) const override {
    if (taken[42]) {
      int cuteHandled = 0;
      CuteQComboBoxCall42 cuteCall = reinterpret_cast<CuteQComboBoxCall42>(taken[42]);
      void * cuteGiven = cuteCall(this, offset, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintDevice *>(cuteGiven);
    }
    return QWidget::redirected(offset);
  }

  //  QPainter *QWidget::sharedPainter() const
  QPainter *sharedPainter() const override {
    if (taken[43]) {
      int cuteHandled = 0;
      CuteQComboBoxCall43 cuteCall = reinterpret_cast<CuteQComboBoxCall43>(taken[43]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPainter *>(cuteGiven);
    }
    return QWidget::sharedPainter();
  }

  //  bool QWidget::focusNextPrevChild(bool next)
  bool focusNextPrevChild(bool next) override {
    if (taken[44]) {
      int cuteHandled = 0;
      CuteQComboBoxCall44 cuteCall = reinterpret_cast<CuteQComboBoxCall44>(taken[44]);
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
      CuteQComboBoxCall45 cuteCall = reinterpret_cast<CuteQComboBoxCall45>(taken[45]);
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
      CuteQComboBoxCall46 cuteCall = reinterpret_cast<CuteQComboBoxCall46>(taken[46]);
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
      CuteQComboBoxCall47 cuteCall = reinterpret_cast<CuteQComboBoxCall47>(taken[47]);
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
      CuteQComboBoxCall48 cuteCall = reinterpret_cast<CuteQComboBoxCall48>(taken[48]);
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
      CuteQComboBoxCall49 cuteCall = reinterpret_cast<CuteQComboBoxCall49>(taken[49]);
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
      CuteQComboBoxCall50 cuteCall = reinterpret_cast<CuteQComboBoxCall50>(taken[50]);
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
    return cuteClassMeta ? cuteClassMeta : QComboBox::metaObject();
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
    return QComboBox::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QComboBox::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK9QComboBox10metaObjectEv(
    const QComboBox *self) {
  return self->metaObject();
}

//  void *QComboBox::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN9QComboBox11qt_metacastEPKc(QComboBox *self, const char *a0) {
  return self->qt_metacast(a0);
}

//  int QComboBox::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN9QComboBox11qt_metacallEN11QMetaObject4CallEiPPv(
    QComboBox *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QComboBox::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN9QComboBox2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QComboBox::tr(s, c, n));
}

//  QComboBox::QComboBox(QWidget *parent)
extern "C" Q_DECL_EXPORT
QComboBox *ritual_ZN9QComboBoxC1EP7QWidget(QWidget *parent) {
  return new CuteQComboBox(parent);
}

//  QComboBox::~QComboBox()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBoxD1Ev(QComboBox *self) {
  delete self;
}

//  int QComboBox::maxVisibleItems() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK9QComboBox15maxVisibleItemsEv(const QComboBox *self) {
  return self->maxVisibleItems();
}

//  void QComboBox::setMaxVisibleItems(int maxItems)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBox18setMaxVisibleItemsEi(
    QComboBox *self,
    int maxItems) {
  self->setMaxVisibleItems(maxItems);
}

//  int QComboBox::count() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK9QComboBox5countEv(const QComboBox *self) {
  return self->count();
}

//  void QComboBox::setMaxCount(int max)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBox11setMaxCountEi(QComboBox *self, int max) {
  self->setMaxCount(max);
}

//  int QComboBox::maxCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK9QComboBox8maxCountEv(const QComboBox *self) {
  return self->maxCount();
}

//  bool QComboBox::duplicatesEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QComboBox17duplicatesEnabledEv(const QComboBox *self) {
  return self->duplicatesEnabled();
}

//  void QComboBox::setDuplicatesEnabled(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBox20setDuplicatesEnabledEb(
    QComboBox *self,
    bool enable) {
  self->setDuplicatesEnabled(enable);
}

//  void QComboBox::setFrame(bool a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBox8setFrameEb(QComboBox *self, bool a0) {
  self->setFrame(a0);
}

//  bool QComboBox::hasFrame() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QComboBox8hasFrameEv(const QComboBox *self) {
  return self->hasFrame();
}

//  int QComboBox::findText(const QString &text, Qt::MatchFlags flags) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK9QComboBox8findTextERK7QString6QFlagsIN2Qt9MatchFlagEE(
    const QComboBox *self,
    const QString *text,
    int flags) {
  return self->findText(*text, QFlags<Qt::MatchFlag>::fromInt(flags));
}

//  int QComboBox::findData(const QVariant &data, int role, Qt::MatchFlags
//      flags) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK9QComboBox8findDataERK8QVarianti6QFlagsIN2Qt9MatchFlagEE(
    const QComboBox *self,
    const QVariant *data,
    int role,
    int flags) {
  return self->findData(*data, role, QFlags<Qt::MatchFlag>::fromInt(flags));
}

//  InsertPolicy QComboBox::insertPolicy() const
extern "C" Q_DECL_EXPORT
QComboBox::InsertPolicy ritual_ZNK9QComboBox12insertPolicyEv(
    const QComboBox *self) {
  return self->insertPolicy();
}

//  void QComboBox::setInsertPolicy(InsertPolicy policy)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBox15setInsertPolicyENS_12InsertPolicyE(
    QComboBox *self,
    QComboBox::InsertPolicy policy) {
  self->setInsertPolicy(policy);
}

//  SizeAdjustPolicy QComboBox::sizeAdjustPolicy() const
extern "C" Q_DECL_EXPORT
QComboBox::SizeAdjustPolicy ritual_ZNK9QComboBox16sizeAdjustPolicyEv(
    const QComboBox *self) {
  return self->sizeAdjustPolicy();
}

//  void QComboBox::setSizeAdjustPolicy(SizeAdjustPolicy policy)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBox19setSizeAdjustPolicyENS_16SizeAdjustPolicyE(
    QComboBox *self,
    QComboBox::SizeAdjustPolicy policy) {
  self->setSizeAdjustPolicy(policy);
}

//  int QComboBox::minimumContentsLength() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK9QComboBox21minimumContentsLengthEv(const QComboBox *self) {
  return self->minimumContentsLength();
}

//  void QComboBox::setMinimumContentsLength(int characters)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBox24setMinimumContentsLengthEi(
    QComboBox *self,
    int characters) {
  self->setMinimumContentsLength(characters);
}

//  QSize QComboBox::iconSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK9QComboBox8iconSizeEv(const QComboBox *self) {
  return new QSize(self->iconSize());
}

//  void QComboBox::setIconSize(const QSize &size)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBox11setIconSizeERK5QSize(
    QComboBox *self,
    const QSize *size) {
  self->setIconSize(*size);
}

//  void QComboBox::setPlaceholderText(const QString &placeholderText)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBox18setPlaceholderTextERK7QString(
    QComboBox *self,
    const QString *placeholderText) {
  self->setPlaceholderText(*placeholderText);
}

//  QString QComboBox::placeholderText() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK9QComboBox15placeholderTextEv(const QComboBox *self) {
  return new QString(self->placeholderText());
}

//  bool QComboBox::isEditable() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QComboBox10isEditableEv(const QComboBox *self) {
  return self->isEditable();
}

//  void QComboBox::setEditable(bool editable)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBox11setEditableEb(QComboBox *self, bool editable) {
  self->setEditable(editable);
}

//  By hand on 2026-12-23 (the ledger's P245): a
//  box whose field goes can be written in no more.
#include <functional>
void cuteBeforeRemoval(
    QObject *object, QObject *user, std::function<bool()> call);

//  void QComboBox::setLineEdit(QLineEdit *edit)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBox11setLineEditEP9QLineEdit(
    QComboBox *self,
    QLineEdit *edit) {
  self->setLineEdit(edit);
  cuteBeforeRemoval(edit, self, [self, edit] {
    if (self->lineEdit() == edit)
      self->setEditable(false);
    return false;
  });
}

//  QLineEdit *QComboBox::lineEdit() const
extern "C" Q_DECL_EXPORT
QLineEdit *ritual_ZNK9QComboBox8lineEditEv(const QComboBox *self) {
  return self->lineEdit();
}

#if !defined(QT_NO_VALIDATOR)
//  void QComboBox::setValidator(const QValidator *v)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBox12setValidatorEPK10QValidator(
    QComboBox *self,
    const QValidator *v) {
  self->setValidator(v);
}
#endif  // !defined(QT_NO_VALIDATOR)

#if !defined(QT_NO_VALIDATOR)
//  const QValidator *QComboBox::validator() const
extern "C" Q_DECL_EXPORT
const QValidator *ritual_ZNK9QComboBox9validatorEv(const QComboBox *self) {
  return self->validator();
}
#endif  // !defined(QT_NO_VALIDATOR)

#if QT_CONFIG(completer)
//  void QComboBox::setCompleter(QCompleter *c)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBox12setCompleterEP10QCompleter(
    QComboBox *self,
    QCompleter *c) {
  self->setCompleter(c);
}
#endif  // QT_CONFIG(completer)

#if QT_CONFIG(completer)
//  QCompleter *QComboBox::completer() const
extern "C" Q_DECL_EXPORT
QCompleter *ritual_ZNK9QComboBox9completerEv(const QComboBox *self) {
  return self->completer();
}
#endif  // QT_CONFIG(completer)

//  QAbstractItemDelegate *QComboBox::itemDelegate() const
extern "C" Q_DECL_EXPORT
QAbstractItemDelegate *ritual_ZNK9QComboBox12itemDelegateEv(
    const QComboBox *self) {
  return self->itemDelegate();
}

//  void QComboBox::setItemDelegate(QAbstractItemDelegate *delegate)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBox15setItemDelegateEP21QAbstractItemDelegate(
    QComboBox *self,
    QAbstractItemDelegate *delegate) {
  self->setItemDelegate(delegate);
}

//  QAbstractItemModel *QComboBox::model() const
extern "C" Q_DECL_EXPORT
QAbstractItemModel *ritual_ZNK9QComboBox5modelEv(const QComboBox *self) {
  return self->model();
}

//  void QComboBox::setModel(QAbstractItemModel *model)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBox8setModelEP18QAbstractItemModel(
    QComboBox *self,
    QAbstractItemModel *model) {
  self->setModel(model);
}

//  QModelIndex QComboBox::rootModelIndex() const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK9QComboBox14rootModelIndexEv(const QComboBox *self) {
  return new QModelIndex(self->rootModelIndex());
}

//  void QComboBox::setRootModelIndex(const QModelIndex &index)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBox17setRootModelIndexERK11QModelIndex(
    QComboBox *self,
    const QModelIndex *index) {
  self->setRootModelIndex(*index);
}

//  int QComboBox::modelColumn() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK9QComboBox11modelColumnEv(const QComboBox *self) {
  return self->modelColumn();
}

//  void QComboBox::setModelColumn(int visibleColumn)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBox14setModelColumnEi(
    QComboBox *self,
    int visibleColumn) {
  self->setModelColumn(visibleColumn);
}

//  LabelDrawingMode QComboBox::labelDrawingMode() const
extern "C" Q_DECL_EXPORT
QComboBox::LabelDrawingMode ritual_ZNK9QComboBox16labelDrawingModeEv(
    const QComboBox *self) {
  return self->labelDrawingMode();
}

//  void QComboBox::setLabelDrawingMode(LabelDrawingMode labelDrawing)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBox19setLabelDrawingModeENS_16LabelDrawingModeE(
    QComboBox *self,
    QComboBox::LabelDrawingMode labelDrawing) {
  self->setLabelDrawingMode(labelDrawing);
}

//  int QComboBox::currentIndex() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK9QComboBox12currentIndexEv(const QComboBox *self) {
  return self->currentIndex();
}

//  QString QComboBox::currentText() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK9QComboBox11currentTextEv(const QComboBox *self) {
  return new QString(self->currentText());
}

//  QVariant QComboBox::currentData(int role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK9QComboBox11currentDataEi(
    const QComboBox *self,
    int role) {
  return new QVariant(self->currentData(role));
}

//  QString QComboBox::itemText(int index) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK9QComboBox8itemTextEi(const QComboBox *self, int index) {
  return new QString(self->itemText(index));
}

//  QIcon QComboBox::itemIcon(int index) const
extern "C" Q_DECL_EXPORT
QIcon *ritual_ZNK9QComboBox8itemIconEi(const QComboBox *self, int index) {
  return new QIcon(self->itemIcon(index));
}

//  QVariant QComboBox::itemData(int index, int role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK9QComboBox8itemDataEii(
    const QComboBox *self,
    int index,
    int role) {
  return new QVariant(self->itemData(index, role));
}

//  void QComboBox::addItem(const QString &text, const QVariant &userData)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBox7addItemERK7QStringRK8QVariant(
    QComboBox *self,
    const QString *text,
    const QVariant *userData) {
  self->addItem(*text, *userData);
}

//  void QComboBox::addItem(const QIcon &icon, const QString &text, const
//      QVariant &userData)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBox7addItemERK5QIconRK7QStringRK8QVariant(
    QComboBox *self,
    const QIcon *icon,
    const QString *text,
    const QVariant *userData) {
  self->addItem(*icon, *text, *userData);
}

//  void QComboBox::addItems(const QStringList &texts)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBox8addItemsERK5QListI7QStringE(
    QComboBox *self,
    const QList<QString> *texts) {
  self->addItems(*texts);
}

//  void QComboBox::insertItem(int index, const QString &text, const QVariant
//      &userData)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBox10insertItemEiRK7QStringRK8QVariant(
    QComboBox *self,
    int index,
    const QString *text,
    const QVariant *userData) {
  self->insertItem(index, *text, *userData);
}

//  void QComboBox::insertItem(int index, const QIcon &icon, const QString
//      &text, const QVariant &userData)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBox10insertItemEiRK5QIconRK7QStringRK8QVariant(
    QComboBox *self,
    int index,
    const QIcon *icon,
    const QString *text,
    const QVariant *userData) {
  self->insertItem(index, *icon, *text, *userData);
}

//  void QComboBox::insertItems(int index, const QStringList &texts)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBox11insertItemsEiRK5QListI7QStringE(
    QComboBox *self,
    int index,
    const QList<QString> *texts) {
  self->insertItems(index, *texts);
}

//  void QComboBox::insertSeparator(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBox15insertSeparatorEi(QComboBox *self, int index) {
  self->insertSeparator(index);
}

//  void QComboBox::removeItem(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBox10removeItemEi(QComboBox *self, int index) {
  self->removeItem(index);
}

//  void QComboBox::setItemText(int index, const QString &text)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBox11setItemTextEiRK7QString(
    QComboBox *self,
    int index,
    const QString *text) {
  self->setItemText(index, *text);
}

//  void QComboBox::setItemIcon(int index, const QIcon &icon)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBox11setItemIconEiRK5QIcon(
    QComboBox *self,
    int index,
    const QIcon *icon) {
  self->setItemIcon(index, *icon);
}

//  void QComboBox::setItemData(int index, const QVariant &value, int role)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBox11setItemDataEiRK8QVarianti(
    QComboBox *self,
    int index,
    const QVariant *value,
    int role) {
  self->setItemData(index, *value, role);
}

//  QAbstractItemView *QComboBox::view() const
extern "C" Q_DECL_EXPORT
QAbstractItemView *ritual_ZNK9QComboBox4viewEv(const QComboBox *self) {
  return self->view();
}

//  void QComboBox::setView(QAbstractItemView *itemView)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBox7setViewEP17QAbstractItemView(
    QComboBox *self,
    QAbstractItemView *itemView) {
  self->setView(itemView);
}

//  QSize QComboBox::sizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK9QComboBox8sizeHintEv(const QComboBox *self) {
  const CuteLabelByStyle label(self);
  return new QSize(self->sizeHint());
}

//  QSize QComboBox::minimumSizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK9QComboBox15minimumSizeHintEv(const QComboBox *self) {
  const CuteLabelByStyle label(self);
  return new QSize(self->minimumSizeHint());
}

//  void QComboBox::showPopup()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBox9showPopupEv(QComboBox *self) {
  self->showPopup();
}

//  void QComboBox::hidePopup()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBox9hidePopupEv(QComboBox *self) {
  self->hidePopup();
}

//  bool QComboBox::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN9QComboBox5eventEP6QEvent(QComboBox *self, QEvent *event) {
  return self->event(event);
}

//  QVariant QComboBox::inputMethodQuery(Qt::InputMethodQuery a0) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK9QComboBox16inputMethodQueryEN2Qt16InputMethodQueryE(
    const QComboBox *self,
    Qt::InputMethodQuery a0) {
  return new QVariant(self->inputMethodQuery(a0));
}

//  QVariant QComboBox::inputMethodQuery(Qt::InputMethodQuery query, const
//      QVariant &argument) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK9QComboBox16inputMethodQueryEN2Qt16InputMethodQueryERK8QVariant(
    const QComboBox *self,
    Qt::InputMethodQuery query,
    const QVariant *argument) {
  return new QVariant(self->inputMethodQuery(query, *argument));
}

//  void QComboBox::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBox5clearEv(QComboBox *self) {
  self->clear();
}

//  void QComboBox::clearEditText()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBox13clearEditTextEv(QComboBox *self) {
  self->clearEditText();
}

//  void QComboBox::setEditText(const QString &text)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBox11setEditTextERK7QString(
    QComboBox *self,
    const QString *text) {
  self->setEditText(*text);
}

//  void QComboBox::setCurrentIndex(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBox15setCurrentIndexEi(QComboBox *self, int index) {
  self->setCurrentIndex(index);
}

//  void QComboBox::setCurrentText(const QString &text)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBox14setCurrentTextERK7QString(
    QComboBox *self,
    const QString *text) {
  self->setCurrentText(*text);
}

//  void QComboBox::editTextChanged(const QString &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBox15editTextChangedERK7QString(
    QComboBox *self,
    const QString *a0) {
  self->editTextChanged(*a0);
}

//  void QComboBox::activated(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBox9activatedEi(QComboBox *self, int index) {
  self->activated(index);
}

//  void QComboBox::textActivated(const QString &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBox13textActivatedERK7QString(
    QComboBox *self,
    const QString *a0) {
  self->textActivated(*a0);
}

//  void QComboBox::highlighted(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBox11highlightedEi(QComboBox *self, int index) {
  self->highlighted(index);
}

//  void QComboBox::textHighlighted(const QString &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBox15textHighlightedERK7QString(
    QComboBox *self,
    const QString *a0) {
  self->textHighlighted(*a0);
}

//  void QComboBox::currentIndexChanged(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBox19currentIndexChangedEi(QComboBox *self, int index) {
  self->currentIndexChanged(index);
}

//  void QComboBox::currentTextChanged(const QString &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBox18currentTextChangedERK7QString(
    QComboBox *self,
    const QString *a0) {
  self->currentTextChanged(*a0);
}

//  void QComboBox::focusInEvent(QFocusEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBox12focusInEventEP11QFocusEvent(
    QComboBox *self,
    QFocusEvent *e) {
  self->focusInEvent(e);
}

//  void QComboBox::focusOutEvent(QFocusEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBox13focusOutEventEP11QFocusEvent(
    QComboBox *self,
    QFocusEvent *e) {
  self->focusOutEvent(e);
}

//  void QComboBox::changeEvent(QEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBox11changeEventEP6QEvent(QComboBox *self, QEvent *e) {
  self->changeEvent(e);
}

//  void QComboBox::resizeEvent(QResizeEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBox11resizeEventEP12QResizeEvent(
    QComboBox *self,
    QResizeEvent *e) {
  self->resizeEvent(e);
}

//  void QComboBox::paintEvent(QPaintEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBox10paintEventEP11QPaintEvent(
    QComboBox *self,
    QPaintEvent *e) {
  self->paintEvent(e);
}

//  void QComboBox::showEvent(QShowEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBox9showEventEP10QShowEvent(
    QComboBox *self,
    QShowEvent *e) {
  self->showEvent(e);
}

//  void QComboBox::hideEvent(QHideEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBox9hideEventEP10QHideEvent(
    QComboBox *self,
    QHideEvent *e) {
  self->hideEvent(e);
}

//  void QComboBox::mousePressEvent(QMouseEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBox15mousePressEventEP11QMouseEvent(
    QComboBox *self,
    QMouseEvent *e) {
  self->mousePressEvent(e);
}

//  void QComboBox::mouseReleaseEvent(QMouseEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBox17mouseReleaseEventEP11QMouseEvent(
    QComboBox *self,
    QMouseEvent *e) {
  self->mouseReleaseEvent(e);
}

//  void QComboBox::keyPressEvent(QKeyEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBox13keyPressEventEP9QKeyEvent(
    QComboBox *self,
    QKeyEvent *e) {
  self->keyPressEvent(e);
}

//  void QComboBox::keyReleaseEvent(QKeyEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBox15keyReleaseEventEP9QKeyEvent(
    QComboBox *self,
    QKeyEvent *e) {
  self->keyReleaseEvent(e);
}

#if QT_CONFIG(wheelevent)
//  void QComboBox::wheelEvent(QWheelEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBox10wheelEventEP11QWheelEvent(
    QComboBox *self,
    QWheelEvent *e) {
  self->wheelEvent(e);
}
#endif  // QT_CONFIG(wheelevent)

#if !defined(QT_NO_CONTEXTMENU)
//  void QComboBox::contextMenuEvent(QContextMenuEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBox16contextMenuEventEP17QContextMenuEvent(
    QComboBox *self,
    QContextMenuEvent *e) {
  self->contextMenuEvent(e);
}
#endif  // !defined(QT_NO_CONTEXTMENU)

//  void QComboBox::inputMethodEvent(QInputMethodEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QComboBox16inputMethodEventEP17QInputMethodEvent(
    QComboBox *self,
    QInputMethodEvent *a0) {
  self->inputMethodEvent(a0);
}

//  void QComboBox::initStyleOption(QStyleOptionComboBox *option) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK9QComboBox15initStyleOptionEP20QStyleOptionComboBox(
    const QComboBox *self,
    QStyleOptionComboBox *option) {
  self->initStyleOption(option);
}

//  a Python function taken by a CuteQComboBox, for the function named by the
//      key
extern "C" Q_DECL_EXPORT
bool ritual_take_QComboBox(QComboBox *self, const char *key, void *call) {
  return static_cast<CuteQComboBox *>(self)->take(key, call);
}

//  the method list moc wrote for QComboBox, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QComboBox() {
  return &QComboBox::staticMetaObject;
}

//  void QComboBox::setModel(QAbstractItemModel *model)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QComboBox8setModelEP18QAbstractItemModel(
    QComboBox *self,
    QAbstractItemModel *model) {
  self->QComboBox::setModel(model);
}

//  QSize QComboBox::sizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_own_ZNK9QComboBox8sizeHintEv(const QComboBox *self) {
  const CuteLabelByStyle label(self);
  return new QSize(self->QComboBox::sizeHint());
}

//  QSize QComboBox::minimumSizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_own_ZNK9QComboBox15minimumSizeHintEv(const QComboBox *self) {
  const CuteLabelByStyle label(self);
  return new QSize(self->QComboBox::minimumSizeHint());
}

//  void QComboBox::showPopup()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QComboBox9showPopupEv(QComboBox *self) {
  self->QComboBox::showPopup();
}

//  void QComboBox::hidePopup()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QComboBox9hidePopupEv(QComboBox *self) {
  self->QComboBox::hidePopup();
}

//  bool QComboBox::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN9QComboBox5eventEP6QEvent(QComboBox *self, QEvent *event) {
  return self->QComboBox::event(event);
}

//  QVariant QComboBox::inputMethodQuery(Qt::InputMethodQuery a0) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK9QComboBox16inputMethodQueryEN2Qt16InputMethodQueryE(
    const QComboBox *self,
    Qt::InputMethodQuery a0) {
  return new QVariant(self->QComboBox::inputMethodQuery(a0));
}

//  void QComboBox::focusInEvent(QFocusEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QComboBox12focusInEventEP11QFocusEvent(
    QComboBox *self,
    QFocusEvent *e) {
  static_cast<OwnQComboBox *>(self)->OwnQComboBox::focusInEvent(e);
}

//  void QComboBox::focusOutEvent(QFocusEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QComboBox13focusOutEventEP11QFocusEvent(
    QComboBox *self,
    QFocusEvent *e) {
  static_cast<OwnQComboBox *>(self)->OwnQComboBox::focusOutEvent(e);
}

//  void QComboBox::changeEvent(QEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QComboBox11changeEventEP6QEvent(
    QComboBox *self,
    QEvent *e) {
  static_cast<OwnQComboBox *>(self)->OwnQComboBox::changeEvent(e);
}

//  void QComboBox::resizeEvent(QResizeEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QComboBox11resizeEventEP12QResizeEvent(
    QComboBox *self,
    QResizeEvent *e) {
  static_cast<OwnQComboBox *>(self)->OwnQComboBox::resizeEvent(e);
}

//  void QComboBox::paintEvent(QPaintEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QComboBox10paintEventEP11QPaintEvent(
    QComboBox *self,
    QPaintEvent *e) {
  const CuteLabelByStyle label(self);
  static_cast<OwnQComboBox *>(self)->OwnQComboBox::paintEvent(e);
}

//  void QComboBox::showEvent(QShowEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QComboBox9showEventEP10QShowEvent(
    QComboBox *self,
    QShowEvent *e) {
  static_cast<OwnQComboBox *>(self)->OwnQComboBox::showEvent(e);
}

//  void QComboBox::hideEvent(QHideEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QComboBox9hideEventEP10QHideEvent(
    QComboBox *self,
    QHideEvent *e) {
  static_cast<OwnQComboBox *>(self)->OwnQComboBox::hideEvent(e);
}

//  void QComboBox::mousePressEvent(QMouseEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QComboBox15mousePressEventEP11QMouseEvent(
    QComboBox *self,
    QMouseEvent *e) {
  static_cast<OwnQComboBox *>(self)->OwnQComboBox::mousePressEvent(e);
}

//  void QComboBox::mouseReleaseEvent(QMouseEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QComboBox17mouseReleaseEventEP11QMouseEvent(
    QComboBox *self,
    QMouseEvent *e) {
  static_cast<OwnQComboBox *>(self)->OwnQComboBox::mouseReleaseEvent(e);
}

//  void QComboBox::keyPressEvent(QKeyEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QComboBox13keyPressEventEP9QKeyEvent(
    QComboBox *self,
    QKeyEvent *e) {
  static_cast<OwnQComboBox *>(self)->OwnQComboBox::keyPressEvent(e);
}

//  void QComboBox::keyReleaseEvent(QKeyEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QComboBox15keyReleaseEventEP9QKeyEvent(
    QComboBox *self,
    QKeyEvent *e) {
  static_cast<OwnQComboBox *>(self)->OwnQComboBox::keyReleaseEvent(e);
}

#if QT_CONFIG(wheelevent)
//  void QComboBox::wheelEvent(QWheelEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QComboBox10wheelEventEP11QWheelEvent(
    QComboBox *self,
    QWheelEvent *e) {
  static_cast<OwnQComboBox *>(self)->OwnQComboBox::wheelEvent(e);
}
#endif  // QT_CONFIG(wheelevent)

#if !defined(QT_NO_CONTEXTMENU)
//  void QComboBox::contextMenuEvent(QContextMenuEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QComboBox16contextMenuEventEP17QContextMenuEvent(
    QComboBox *self,
    QContextMenuEvent *e) {
  static_cast<OwnQComboBox *>(self)->OwnQComboBox::contextMenuEvent(e);
}
#endif  // !defined(QT_NO_CONTEXTMENU)

//  void QComboBox::inputMethodEvent(QInputMethodEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QComboBox16inputMethodEventEP17QInputMethodEvent(
    QComboBox *self,
    QInputMethodEvent *a0) {
  static_cast<OwnQComboBox *>(self)->OwnQComboBox::inputMethodEvent(a0);
}

//  void QComboBox::initStyleOption(QStyleOptionComboBox *option) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK9QComboBox15initStyleOptionEP20QStyleOptionComboBox(
    const QComboBox *self,
    QStyleOptionComboBox *option) {
  static_cast<const OwnQComboBox *>(self)->OwnQComboBox::initStyleOption(
      option);
}

#endif  // QT_CONFIG(combobox)
#endif  // QT_CONFIG(combobox)
