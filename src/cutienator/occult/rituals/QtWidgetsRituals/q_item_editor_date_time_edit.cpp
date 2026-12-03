//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qitemeditorfactory_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-26: moc's output for 'QItemEditorDateTimeEdit'
//  is pasted in, cut from what the moc of Qt 6.12.0 writes for its header:
//  Qt's library keeps it to itself; added are 1 rituals that lean on what
//  moc writes for a class of the part Qt keeps to itself, whose ritual file
//  carries moc's output, drafted by a copy of the generator that lets those
//  names through. A copy of a meta-object is a second one: 'qobject_cast'
//  between it and Qt's own does not match. Kept as it is when the generator
//  runs again.
#include <QtGui/qtguiglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/6.12.0/QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(datetimeedit)
#include <QtWidgets/6.12.0/QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/6.12.0/QtWidgets/private/qitemeditorfactory_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qdatetime.h>
#include <QtCore/qsize.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmetatype.h>
#include <QtCore/qtmochelpers.h>
#include <memory>
#include <QtCore/qxptype_traits.h>
#include <qplatformdefs.h>
#include <QtWidgets/qitemeditorfactory.h>
#include <QtWidgets/private/qitemeditorfactory_p.h>
#if QT_CONFIG(combobox)
#include <QtWidgets/qcombobox.h>
#endif
#if QT_CONFIG(datetimeedit)
#include <QtWidgets/qdatetimeedit.h>
#endif
#if QT_CONFIG(label)
#include <QtWidgets/qlabel.h>
#endif
#if QT_CONFIG(lineedit)
#include <QtWidgets/qlineedit.h>
#endif
#if QT_CONFIG(spinbox)
#include <QtWidgets/qspinbox.h>
#endif
#include <QtWidgets/qstyle.h>
#include <QtWidgets/qstyleoption.h>
#include <limits.h>
#include <float.h>
#include <QtWidgets/qapplication.h>
#include <QtCore/qdebug.h>
#include <vector>
#include <algorithm>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from QtWidgets__QItemEditorDateTimeEdit.cpp, line 1, as moc:QItemEditorDateTimeEdit
#ifndef Q_CONSTINIT
#define Q_CONSTINIT
#endif
QT_WARNING_PUSH
QT_WARNING_DISABLE_DEPRECATED
namespace {
struct qt_meta_tag_ZN23QItemEditorDateTimeEditE_t {};
} // unnamed namespace

template <> constexpr inline auto QItemEditorDateTimeEdit::qt_create_metaobjectdata<qt_meta_tag_ZN23QItemEditorDateTimeEditE_t>()
{
    namespace QMC = QtMocConstants;
    QtMocHelpers::StringRefStorage qt_stringData {
        "QItemEditorDateTimeEdit",
        "dateTimeChanged",
        "dateTime"
    };

    QtMocHelpers::UintData qt_methods {
    };
    QtMocHelpers::UintData qt_properties {
        // property 'dateTime'
        QtMocHelpers::PropertyData<QDateTime>(2, QMetaType::QDateTime, QMC::DefaultPropertyFlags | QMC::Writable | QMC::User, 0x70000000 | 1),
    };
    QtMocHelpers::UintData qt_enums {
    };
    return QtMocHelpers::metaObjectData<QItemEditorDateTimeEdit, qt_meta_tag_ZN23QItemEditorDateTimeEditE_t>(QMC::MetaObjectFlag{}, qt_stringData,
            qt_methods, qt_properties, qt_enums);
}
Q_CONSTINIT const QMetaObject QItemEditorDateTimeEdit::staticMetaObject = { {
    QMetaObject::SuperData::link<QDateTimeEdit::staticMetaObject>(),
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN23QItemEditorDateTimeEditE_t>.stringdata,
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN23QItemEditorDateTimeEditE_t>.data,
    qt_static_metacall,
    nullptr,
    qt_staticMetaObjectRelocatingContent<qt_meta_tag_ZN23QItemEditorDateTimeEditE_t>.metaTypes,
    nullptr
} };

void QItemEditorDateTimeEdit::qt_static_metacall(QObject *_o, QMetaObject::Call _c, int _id, void **_a)
{
    auto *_t = static_cast<QItemEditorDateTimeEdit *>(_o);
    if (_c == QMetaObject::ReadProperty) {
        void *_v = _a[0];
        switch (_id) {
        case 0: *reinterpret_cast<QDateTime*>(_v) = _t->dateTime(); break;
        default: break;
        }
    }
    if (_c == QMetaObject::WriteProperty) {
        void *_v = _a[0];
        switch (_id) {
        case 0: _t->setDateTimeItemEditor(*reinterpret_cast<QDateTime*>(_v)); break;
        default: break;
        }
    }
}

const QMetaObject *QItemEditorDateTimeEdit::metaObject() const
{
    return QObject::d_ptr->metaObject ? QObject::d_ptr->dynamicMetaObject() : &staticMetaObject;
}

void *QItemEditorDateTimeEdit::qt_metacast(const char *_clname)
{
    if (!_clname) return nullptr;
    if (!strcmp(_clname, qt_staticMetaObjectStaticContent<qt_meta_tag_ZN23QItemEditorDateTimeEditE_t>.strings))
        return static_cast<void*>(this);
    return QDateTimeEdit::qt_metacast(_clname);
}

