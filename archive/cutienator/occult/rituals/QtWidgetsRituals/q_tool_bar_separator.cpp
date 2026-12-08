//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qtoolbarseparator_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-26: moc's output for 'QToolBarSeparator' is
//  pasted in, cut from what the moc of Qt 6.12.0 writes for its header: Qt's
//  library keeps it to itself; added are 2 rituals that lean on what moc
//  writes for a class of the part Qt keeps to itself, whose ritual file
//  carries moc's output, drafted by a copy of the generator that lets those
//  names through. A copy of a meta-object is a second one: 'qobject_cast'
//  between it and Qt's own does not match. Kept as it is when the generator
//  runs again.
#include <QtGui/qtguiglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(toolbar)
#if QT_CONFIG(toolbar)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qtoolbarseparator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qsize.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmetatype.h>
#include <QtCore/qtmochelpers.h>
#include <memory>
#include <QtCore/qxptype_traits.h>
#include <QtWidgets/private/qtoolbarseparator_p.h>
#include <QtWidgets/qstyle.h>
#include <QtWidgets/qstyleoption.h>
#include <QtWidgets/qtoolbar.h>
#include <QtGui/qpainter.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from QtWidgets__QToolBarSeparator.cpp, line 1, as moc:QToolBarSeparator
#ifndef Q_CONSTINIT
#define Q_CONSTINIT
#endif
QT_WARNING_PUSH
QT_WARNING_DISABLE_DEPRECATED
namespace {
struct qt_meta_tag_ZN17QToolBarSeparatorE_t {};
} // unnamed namespace

template <> constexpr inline auto QToolBarSeparator::qt_create_metaobjectdata<qt_meta_tag_ZN17QToolBarSeparatorE_t>()
{
    namespace QMC = QtMocConstants;
    QtMocHelpers::StringRefStorage qt_stringData {
        "QToolBarSeparator",
        "setOrientation",
        "",
        "Qt::Orientation",
        "orientation"
    };

    QtMocHelpers::UintData qt_methods {
        // Slot 'setOrientation'
        QtMocHelpers::SlotData<void(Qt::Orientation)>(1, 2, QMC::AccessPublic, QMetaType::Void, {{
            { 0x80000000 | 3, 4 },
        }}),
    };
    QtMocHelpers::UintData qt_properties {
    };
    QtMocHelpers::UintData qt_enums {
    };
    return QtMocHelpers::metaObjectData<QToolBarSeparator, qt_meta_tag_ZN17QToolBarSeparatorE_t>(QMC::MetaObjectFlag{}, qt_stringData,
            qt_methods, qt_properties, qt_enums);
}
Q_CONSTINIT const QMetaObject QToolBarSeparator::staticMetaObject = { {
    QMetaObject::SuperData::link<QWidget::staticMetaObject>(),
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN17QToolBarSeparatorE_t>.stringdata,
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN17QToolBarSeparatorE_t>.data,
    qt_static_metacall,
    nullptr,
    qt_staticMetaObjectRelocatingContent<qt_meta_tag_ZN17QToolBarSeparatorE_t>.metaTypes,
    nullptr
} };

void QToolBarSeparator::qt_static_metacall(QObject *_o, QMetaObject::Call _c, int _id, void **_a)
{
    auto *_t = static_cast<QToolBarSeparator *>(_o);
    if (_c == QMetaObject::InvokeMetaMethod) {
        switch (_id) {
        case 0: _t->setOrientation((*reinterpret_cast<std::add_pointer_t<Qt::Orientation>>(_a[1]))); break;
        default: ;
        }
    }
}

const QMetaObject *QToolBarSeparator::metaObject() const
{
    return QObject::d_ptr->metaObject ? QObject::d_ptr->dynamicMetaObject() : &staticMetaObject;
}

void *QToolBarSeparator::qt_metacast(const char *_clname)
{
    if (!_clname) return nullptr;
    if (!strcmp(_clname, qt_staticMetaObjectStaticContent<qt_meta_tag_ZN17QToolBarSeparatorE_t>.strings))
        return static_cast<void*>(this);
    return QWidget::qt_metacast(_clname);
}

int QToolBarSeparator::qt_metacall(QMetaObject::Call _c, int _id, void **_a)
{
    _id = QWidget::qt_metacall(_c, _id, _a);
    if (_id < 0)
        return _id;
    if (_c == QMetaObject::InvokeMetaMethod) {
        if (_id < 1)
            qt_static_metacall(this, _c, _id, _a);
        _id -= 1;
    }
    if (_c == QMetaObject::RegisterMethodArgumentMetaType) {
        if (_id < 1)
            *reinterpret_cast<QMetaType *>(_a[0]) = QMetaType();
        _id -= 1;
    }
    return _id;
}
QT_WARNING_POP

//  from src/widgets/widgets/qtoolbarseparator.cpp, line 42, as _ZN17QToolBarSeparator10paintEventEP11QPaintEvent
inline void QToolBarSeparator::paintEvent(QPaintEvent *)
{
    QPainter p(this);
    QStyleOption opt;
    initStyleOption(&opt);
    style()->drawPrimitive(QStyle::PE_IndicatorToolBarSeparator, &opt, &p, parentWidget());
}

//  from src/widgets/widgets/qtoolbarseparator.cpp, line 25, as _ZN17QToolBarSeparator14setOrientationEN2Qt11OrientationE
inline void QToolBarSeparator::setOrientation(Qt::Orientation orientation)
{
    orient = orientation;
    update();
}

//  from src/widgets/widgets/qtoolbarseparator.cpp, line 34, as _ZNK17QToolBarSeparator8sizeHintEv
inline QSize QToolBarSeparator::sizeHint() const
{
    QStyleOption opt;
    initStyleOption(&opt);
    const int extent = style()->pixelMetric(QStyle::PM_ToolBarSeparatorExtent, &opt, parentWidget());
    return QSize(extent, extent);
}

//  from src/widgets/widgets/qtoolbarseparator.cpp, line 21, as _ZN17QToolBarSeparatorC1EP8QToolBar
inline QToolBarSeparator::QToolBarSeparator(QToolBar *parent)
    : QWidget(parent), orient(parent->orientation())
{ setSizePolicy(QSizePolicy::Minimum, QSizePolicy::Minimum); }

//  from src/widgets/widgets/qtoolbarseparator.cpp, line 31, as _ZNK17QToolBarSeparator11orientationEv
inline Qt::Orientation QToolBarSeparator::orientation() const
{ return orient; }

//  from src/widgets/widgets/qtoolbarseparator.cpp, line 14, as _ZNK17QToolBarSeparator15initStyleOptionEP12QStyleOption
inline void QToolBarSeparator::initStyleOption(QStyleOption *option) const
{
    option->initFrom(this);
    if (orientation() == Qt::Horizontal)
        option->state |= QStyle::State_Horizontal;
}
//  -----------------------------------------------------------------------