int QItemEditorDateTimeEdit::qt_metacall(QMetaObject::Call _c, int _id, void **_a)
{
    _id = QDateTimeEdit::qt_metacall(_c, _id, _a);
    if (_id < 0)
        return _id;
    if (_c == QMetaObject::ReadProperty || _c == QMetaObject::WriteProperty
            || _c == QMetaObject::ResetProperty || _c == QMetaObject::BindableProperty
            || _c == QMetaObject::RegisterPropertyMetaType) {
        qt_static_metacall(this, _c, _id, _a);
        _id -= 1;
    }
    return _id;
}
namespace CheckNotifySignalValidity_ZN23QItemEditorDateTimeEditE {
template<typename T> using has_nullary_dateTimeChanged = decltype(std::declval<T>().dateTimeChanged());
template<typename T> using has_unary_dateTimeChanged = decltype(std::declval<T>().dateTimeChanged(std::declval<QDateTime>()));
static_assert(qxp::is_detected_v<has_nullary_dateTimeChanged, QItemEditorDateTimeEdit> || qxp::is_detected_v<has_unary_dateTimeChanged, QItemEditorDateTimeEdit>,
              "NOTIFY signal dateTimeChanged does not exist in class (or is private in its parent)");
}
QT_WARNING_POP

//  from src/widgets/itemviews/qitemeditorfactory.cpp, line 568, as _ZN23QItemEditorDateTimeEdit21setDateTimeItemEditorERK9QDateTime
#if QT_CONFIG(datetimeedit)
inline void QItemEditorDateTimeEdit::setDateTimeItemEditor(const QDateTime &datetime)
{
    setTimeZone(datetime.timeRepresentation());
    setDateTime(datetime);
}
#endif  // QT_CONFIG(datetimeedit)
//  -----------------------------------------------------------------------

//  A QItemEditorDateTimeEdit that Python can take functions over in. Every QItemEditorDateTimeEdit
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(datetimeedit)
typedef const QSize * (*CuteQItemEditorDateTimeEditCall0)(const void *, int *);
#endif  // QT_CONFIG(datetimeedit)
#if QT_CONFIG(spinbox)
#if QT_CONFIG(datetimeedit)
typedef void (*CuteQItemEditorDateTimeEditCall1)(const void *, int *);
#endif  // QT_CONFIG(datetimeedit)
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
#if QT_CONFIG(datetimeedit)
typedef void (*CuteQItemEditorDateTimeEditCall2)(const void *, int, int *);
#endif  // QT_CONFIG(datetimeedit)
#endif  // QT_CONFIG(spinbox)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(datetimeedit)
typedef bool (*CuteQItemEditorDateTimeEditCall3)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(datetimeedit)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(datetimeedit)
typedef void (*CuteQItemEditorDateTimeEditCall4)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(datetimeedit)
#if QT_CONFIG(wheelevent)
#if QT_CONFIG(datetimeedit)
typedef void (*CuteQItemEditorDateTimeEditCall5)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(datetimeedit)
#endif  // QT_CONFIG(wheelevent)
#if QT_CONFIG(datetimeedit)
typedef void (*CuteQItemEditorDateTimeEditCall6)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(datetimeedit)
#if QT_CONFIG(datetimeedit)
typedef bool (*CuteQItemEditorDateTimeEditCall7)(const void *, bool, int *);
#endif  // QT_CONFIG(datetimeedit)
#if QT_CONFIG(spinbox)
#if QT_CONFIG(datetimeedit)
typedef int (*CuteQItemEditorDateTimeEditCall8)(const void *, QString *, int *, int *);
#endif  // QT_CONFIG(datetimeedit)
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
#if QT_CONFIG(datetimeedit)
typedef void (*CuteQItemEditorDateTimeEditCall9)(const void *, QString *, int *);
#endif  // QT_CONFIG(datetimeedit)
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(datetimeedit)
typedef const QDateTime * (*CuteQItemEditorDateTimeEditCall10)(const void *, const QString *, int *);
#endif  // QT_CONFIG(datetimeedit)
#if QT_CONFIG(datetimeedit)
typedef QString * (*CuteQItemEditorDateTimeEditCall11)(const void *, const QDateTime *, int *);
#endif  // QT_CONFIG(datetimeedit)
#if QT_CONFIG(spinbox)
#if QT_CONFIG(datetimeedit)
typedef int (*CuteQItemEditorDateTimeEditCall12)(const void *, int *);
#endif  // QT_CONFIG(datetimeedit)
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(datetimeedit)
typedef void (*CuteQItemEditorDateTimeEditCall13)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(datetimeedit)
#if QT_CONFIG(datetimeedit)
typedef void (*CuteQItemEditorDateTimeEditCall14)(const void *, QPaintEvent *, int *);
#endif  // QT_CONFIG(datetimeedit)
#if QT_CONFIG(spinbox)
#if QT_CONFIG(datetimeedit)
typedef void (*CuteQItemEditorDateTimeEditCall15)(const void *, QStyleOptionSpinBox *, int *);
#endif  // QT_CONFIG(datetimeedit)
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef const QSize * (*CuteQItemEditorDateTimeEditCall16)(const void *, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef const QVariant * (*CuteQItemEditorDateTimeEditCall17)(const void *, int, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef void (*CuteQItemEditorDateTimeEditCall18)(const void *, QResizeEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef void (*CuteQItemEditorDateTimeEditCall19)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef void (*CuteQItemEditorDateTimeEditCall20)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#if !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(spinbox)
#if QT_CONFIG(contextmenu)
typedef void (*CuteQItemEditorDateTimeEditCall21)(const void *, QContextMenuEvent *, int *);
#endif  // QT_CONFIG(contextmenu)
#endif  // QT_CONFIG(spinbox)
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(spinbox)
typedef void (*CuteQItemEditorDateTimeEditCall22)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef void (*CuteQItemEditorDateTimeEditCall23)(const void *, QCloseEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef void (*CuteQItemEditorDateTimeEditCall24)(const void *, QHideEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef void (*CuteQItemEditorDateTimeEditCall25)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef void (*CuteQItemEditorDateTimeEditCall26)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(spinbox)
typedef void (*CuteQItemEditorDateTimeEditCall27)(const void *, QTimerEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(spinbox)
typedef void (*CuteQItemEditorDateTimeEditCall28)(const void *, QShowEvent *, int *);
#endif  // QT_CONFIG(spinbox)
typedef int (*CuteQItemEditorDateTimeEditCall29)(const void *, int *);
typedef void (*CuteQItemEditorDateTimeEditCall30)(const void *, bool, int *);
typedef int (*CuteQItemEditorDateTimeEditCall31)(const void *, int, int *);
typedef bool (*CuteQItemEditorDateTimeEditCall32)(const void *, int *);
typedef void * (*CuteQItemEditorDateTimeEditCall33)(const void *, int *);
typedef void (*CuteQItemEditorDateTimeEditCall34)(const void *, QMouseEvent *, int *);
typedef void (*CuteQItemEditorDateTimeEditCall35)(const void *, QEnterEvent *, int *);
typedef void (*CuteQItemEditorDateTimeEditCall36)(const void *, QEvent *, int *);
typedef void (*CuteQItemEditorDateTimeEditCall37)(const void *, QMoveEvent *, int *);
#if QT_CONFIG(tabletevent)
typedef void (*CuteQItemEditorDateTimeEditCall38)(const void *, QTabletEvent *, int *);
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
typedef void (*CuteQItemEditorDateTimeEditCall39)(const void *, QActionEvent *, int *);
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQItemEditorDateTimeEditCall40)(const void *, QDragEnterEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQItemEditorDateTimeEditCall41)(const void *, QDragMoveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQItemEditorDateTimeEditCall42)(const void *, QDragLeaveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQItemEditorDateTimeEditCall43)(const void *, QDropEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
typedef int (*CuteQItemEditorDateTimeEditCall44)(const void *, int, int *);
typedef void (*CuteQItemEditorDateTimeEditCall45)(const void *, QPainter *, int *);
typedef void * (*CuteQItemEditorDateTimeEditCall46)(const void *, QPoint *, int *);
typedef void * (*CuteQItemEditorDateTimeEditCall47)(const void *, int *);
typedef void (*CuteQItemEditorDateTimeEditCall48)(const void *, QInputMethodEvent *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQItemEditorDateTimeEditCall49)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQItemEditorDateTimeEditCall50)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQItemEditorDateTimeEditCall51)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQItemEditorDateTimeEditCall52)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQItemEditorDateTimeEditCall53)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQItemEditorDateTimeEdit : public QItemEditorDateTimeEdit {
public:
  using QItemEditorDateTimeEdit::QItemEditorDateTimeEdit;
  void *taken[54] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(datetimeedit)
    if (!std::strcmp(key, "_ZNK7QWidget8sizeHintEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(datetimeedit)
#if QT_CONFIG(spinbox)
#if QT_CONFIG(datetimeedit)
    if (!std::strcmp(key, "_ZN16QAbstractSpinBox5clearEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(datetimeedit)
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
#if QT_CONFIG(datetimeedit)
    if (!std::strcmp(key, "_ZN16QAbstractSpinBox6stepByEi")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(datetimeedit)
#endif  // QT_CONFIG(spinbox)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(datetimeedit)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(datetimeedit)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(datetimeedit)
    if (!std::strcmp(key, "_ZN7QWidget13keyPressEventEP9QKeyEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(datetimeedit)
#if QT_CONFIG(wheelevent)
#if QT_CONFIG(datetimeedit)
    if (!std::strcmp(key, "_ZN7QWidget10wheelEventEP11QWheelEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(datetimeedit)
#endif  // QT_CONFIG(wheelevent)
#if QT_CONFIG(datetimeedit)
    if (!std::strcmp(key, "_ZN7QWidget12focusInEventEP11QFocusEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(datetimeedit)
#if QT_CONFIG(datetimeedit)
    if (!std::strcmp(key, "_ZN7QWidget18focusNextPrevChildEb")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(datetimeedit)
#if QT_CONFIG(spinbox)
#if QT_CONFIG(datetimeedit)
    if (!std::strcmp(key, "_ZNK16QAbstractSpinBox8validateER7QStringRi")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(datetimeedit)
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
#if QT_CONFIG(datetimeedit)
    if (!std::strcmp(key, "_ZNK16QAbstractSpinBox5fixupER7QString")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(datetimeedit)
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(datetimeedit)
    if (!std::strcmp(key, "_ZNK13QDateTimeEdit16dateTimeFromTextERK7QString")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(datetimeedit)
#if QT_CONFIG(datetimeedit)
    if (!std::strcmp(key, "_ZNK13QDateTimeEdit16textFromDateTimeERK9QDateTime")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(datetimeedit)
#if QT_CONFIG(spinbox)
#if QT_CONFIG(datetimeedit)
    if (!std::strcmp(key, "_ZNK16QAbstractSpinBox11stepEnabledEv")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(datetimeedit)
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(datetimeedit)
    if (!std::strcmp(key, "_ZN7QWidget15mousePressEventEP11QMouseEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(datetimeedit)
#if QT_CONFIG(datetimeedit)
    if (!std::strcmp(key, "_ZN7QWidget10paintEventEP11QPaintEvent")) {
      taken[14] = call;
      return true;
    }
#endif  // QT_CONFIG(datetimeedit)
#if QT_CONFIG(spinbox)
#if QT_CONFIG(datetimeedit)
    if (!std::strcmp(key, "_ZNK16QAbstractSpinBox15initStyleOptionEP19QStyleOptionSpinBox")) {
      taken[15] = call;
      return true;
    }
#endif  // QT_CONFIG(datetimeedit)
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZNK7QWidget15minimumSizeHintEv")) {
      taken[16] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZNK7QWidget16inputMethodQueryEN2Qt16InputMethodQueryE")) {
      taken[17] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZN7QWidget11resizeEventEP12QResizeEvent")) {
      taken[18] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZN7QWidget15keyReleaseEventEP9QKeyEvent")) {
      taken[19] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZN7QWidget13focusOutEventEP11QFocusEvent")) {
      taken[20] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(spinbox)
#if QT_CONFIG(contextmenu)
    if (!std::strcmp(key, "_ZN7QWidget16contextMenuEventEP17QContextMenuEvent")) {
      taken[21] = call;
      return true;
    }
#endif  // QT_CONFIG(contextmenu)
#endif  // QT_CONFIG(spinbox)
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZN7QWidget11changeEventEP6QEvent")) {
      taken[22] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZN7QWidget10closeEventEP11QCloseEvent")) {
      taken[23] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZN7QWidget9hideEventEP10QHideEvent")) {
      taken[24] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZN7QWidget17mouseReleaseEventEP11QMouseEvent")) {
      taken[25] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZN7QWidget14mouseMoveEventEP11QMouseEvent")) {
      taken[26] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[27] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZN7QWidget9showEventEP10QShowEvent")) {
      taken[28] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZNK12QPaintDevice7devTypeEv")) {
      taken[29] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10setVisibleEb")) {
      taken[30] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget14heightForWidthEi")) {
      taken[31] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget17hasHeightForWidthEv")) {
      taken[32] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11paintEngineEv")) {
      taken[33] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget21mouseDoubleClickEventEP11QMouseEvent")) {
      taken[34] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10enterEventEP11QEnterEvent")) {
      taken[35] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10leaveEventEP6QEvent")) {
      taken[36] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget9moveEventEP10QMoveEvent")) {
      taken[37] = call;
      return true;
    }
#if QT_CONFIG(tabletevent)
    if (!std::strcmp(key, "_ZN7QWidget11tabletEventEP12QTabletEvent")) {
      taken[38] = call;
      return true;
    }
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
    if (!std::strcmp(key, "_ZN7QWidget11actionEventEP12QActionEvent")) {
      taken[39] = call;
      return true;
    }
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget14dragEnterEventEP15QDragEnterEvent")) {
      taken[40] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget13dragMoveEventEP14QDragMoveEvent")) {
      taken[41] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget14dragLeaveEventEP15QDragLeaveEvent")) {
      taken[42] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget9dropEventEP10QDropEvent")) {
      taken[43] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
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
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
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

#if QT_CONFIG(datetimeedit)
  //  QSize QDateTimeEdit::sizeHint() const
  QSize sizeHint() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQItemEditorDateTimeEditCall0 call = reinterpret_cast<CuteQItemEditorDateTimeEditCall0>(taken[0]);
      const QSize * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QDateTimeEdit::sizeHint();
  }
#endif  // QT_CONFIG(datetimeedit)

#if QT_CONFIG(spinbox)
#if QT_CONFIG(datetimeedit)
  //  void QDateTimeEdit::clear()
  void clear() override {
    if (taken[1]) {
      int handled = 0;
      CuteQItemEditorDateTimeEditCall1 call = reinterpret_cast<CuteQItemEditorDateTimeEditCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    QDateTimeEdit::clear();
  }
#endif  // QT_CONFIG(datetimeedit)
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
#if QT_CONFIG(datetimeedit)
  //  void QDateTimeEdit::stepBy(int steps)
  void stepBy(int steps) override {
    if (taken[2]) {
      int handled = 0;
      CuteQItemEditorDateTimeEditCall2 call = reinterpret_cast<CuteQItemEditorDateTimeEditCall2>(taken[2]);
      call(this, steps, &handled);
      if (handled) return;
    }
    QDateTimeEdit::stepBy(steps);
  }
#endif  // QT_CONFIG(datetimeedit)
#endif  // QT_CONFIG(spinbox)

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(datetimeedit)
  //  bool QDateTimeEdit::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQItemEditorDateTimeEditCall3 call = reinterpret_cast<CuteQItemEditorDateTimeEditCall3>(taken[3]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QDateTimeEdit::event(event);
  }
#endif  // QT_CONFIG(datetimeedit)
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(datetimeedit)
  //  void QDateTimeEdit::keyPressEvent(QKeyEvent *event)
  void keyPressEvent(QKeyEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQItemEditorDateTimeEditCall4 call = reinterpret_cast<CuteQItemEditorDateTimeEditCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QDateTimeEdit::keyPressEvent(event);
  }
#endif  // QT_CONFIG(datetimeedit)

#if QT_CONFIG(wheelevent)
#if QT_CONFIG(datetimeedit)
  //  void QDateTimeEdit::wheelEvent(QWheelEvent *event)
  void wheelEvent(QWheelEvent *event) override {
    if (taken[5]) {
      int handled = 0;
      CuteQItemEditorDateTimeEditCall5 call = reinterpret_cast<CuteQItemEditorDateTimeEditCall5>(taken[5]);
      call(this, event, &handled);
      if (handled) return;
    }
    QDateTimeEdit::wheelEvent(event);
  }
#endif  // QT_CONFIG(datetimeedit)
#endif  // QT_CONFIG(wheelevent)

#if QT_CONFIG(datetimeedit)
  //  void QDateTimeEdit::focusInEvent(QFocusEvent *event)
  void focusInEvent(QFocusEvent *event) override {
    if (taken[6]) {
      int handled = 0;
      CuteQItemEditorDateTimeEditCall6 call = reinterpret_cast<CuteQItemEditorDateTimeEditCall6>(taken[6]);
      call(this, event, &handled);
      if (handled) return;
    }
    QDateTimeEdit::focusInEvent(event);
  }
#endif  // QT_CONFIG(datetimeedit)

#if QT_CONFIG(datetimeedit)
  //  bool QDateTimeEdit::focusNextPrevChild(bool next)
  bool focusNextPrevChild(bool next) override {
    if (taken[7]) {
      int handled = 0;
      CuteQItemEditorDateTimeEditCall7 call = reinterpret_cast<CuteQItemEditorDateTimeEditCall7>(taken[7]);
      bool given = call(this, next, &handled);
      if (handled) return given;
    }
    return QDateTimeEdit::focusNextPrevChild(next);
  }
#endif  // QT_CONFIG(datetimeedit)

#if QT_CONFIG(spinbox)
#if QT_CONFIG(datetimeedit)
  //  QValidator::State QDateTimeEdit::validate(QString &input, int &pos)
  //      const
  QValidator::State validate(QString &input, int &pos) const override {
    if (taken[8]) {
      int handled = 0;
      CuteQItemEditorDateTimeEditCall8 call = reinterpret_cast<CuteQItemEditorDateTimeEditCall8>(taken[8]);
      int given = call(this, &input, &pos, &handled);
      if (handled) return static_cast<QValidator::State>(given);
    }
    return QDateTimeEdit::validate(input, pos);
  }
#endif  // QT_CONFIG(datetimeedit)
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
#if QT_CONFIG(datetimeedit)
  //  void QDateTimeEdit::fixup(QString &input) const
  void fixup(QString &input) const override {
    if (taken[9]) {
      int handled = 0;
      CuteQItemEditorDateTimeEditCall9 call = reinterpret_cast<CuteQItemEditorDateTimeEditCall9>(taken[9]);
      call(this, &input, &handled);
      if (handled) return;
    }
    QDateTimeEdit::fixup(input);
  }
#endif  // QT_CONFIG(datetimeedit)
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(datetimeedit)
  //  QDateTime QDateTimeEdit::dateTimeFromText(const QString &text) const
  QDateTime dateTimeFromText(const QString &text) const override {
    if (taken[10]) {
      int handled = 0;
      CuteQItemEditorDateTimeEditCall10 call = reinterpret_cast<CuteQItemEditorDateTimeEditCall10>(taken[10]);
      const QDateTime * given = call(this, &text, &handled);
      if (handled && given) return *given;
    }
    return QDateTimeEdit::dateTimeFromText(text);
  }
#endif  // QT_CONFIG(datetimeedit)

#if QT_CONFIG(datetimeedit)
  //  QString QDateTimeEdit::textFromDateTime(const QDateTime &dt) const
  QString textFromDateTime(const QDateTime &dt) const override {
    if (taken[11]) {
      int handled = 0;
      CuteQItemEditorDateTimeEditCall11 call = reinterpret_cast<CuteQItemEditorDateTimeEditCall11>(taken[11]);
      QString * given = call(this, &dt, &handled);
      if (handled && given) {
        QString back(*given);
        delete given;
        return back;
      }
    }
    return QDateTimeEdit::textFromDateTime(dt);
  }
#endif  // QT_CONFIG(datetimeedit)

#if QT_CONFIG(spinbox)
#if QT_CONFIG(datetimeedit)
  //  StepEnabled QDateTimeEdit::stepEnabled() const
  QAbstractSpinBox::StepEnabled stepEnabled() const override {
    if (taken[12]) {
      int handled = 0;
      CuteQItemEditorDateTimeEditCall12 call = reinterpret_cast<CuteQItemEditorDateTimeEditCall12>(taken[12]);
      int given = call(this, &handled);
      if (handled) return QFlags<QAbstractSpinBox::StepEnabledFlag>::fromInt(given);
    }
    return QDateTimeEdit::stepEnabled();
  }
#endif  // QT_CONFIG(datetimeedit)
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(datetimeedit)
  //  void QDateTimeEdit::mousePressEvent(QMouseEvent *event)
  void mousePressEvent(QMouseEvent *event) override {
    if (taken[13]) {
      int handled = 0;
      CuteQItemEditorDateTimeEditCall13 call = reinterpret_cast<CuteQItemEditorDateTimeEditCall13>(taken[13]);
      call(this, event, &handled);
      if (handled) return;
    }
    QDateTimeEdit::mousePressEvent(event);
  }
#endif  // QT_CONFIG(datetimeedit)

#if QT_CONFIG(datetimeedit)
  //  void QDateTimeEdit::paintEvent(QPaintEvent *event)
  void paintEvent(QPaintEvent *event) override {
    if (taken[14]) {
      int handled = 0;
      CuteQItemEditorDateTimeEditCall14 call = reinterpret_cast<CuteQItemEditorDateTimeEditCall14>(taken[14]);
      call(this, event, &handled);
      if (handled) return;
    }
    QDateTimeEdit::paintEvent(event);
  }
#endif  // QT_CONFIG(datetimeedit)

#if QT_CONFIG(spinbox)
#if QT_CONFIG(datetimeedit)
  //  void QDateTimeEdit::initStyleOption(QStyleOptionSpinBox *option)
  //      const
  void initStyleOption(QStyleOptionSpinBox *option) const override {
    if (taken[15]) {
      int handled = 0;
      CuteQItemEditorDateTimeEditCall15 call = reinterpret_cast<CuteQItemEditorDateTimeEditCall15>(taken[15]);
      call(this, option, &handled);
      if (handled) return;
    }
    QDateTimeEdit::initStyleOption(option);
  }
#endif  // QT_CONFIG(datetimeedit)
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
  //  QSize QAbstractSpinBox::minimumSizeHint() const
  QSize minimumSizeHint() const override {
    if (taken[16]) {
      int handled = 0;
      CuteQItemEditorDateTimeEditCall16 call = reinterpret_cast<CuteQItemEditorDateTimeEditCall16>(taken[16]);
      const QSize * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QAbstractSpinBox::minimumSizeHint();
  }
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
  //  QVariant QAbstractSpinBox::inputMethodQuery(Qt::InputMethodQuery a0)
  //      const
  QVariant inputMethodQuery(Qt::InputMethodQuery a0) const override {
    if (taken[17]) {
      int handled = 0;
      CuteQItemEditorDateTimeEditCall17 call = reinterpret_cast<CuteQItemEditorDateTimeEditCall17>(taken[17]);
      const QVariant * given = call(this, static_cast<int>(a0), &handled);
      if (handled && given) return *given;
    }
    return QAbstractSpinBox::inputMethodQuery(a0);
  }
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
  //  void QAbstractSpinBox::resizeEvent(QResizeEvent *event)
  void resizeEvent(QResizeEvent *event) override {
    if (taken[18]) {
      int handled = 0;
      CuteQItemEditorDateTimeEditCall18 call = reinterpret_cast<CuteQItemEditorDateTimeEditCall18>(taken[18]);
      call(this, event, &handled);
      if (handled) return;
    }
    QAbstractSpinBox::resizeEvent(event);
  }
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
  //  void QAbstractSpinBox::keyReleaseEvent(QKeyEvent *event)
  void keyReleaseEvent(QKeyEvent *event) override {
    if (taken[19]) {
      int handled = 0;
      CuteQItemEditorDateTimeEditCall19 call = reinterpret_cast<CuteQItemEditorDateTimeEditCall19>(taken[19]);
      call(this, event, &handled);
      if (handled) return;
    }
    QAbstractSpinBox::keyReleaseEvent(event);
  }
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
  //  void QAbstractSpinBox::focusOutEvent(QFocusEvent *event)
  void focusOutEvent(QFocusEvent *event) override {
    if (taken[20]) {
      int handled = 0;
      CuteQItemEditorDateTimeEditCall20 call = reinterpret_cast<CuteQItemEditorDateTimeEditCall20>(taken[20]);
      call(this, event, &handled);
      if (handled) return;
    }
    QAbstractSpinBox::focusOutEvent(event);
  }
#endif  // QT_CONFIG(spinbox)

#if !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(spinbox)
#if QT_CONFIG(contextmenu)
  //  void QAbstractSpinBox::contextMenuEvent(QContextMenuEvent *event)
  void contextMenuEvent(QContextMenuEvent *event) override {
    if (taken[21]) {
      int handled = 0;
      CuteQItemEditorDateTimeEditCall21 call = reinterpret_cast<CuteQItemEditorDateTimeEditCall21>(taken[21]);
      call(this, event, &handled);
      if (handled) return;
    }
    QAbstractSpinBox::contextMenuEvent(event);
  }
#endif  // QT_CONFIG(contextmenu)
#endif  // QT_CONFIG(spinbox)
#endif  // !defined(QT_NO_CONTEXTMENU)

#if QT_CONFIG(spinbox)
  //  void QAbstractSpinBox::changeEvent(QEvent *event)
  void changeEvent(QEvent *event) override {
    if (taken[22]) {
      int handled = 0;
      CuteQItemEditorDateTimeEditCall22 call = reinterpret_cast<CuteQItemEditorDateTimeEditCall22>(taken[22]);
      call(this, event, &handled);
      if (handled) return;
    }
    QAbstractSpinBox::changeEvent(event);
  }
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
  //  void QAbstractSpinBox::closeEvent(QCloseEvent *event)
  void closeEvent(QCloseEvent *event) override {
    if (taken[23]) {
      int handled = 0;
      CuteQItemEditorDateTimeEditCall23 call = reinterpret_cast<CuteQItemEditorDateTimeEditCall23>(taken[23]);
      call(this, event, &handled);
      if (handled) return;
    }
    QAbstractSpinBox::closeEvent(event);
  }
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
  //  void QAbstractSpinBox::hideEvent(QHideEvent *event)
  void hideEvent(QHideEvent *event) override {
    if (taken[24]) {
      int handled = 0;
      CuteQItemEditorDateTimeEditCall24 call = reinterpret_cast<CuteQItemEditorDateTimeEditCall24>(taken[24]);
      call(this, event, &handled);
      if (handled) return;
    }
    QAbstractSpinBox::hideEvent(event);
  }
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
  //  void QAbstractSpinBox::mouseReleaseEvent(QMouseEvent *event)
  void mouseReleaseEvent(QMouseEvent *event) override {
    if (taken[25]) {
      int handled = 0;
      CuteQItemEditorDateTimeEditCall25 call = reinterpret_cast<CuteQItemEditorDateTimeEditCall25>(taken[25]);
      call(this, event, &handled);
      if (handled) return;
    }
    QAbstractSpinBox::mouseReleaseEvent(event);
  }
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
  //  void QAbstractSpinBox::mouseMoveEvent(QMouseEvent *event)
  void mouseMoveEvent(QMouseEvent *event) override {
    if (taken[26]) {
      int handled = 0;
      CuteQItemEditorDateTimeEditCall26 call = reinterpret_cast<CuteQItemEditorDateTimeEditCall26>(taken[26]);
      call(this, event, &handled);
      if (handled) return;
    }
    QAbstractSpinBox::mouseMoveEvent(event);
  }
#endif  // QT_CONFIG(spinbox)

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(spinbox)
  //  void QAbstractSpinBox::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[27]) {
      int handled = 0;
      CuteQItemEditorDateTimeEditCall27 call = reinterpret_cast<CuteQItemEditorDateTimeEditCall27>(taken[27]);
      call(this, event, &handled);
      if (handled) return;
    }
    QAbstractSpinBox::timerEvent(event);
  }
#endif  // QT_CONFIG(spinbox)
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(spinbox)
  //  void QAbstractSpinBox::showEvent(QShowEvent *event)
  void showEvent(QShowEvent *event) override {
    if (taken[28]) {
      int handled = 0;
      CuteQItemEditorDateTimeEditCall28 call = reinterpret_cast<CuteQItemEditorDateTimeEditCall28>(taken[28]);
      call(this, event, &handled);
      if (handled) return;
    }
    QAbstractSpinBox::showEvent(event);
  }
#endif  // QT_CONFIG(spinbox)

  //  int QWidget::devType() const
  int devType() const override {
    if (taken[29]) {
      int handled = 0;
      CuteQItemEditorDateTimeEditCall29 call = reinterpret_cast<CuteQItemEditorDateTimeEditCall29>(taken[29]);
      int given = call(this, &handled);
      if (handled) return given;
    }
    return QWidget::devType();
  }

  //  void QWidget::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[30]) {
      int handled = 0;
      CuteQItemEditorDateTimeEditCall30 call = reinterpret_cast<CuteQItemEditorDateTimeEditCall30>(taken[30]);
      call(this, visible, &handled);
      if (handled) return;
    }
    QWidget::setVisible(visible);
  }

  //  int QWidget::heightForWidth(int a0) const
  int heightForWidth(int a0) const override {
    if (taken[31]) {
      int handled = 0;
      CuteQItemEditorDateTimeEditCall31 call = reinterpret_cast<CuteQItemEditorDateTimeEditCall31>(taken[31]);
      int given = call(this, a0, &handled);
      if (handled) return given;
    }
    return QWidget::heightForWidth(a0);
  }

  //  bool QWidget::hasHeightForWidth() const
  bool hasHeightForWidth() const override {
    if (taken[32]) {
      int handled = 0;
      CuteQItemEditorDateTimeEditCall32 call = reinterpret_cast<CuteQItemEditorDateTimeEditCall32>(taken[32]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QWidget::hasHeightForWidth();
  }

  //  QPaintEngine *QWidget::paintEngine() const
  QPaintEngine *paintEngine() const override {
    if (taken[33]) {
      int handled = 0;
      CuteQItemEditorDateTimeEditCall33 call = reinterpret_cast<CuteQItemEditorDateTimeEditCall33>(taken[33]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QPaintEngine *>(given);
    }
    return QWidget::paintEngine();
  }

  //  void QWidget::mouseDoubleClickEvent(QMouseEvent *event)
  void mouseDoubleClickEvent(QMouseEvent *event) override {
    if (taken[34]) {
      int handled = 0;
      CuteQItemEditorDateTimeEditCall34 call = reinterpret_cast<CuteQItemEditorDateTimeEditCall34>(taken[34]);
      call(this, event, &handled);
      if (handled) return;
    }
    QWidget::mouseDoubleClickEvent(event);
  }

  //  void QWidget::enterEvent(QEnterEvent *event)
  void enterEvent(QEnterEvent *event) override {
    if (taken[35]) {
      int handled = 0;
      CuteQItemEditorDateTimeEditCall35 call = reinterpret_cast<CuteQItemEditorDateTimeEditCall35>(taken[35]);
      call(this, event, &handled);
      if (handled) return;
    }
    QWidget::enterEvent(event);
  }

  //  void QWidget::leaveEvent(QEvent *event)
  void leaveEvent(QEvent *event) override {
    if (taken[36]) {
      int handled = 0;
      CuteQItemEditorDateTimeEditCall36 call = reinterpret_cast<CuteQItemEditorDateTimeEditCall36>(taken[36]);
      call(this, event, &handled);
      if (handled) return;
    }
    QWidget::leaveEvent(event);
  }

  //  void QWidget::moveEvent(QMoveEvent *event)
  void moveEvent(QMoveEvent *event) override {
    if (taken[37]) {
      int handled = 0;
      CuteQItemEditorDateTimeEditCall37 call = reinterpret_cast<CuteQItemEditorDateTimeEditCall37>(taken[37]);
      call(this, event, &handled);
      if (handled) return;
    }
    QWidget::moveEvent(event);
  }

#if QT_CONFIG(tabletevent)
  //  void QWidget::tabletEvent(QTabletEvent *event)
  void tabletEvent(QTabletEvent *event) override {
    if (taken[38]) {
      int handled = 0;
      CuteQItemEditorDateTimeEditCall38 call = reinterpret_cast<CuteQItemEditorDateTimeEditCall38>(taken[38]);
      call(this, event, &handled);
      if (handled) return;
    }
    QWidget::tabletEvent(event);
  }
#endif  // QT_CONFIG(tabletevent)

#if !defined(QT_NO_ACTION)
  //  void QWidget::actionEvent(QActionEvent *event)
  void actionEvent(QActionEvent *event) override {
    if (taken[39]) {
      int handled = 0;
      CuteQItemEditorDateTimeEditCall39 call = reinterpret_cast<CuteQItemEditorDateTimeEditCall39>(taken[39]);
      call(this, event, &handled);
      if (handled) return;
    }
    QWidget::actionEvent(event);
  }
#endif  // !defined(QT_NO_ACTION)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragEnterEvent(QDragEnterEvent *event)
  void dragEnterEvent(QDragEnterEvent *event) override {
    if (taken[40]) {
      int handled = 0;
      CuteQItemEditorDateTimeEditCall40 call = reinterpret_cast<CuteQItemEditorDateTimeEditCall40>(taken[40]);
      call(this, event, &handled);
      if (handled) return;
    }
    QWidget::dragEnterEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragMoveEvent(QDragMoveEvent *event)
  void dragMoveEvent(QDragMoveEvent *event) override {
    if (taken[41]) {
      int handled = 0;
      CuteQItemEditorDateTimeEditCall41 call = reinterpret_cast<CuteQItemEditorDateTimeEditCall41>(taken[41]);
      call(this, event, &handled);
      if (handled) return;
    }
    QWidget::dragMoveEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragLeaveEvent(QDragLeaveEvent *event)
  void dragLeaveEvent(QDragLeaveEvent *event) override {
    if (taken[42]) {
      int handled = 0;
      CuteQItemEditorDateTimeEditCall42 call = reinterpret_cast<CuteQItemEditorDateTimeEditCall42>(taken[42]);
      call(this, event, &handled);
      if (handled) return;
    }
    QWidget::dragLeaveEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dropEvent(QDropEvent *event)
  void dropEvent(QDropEvent *event) override {
    if (taken[43]) {
      int handled = 0;
      CuteQItemEditorDateTimeEditCall43 call = reinterpret_cast<CuteQItemEditorDateTimeEditCall43>(taken[43]);
      call(this, event, &handled);
      if (handled) return;
    }
    QWidget::dropEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

  //  int QWidget::metric(PaintDeviceMetric a0) const
  int metric(QPaintDevice::PaintDeviceMetric a0) const override {
    if (taken[44]) {
      int handled = 0;
      CuteQItemEditorDateTimeEditCall44 call = reinterpret_cast<CuteQItemEditorDateTimeEditCall44>(taken[44]);
      int given = call(this, static_cast<int>(a0), &handled);
      if (handled) return given;
    }
    return QWidget::metric(a0);
  }

  //  void QWidget::initPainter(QPainter *painter) const
  void initPainter(QPainter *painter) const override {
    if (taken[45]) {
      int handled = 0;
      CuteQItemEditorDateTimeEditCall45 call = reinterpret_cast<CuteQItemEditorDateTimeEditCall45>(taken[45]);
      call(this, painter, &handled);
      if (handled) return;
    }
    QWidget::initPainter(painter);
  }

  //  QPaintDevice *QWidget::redirected(QPoint *offset) const
  QPaintDevice *redirected(QPoint *offset) const override {
    if (taken[46]) {
      int handled = 0;
      CuteQItemEditorDateTimeEditCall46 call = reinterpret_cast<CuteQItemEditorDateTimeEditCall46>(taken[46]);
      void * given = call(this, offset, &handled);
      if (handled) return static_cast<QPaintDevice *>(given);
    }
    return QWidget::redirected(offset);
  }

  //  QPainter *QWidget::sharedPainter() const
  QPainter *sharedPainter() const override {
    if (taken[47]) {
      int handled = 0;
      CuteQItemEditorDateTimeEditCall47 call = reinterpret_cast<CuteQItemEditorDateTimeEditCall47>(taken[47]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QPainter *>(given);
    }
    return QWidget::sharedPainter();
  }

  //  void QWidget::inputMethodEvent(QInputMethodEvent *a0)
  void inputMethodEvent(QInputMethodEvent *a0) override {
    if (taken[48]) {
      int handled = 0;
      CuteQItemEditorDateTimeEditCall48 call = reinterpret_cast<CuteQItemEditorDateTimeEditCall48>(taken[48]);
      call(this, a0, &handled);
      if (handled) return;
    }
    QWidget::inputMethodEvent(a0);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[49]) {
      int handled = 0;
      CuteQItemEditorDateTimeEditCall49 call = reinterpret_cast<CuteQItemEditorDateTimeEditCall49>(taken[49]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[50]) {
      int handled = 0;
      CuteQItemEditorDateTimeEditCall50 call = reinterpret_cast<CuteQItemEditorDateTimeEditCall50>(taken[50]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[51]) {
      int handled = 0;
      CuteQItemEditorDateTimeEditCall51 call = reinterpret_cast<CuteQItemEditorDateTimeEditCall51>(taken[51]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[52]) {
      int handled = 0;
      CuteQItemEditorDateTimeEditCall52 call = reinterpret_cast<CuteQItemEditorDateTimeEditCall52>(taken[52]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[53]) {
      int handled = 0;
      CuteQItemEditorDateTimeEditCall53 call = reinterpret_cast<CuteQItemEditorDateTimeEditCall53>(taken[53]);
      call(this, &signal, &handled);
      if (handled) return;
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
    return cuteClassMeta ? cuteClassMeta : QItemEditorDateTimeEdit::metaObject();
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
    return QItemEditorDateTimeEdit::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QItemEditorDateTimeEdit::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK23QItemEditorDateTimeEdit10metaObjectEv(
    const QItemEditorDateTimeEdit *self) {
  return self->metaObject();
}

//  void *QItemEditorDateTimeEdit::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN23QItemEditorDateTimeEdit11qt_metacastEPKc(
    QItemEditorDateTimeEdit *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QItemEditorDateTimeEdit::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN23QItemEditorDateTimeEdit11qt_metacallEN11QMetaObject4CallEiPPv(
    QItemEditorDateTimeEdit *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

#if QT_CONFIG(datetimeedit)
//  QString QItemEditorDateTimeEdit::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN23QItemEditorDateTimeEdit2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QItemEditorDateTimeEdit::tr(s, c, n));
}
#endif  // QT_CONFIG(datetimeedit)

#if QT_CONFIG(datetimeedit)
//  void QItemEditorDateTimeEdit::setDateTimeItemEditor(const QDateTime
//      &datetime)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QItemEditorDateTimeEdit21setDateTimeItemEditorERK9QDateTime(
    QItemEditorDateTimeEdit *self,
    const QDateTime *datetime) {
  self->setDateTimeItemEditor(*datetime);
}
#endif  // QT_CONFIG(datetimeedit)

//  a Python function taken by a CuteQItemEditorDateTimeEdit, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QItemEditorDateTimeEdit(
    QItemEditorDateTimeEdit *self,
    const char *key,
    void *call) {
  return static_cast<CuteQItemEditorDateTimeEdit *>(self)->take(key, call);
}

//  the method list moc wrote for QItemEditorDateTimeEdit, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QItemEditorDateTimeEdit() {
  return &QItemEditorDateTimeEdit::staticMetaObject;
}

#endif  // QT_CONFIG(datetimeedit)
#endif  // QT_CONFIG(itemviews)
#endif  // QT_CONFIG(itemviews)