//  A QToolBarSeparator that Python can take functions over in. Every QToolBarSeparator
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(toolbar)
typedef const QSize * (*CuteQToolBarSeparatorCall0)(const void *, int *);
#endif  // QT_CONFIG(toolbar)
#if QT_CONFIG(toolbar)
typedef void (*CuteQToolBarSeparatorCall1)(const void *, QPaintEvent *, int *);
#endif  // QT_CONFIG(toolbar)
typedef int (*CuteQToolBarSeparatorCall2)(const void *, int *);
typedef void (*CuteQToolBarSeparatorCall3)(const void *, bool, int *);
typedef const QSize * (*CuteQToolBarSeparatorCall4)(const void *, int *);
typedef int (*CuteQToolBarSeparatorCall5)(const void *, int, int *);
typedef bool (*CuteQToolBarSeparatorCall6)(const void *, int *);
typedef void * (*CuteQToolBarSeparatorCall7)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQToolBarSeparatorCall8)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
typedef void (*CuteQToolBarSeparatorCall9)(const void *, QMouseEvent *, int *);
typedef void (*CuteQToolBarSeparatorCall10)(const void *, QMouseEvent *, int *);
typedef void (*CuteQToolBarSeparatorCall11)(const void *, QMouseEvent *, int *);
typedef void (*CuteQToolBarSeparatorCall12)(const void *, QMouseEvent *, int *);
#if QT_CONFIG(wheelevent)
typedef void (*CuteQToolBarSeparatorCall13)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(wheelevent)
typedef void (*CuteQToolBarSeparatorCall14)(const void *, QKeyEvent *, int *);
typedef void (*CuteQToolBarSeparatorCall15)(const void *, QKeyEvent *, int *);
typedef void (*CuteQToolBarSeparatorCall16)(const void *, QFocusEvent *, int *);
typedef void (*CuteQToolBarSeparatorCall17)(const void *, QFocusEvent *, int *);
typedef void (*CuteQToolBarSeparatorCall18)(const void *, QEnterEvent *, int *);
typedef void (*CuteQToolBarSeparatorCall19)(const void *, QEvent *, int *);
typedef void (*CuteQToolBarSeparatorCall20)(const void *, QMoveEvent *, int *);
typedef void (*CuteQToolBarSeparatorCall21)(const void *, QResizeEvent *, int *);
typedef void (*CuteQToolBarSeparatorCall22)(const void *, QCloseEvent *, int *);
#if !defined(QT_NO_CONTEXTMENU)
typedef void (*CuteQToolBarSeparatorCall23)(const void *, QContextMenuEvent *, int *);
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(tabletevent)
typedef void (*CuteQToolBarSeparatorCall24)(const void *, QTabletEvent *, int *);
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
typedef void (*CuteQToolBarSeparatorCall25)(const void *, QActionEvent *, int *);
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQToolBarSeparatorCall26)(const void *, QDragEnterEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQToolBarSeparatorCall27)(const void *, QDragMoveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQToolBarSeparatorCall28)(const void *, QDragLeaveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQToolBarSeparatorCall29)(const void *, QDropEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
typedef void (*CuteQToolBarSeparatorCall30)(const void *, QShowEvent *, int *);
typedef void (*CuteQToolBarSeparatorCall31)(const void *, QHideEvent *, int *);
typedef bool (*CuteQToolBarSeparatorCall32)(const void *, const QByteArray *, void *, qintptr *, int *);
typedef void (*CuteQToolBarSeparatorCall33)(const void *, QEvent *, int *);
typedef int (*CuteQToolBarSeparatorCall34)(const void *, int, int *);
typedef void (*CuteQToolBarSeparatorCall35)(const void *, QPainter *, int *);
typedef void * (*CuteQToolBarSeparatorCall36)(const void *, QPoint *, int *);
typedef void * (*CuteQToolBarSeparatorCall37)(const void *, int *);
typedef void (*CuteQToolBarSeparatorCall38)(const void *, QInputMethodEvent *, int *);
typedef const QVariant * (*CuteQToolBarSeparatorCall39)(const void *, int, int *);
typedef bool (*CuteQToolBarSeparatorCall40)(const void *, bool, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQToolBarSeparatorCall41)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQToolBarSeparatorCall42)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQToolBarSeparatorCall43)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQToolBarSeparatorCall44)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQToolBarSeparatorCall45)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQToolBarSeparatorCall46)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQToolBarSeparator : public QToolBarSeparator {
public:
  using QToolBarSeparator::QToolBarSeparator;
  void *taken[47] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(toolbar)
    if (!std::strcmp(key, "_ZNK7QWidget8sizeHintEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(toolbar)
#if QT_CONFIG(toolbar)
    if (!std::strcmp(key, "_ZN7QWidget10paintEventEP11QPaintEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(toolbar)
    if (!std::strcmp(key, "_ZNK12QPaintDevice7devTypeEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10setVisibleEb")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget15minimumSizeHintEv")) {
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
    if (!std::strcmp(key, "_ZN7QWidget9moveEventEP10QMoveEvent")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget11resizeEventEP12QResizeEvent")) {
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

#if QT_CONFIG(toolbar)
  //  QSize QToolBarSeparator::sizeHint() const
  QSize sizeHint() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQToolBarSeparatorCall0 cuteCall = reinterpret_cast<CuteQToolBarSeparatorCall0>(taken[0]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QToolBarSeparator::sizeHint();
  }
#endif  // QT_CONFIG(toolbar)

#if QT_CONFIG(toolbar)
  //  void QToolBarSeparator::paintEvent(QPaintEvent *a0)
  void paintEvent(QPaintEvent *a0) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQToolBarSeparatorCall1 cuteCall = reinterpret_cast<CuteQToolBarSeparatorCall1>(taken[1]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QToolBarSeparator::paintEvent(a0);
  }
#endif  // QT_CONFIG(toolbar)

  //  int QWidget::devType() const
  int devType() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQToolBarSeparatorCall2 cuteCall = reinterpret_cast<CuteQToolBarSeparatorCall2>(taken[2]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::devType();
  }

  //  void QWidget::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQToolBarSeparatorCall3 cuteCall = reinterpret_cast<CuteQToolBarSeparatorCall3>(taken[3]);
      cuteCall(this, visible, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::setVisible(visible);
  }

  //  QSize QWidget::minimumSizeHint() const
  QSize minimumSizeHint() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQToolBarSeparatorCall4 cuteCall = reinterpret_cast<CuteQToolBarSeparatorCall4>(taken[4]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::minimumSizeHint();
  }

  //  int QWidget::heightForWidth(int a0) const
  int heightForWidth(int a0) const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQToolBarSeparatorCall5 cuteCall = reinterpret_cast<CuteQToolBarSeparatorCall5>(taken[5]);
      int cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::heightForWidth(a0);
  }

  //  bool QWidget::hasHeightForWidth() const
  bool hasHeightForWidth() const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQToolBarSeparatorCall6 cuteCall = reinterpret_cast<CuteQToolBarSeparatorCall6>(taken[6]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::hasHeightForWidth();
  }

  //  QPaintEngine *QWidget::paintEngine() const
  QPaintEngine *paintEngine() const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQToolBarSeparatorCall7 cuteCall = reinterpret_cast<CuteQToolBarSeparatorCall7>(taken[7]);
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
      CuteQToolBarSeparatorCall8 cuteCall = reinterpret_cast<CuteQToolBarSeparatorCall8>(taken[8]);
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
      CuteQToolBarSeparatorCall9 cuteCall = reinterpret_cast<CuteQToolBarSeparatorCall9>(taken[9]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mousePressEvent(event);
  }

  //  void QWidget::mouseReleaseEvent(QMouseEvent *event)
  void mouseReleaseEvent(QMouseEvent *event) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQToolBarSeparatorCall10 cuteCall = reinterpret_cast<CuteQToolBarSeparatorCall10>(taken[10]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseReleaseEvent(event);
  }

  //  void QWidget::mouseDoubleClickEvent(QMouseEvent *event)
  void mouseDoubleClickEvent(QMouseEvent *event) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQToolBarSeparatorCall11 cuteCall = reinterpret_cast<CuteQToolBarSeparatorCall11>(taken[11]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseDoubleClickEvent(event);
  }

  //  void QWidget::mouseMoveEvent(QMouseEvent *event)
  void mouseMoveEvent(QMouseEvent *event) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQToolBarSeparatorCall12 cuteCall = reinterpret_cast<CuteQToolBarSeparatorCall12>(taken[12]);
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
      CuteQToolBarSeparatorCall13 cuteCall = reinterpret_cast<CuteQToolBarSeparatorCall13>(taken[13]);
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
      CuteQToolBarSeparatorCall14 cuteCall = reinterpret_cast<CuteQToolBarSeparatorCall14>(taken[14]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::keyPressEvent(event);
  }

  //  void QWidget::keyReleaseEvent(QKeyEvent *event)
  void keyReleaseEvent(QKeyEvent *event) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQToolBarSeparatorCall15 cuteCall = reinterpret_cast<CuteQToolBarSeparatorCall15>(taken[15]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::keyReleaseEvent(event);
  }

  //  void QWidget::focusInEvent(QFocusEvent *event)
  void focusInEvent(QFocusEvent *event) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQToolBarSeparatorCall16 cuteCall = reinterpret_cast<CuteQToolBarSeparatorCall16>(taken[16]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusInEvent(event);
  }

  //  void QWidget::focusOutEvent(QFocusEvent *event)
  void focusOutEvent(QFocusEvent *event) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQToolBarSeparatorCall17 cuteCall = reinterpret_cast<CuteQToolBarSeparatorCall17>(taken[17]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::focusOutEvent(event);
  }

  //  void QWidget::enterEvent(QEnterEvent *event)
  void enterEvent(QEnterEvent *event) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQToolBarSeparatorCall18 cuteCall = reinterpret_cast<CuteQToolBarSeparatorCall18>(taken[18]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::enterEvent(event);
  }

  //  void QWidget::leaveEvent(QEvent *event)
  void leaveEvent(QEvent *event) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQToolBarSeparatorCall19 cuteCall = reinterpret_cast<CuteQToolBarSeparatorCall19>(taken[19]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::leaveEvent(event);
  }

  //  void QWidget::moveEvent(QMoveEvent *event)
  void moveEvent(QMoveEvent *event) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQToolBarSeparatorCall20 cuteCall = reinterpret_cast<CuteQToolBarSeparatorCall20>(taken[20]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::moveEvent(event);
  }

  //  void QWidget::resizeEvent(QResizeEvent *event)
  void resizeEvent(QResizeEvent *event) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQToolBarSeparatorCall21 cuteCall = reinterpret_cast<CuteQToolBarSeparatorCall21>(taken[21]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::resizeEvent(event);
  }

  //  void QWidget::closeEvent(QCloseEvent *event)
  void closeEvent(QCloseEvent *event) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQToolBarSeparatorCall22 cuteCall = reinterpret_cast<CuteQToolBarSeparatorCall22>(taken[22]);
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
      CuteQToolBarSeparatorCall23 cuteCall = reinterpret_cast<CuteQToolBarSeparatorCall23>(taken[23]);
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
      CuteQToolBarSeparatorCall24 cuteCall = reinterpret_cast<CuteQToolBarSeparatorCall24>(taken[24]);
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
      CuteQToolBarSeparatorCall25 cuteCall = reinterpret_cast<CuteQToolBarSeparatorCall25>(taken[25]);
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
      CuteQToolBarSeparatorCall26 cuteCall = reinterpret_cast<CuteQToolBarSeparatorCall26>(taken[26]);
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
      CuteQToolBarSeparatorCall27 cuteCall = reinterpret_cast<CuteQToolBarSeparatorCall27>(taken[27]);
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
      CuteQToolBarSeparatorCall28 cuteCall = reinterpret_cast<CuteQToolBarSeparatorCall28>(taken[28]);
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
      CuteQToolBarSeparatorCall29 cuteCall = reinterpret_cast<CuteQToolBarSeparatorCall29>(taken[29]);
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
      CuteQToolBarSeparatorCall30 cuteCall = reinterpret_cast<CuteQToolBarSeparatorCall30>(taken[30]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::showEvent(event);
  }

  //  void QWidget::hideEvent(QHideEvent *event)
  void hideEvent(QHideEvent *event) override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQToolBarSeparatorCall31 cuteCall = reinterpret_cast<CuteQToolBarSeparatorCall31>(taken[31]);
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
      CuteQToolBarSeparatorCall32 cuteCall = reinterpret_cast<CuteQToolBarSeparatorCall32>(taken[32]);
      bool cuteGiven = cuteCall(this, &eventType, message, result, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::nativeEvent(eventType, message, result);
  }

  //  void QWidget::changeEvent(QEvent *a0)
  void changeEvent(QEvent *a0) override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQToolBarSeparatorCall33 cuteCall = reinterpret_cast<CuteQToolBarSeparatorCall33>(taken[33]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::changeEvent(a0);
  }

  //  int QWidget::metric(PaintDeviceMetric a0) const
  int metric(QPaintDevice::PaintDeviceMetric a0) const override {
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQToolBarSeparatorCall34 cuteCall = reinterpret_cast<CuteQToolBarSeparatorCall34>(taken[34]);
      int cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::metric(a0);
  }

  //  void QWidget::initPainter(QPainter *painter) const
  void initPainter(QPainter *painter) const override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQToolBarSeparatorCall35 cuteCall = reinterpret_cast<CuteQToolBarSeparatorCall35>(taken[35]);
      cuteCall(this, painter, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::initPainter(painter);
  }

  //  QPaintDevice *QWidget::redirected(QPoint *offset) const
  QPaintDevice *redirected(QPoint *offset) const override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQToolBarSeparatorCall36 cuteCall = reinterpret_cast<CuteQToolBarSeparatorCall36>(taken[36]);
      void * cuteGiven = cuteCall(this, offset, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintDevice *>(cuteGiven);
    }
    return QWidget::redirected(offset);
  }

  //  QPainter *QWidget::sharedPainter() const
  QPainter *sharedPainter() const override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQToolBarSeparatorCall37 cuteCall = reinterpret_cast<CuteQToolBarSeparatorCall37>(taken[37]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPainter *>(cuteGiven);
    }
    return QWidget::sharedPainter();
  }

  //  void QWidget::inputMethodEvent(QInputMethodEvent *a0)
  void inputMethodEvent(QInputMethodEvent *a0) override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQToolBarSeparatorCall38 cuteCall = reinterpret_cast<CuteQToolBarSeparatorCall38>(taken[38]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::inputMethodEvent(a0);
  }

  //  QVariant QWidget::inputMethodQuery(Qt::InputMethodQuery a0) const
  QVariant inputMethodQuery(Qt::InputMethodQuery a0) const override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQToolBarSeparatorCall39 cuteCall = reinterpret_cast<CuteQToolBarSeparatorCall39>(taken[39]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidget::inputMethodQuery(a0);
  }

  //  bool QWidget::focusNextPrevChild(bool next)
  bool focusNextPrevChild(bool next) override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQToolBarSeparatorCall40 cuteCall = reinterpret_cast<CuteQToolBarSeparatorCall40>(taken[40]);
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
      CuteQToolBarSeparatorCall41 cuteCall = reinterpret_cast<CuteQToolBarSeparatorCall41>(taken[41]);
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
      CuteQToolBarSeparatorCall42 cuteCall = reinterpret_cast<CuteQToolBarSeparatorCall42>(taken[42]);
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
      CuteQToolBarSeparatorCall43 cuteCall = reinterpret_cast<CuteQToolBarSeparatorCall43>(taken[43]);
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
      CuteQToolBarSeparatorCall44 cuteCall = reinterpret_cast<CuteQToolBarSeparatorCall44>(taken[44]);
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
      CuteQToolBarSeparatorCall45 cuteCall = reinterpret_cast<CuteQToolBarSeparatorCall45>(taken[45]);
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
      CuteQToolBarSeparatorCall46 cuteCall = reinterpret_cast<CuteQToolBarSeparatorCall46>(taken[46]);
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
    return cuteClassMeta ? cuteClassMeta : QToolBarSeparator::metaObject();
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
    return QToolBarSeparator::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QToolBarSeparator::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK17QToolBarSeparator10metaObjectEv(
    const QToolBarSeparator *self) {
  return self->metaObject();
}

//  void *QToolBarSeparator::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN17QToolBarSeparator11qt_metacastEPKc(
    QToolBarSeparator *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QToolBarSeparator::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN17QToolBarSeparator11qt_metacallEN11QMetaObject4CallEiPPv(
    QToolBarSeparator *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QToolBarSeparator::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN17QToolBarSeparator2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QToolBarSeparator::tr(s, c, n));
}

//  QToolBarSeparator::QToolBarSeparator(QToolBar *parent)
extern "C" Q_DECL_EXPORT
QToolBarSeparator *ritual_ZN17QToolBarSeparatorC1EP8QToolBar(
    QToolBar *parent) {
  return new CuteQToolBarSeparator(parent);
}

//  Qt::Orientation QToolBarSeparator::orientation() const
extern "C" Q_DECL_EXPORT
Qt::Orientation ritual_ZNK17QToolBarSeparator11orientationEv(
    const QToolBarSeparator *self) {
  return self->orientation();
}

//  QSize QToolBarSeparator::sizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK17QToolBarSeparator8sizeHintEv(
    const QToolBarSeparator *self) {
  return new QSize(self->sizeHint());
}

//  void QToolBarSeparator::paintEvent(QPaintEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QToolBarSeparator10paintEventEP11QPaintEvent(
    QToolBarSeparator *self,
    QPaintEvent *a0) {
  self->paintEvent(a0);
}

//  void QToolBarSeparator::initStyleOption(QStyleOption *option) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK17QToolBarSeparator15initStyleOptionEP12QStyleOption(
    const QToolBarSeparator *self,
    QStyleOption *option) {
  self->initStyleOption(option);
}

//  void QToolBarSeparator::setOrientation(Qt::Orientation orientation)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QToolBarSeparator14setOrientationEN2Qt11OrientationE(
    QToolBarSeparator *self,
    Qt::Orientation orientation) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QToolBarSeparator")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "setOrientation(Qt::Orientation)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "setOrientation(Qt::Orientation)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(&orientation)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  a Python function taken by a CuteQToolBarSeparator, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QToolBarSeparator(
    QToolBarSeparator *self,
    const char *key,
    void *call) {
  return static_cast<CuteQToolBarSeparator *>(self)->take(key, call);
}

//  the method list moc wrote for QToolBarSeparator, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QToolBarSeparator() {
  return &QToolBarSeparator::staticMetaObject;
}

//  QSize QToolBarSeparator::sizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_own_ZNK17QToolBarSeparator8sizeHintEv(
    const QToolBarSeparator *self) {
  return new QSize(self->QToolBarSeparator::sizeHint());
}

//  void QToolBarSeparator::paintEvent(QPaintEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QToolBarSeparator10paintEventEP11QPaintEvent(
    QToolBarSeparator *self,
    QPaintEvent *a0) {
  self->QToolBarSeparator::paintEvent(a0);
}

#endif  // QT_CONFIG(toolbar)
#endif  // QT_CONFIG(toolbar)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(toolbar)
#if QT_CONFIG(toolbar)

//  reads the data member Qt::Orientation QToolBarSeparator::orient
extern "C" Q_DECL_EXPORT
Qt::Orientation ritual_get_17QToolBarSeparator6orient(
    QToolBarSeparator *self) {
  return self->orient;
}

//  writes the data member Qt::Orientation QToolBarSeparator::orient
extern "C" Q_DECL_EXPORT
void ritual_set_17QToolBarSeparator6orient(
    QToolBarSeparator *self,
    Qt::Orientation value) {
  self->orient = value;
}

#endif  // QT_CONFIG(toolbar)
#endif  // QT_CONFIG(toolbar)
